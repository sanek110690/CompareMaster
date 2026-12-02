package com.abvsoft.compare.presentation.screen.settings

import android.content.Context
import com.abvsoft.compare.core.ads.AdsConsentManager
import com.abvsoft.compare.core.player.MusicPlayer
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.LanguageManager
import com.abvsoft.compare.core.manager.ProgressResetManager
import com.abvsoft.compare.core.notifications.NotificationScheduler
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import io.mockk.Runs
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.every
import io.mockk.just
import io.mockk.mockk
import io.mockk.verify
import junit.framework.TestCase.assertEquals
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.advanceUntilIdle
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Before
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class SettingsViewModelTest {

    private val testDispatcher = StandardTestDispatcher()

    private val settingsRepository = mockk<SettingsRepository>()
    private val progressResetManager = mockk<ProgressResetManager>()
    private val adsConsentManager = mockk<AdsConsentManager>()
    private val languageManager = mockk<LanguageManager>()
    private val musicPlayer: MusicPlayer = mockk(relaxed = true)
    private val soundPlayer: SoundPlayer = mockk(relaxed = true)
    private val notificationScheduler: NotificationScheduler = mockk(relaxed = true)
    private val questionRepository: QuestionRepository = mockk(relaxed = true)
    private val context: Context = mockk(relaxed = true)

    private lateinit var viewModel: SettingsViewModel

    @Before
    fun setup() {
        Dispatchers.setMain(testDispatcher)

        every {
            settingsRepository.isSoundEnabled()
        } returns flowOf(true)

        every {
            settingsRepository.isMusicEnabled()
        } returns flowOf(true)

        every {
            settingsRepository.isVibrationEnabled()
        } returns flowOf(true)

        every {
            settingsRepository.isRemindersEnabled()
        } returns flowOf(false)

        every {
            settingsRepository.observeSelectedDifficulty()
        } returns flowOf(0)

        every {
            settingsRepository.observeSelectedGenres()
        } returns flowOf("")

        every {
            languageManager.getCurrentLanguage()
        } returns "ru"

        every {
            languageManager.setLanguage(any())
        } returns "ru"

        every {
            adsConsentManager.getConsent()
        } returns true

        viewModel = SettingsViewModel(
            context = context,
            settingsRepository = settingsRepository,
            progressResetManager = progressResetManager,
            adsConsentManager = adsConsentManager,
            languageManager = languageManager,
            musicPlayer = musicPlayer,
            soundPlayer = soundPlayer,
            notificationScheduler = notificationScheduler,
            questionRepository = questionRepository
        )
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    @Test
    fun `initial state loads settings`() = runTest(testDispatcher) {
        advanceUntilIdle()

        assertEquals(
            SettingsState(
                isSoundEnabled = true,
                isMusicEnabled = true,
                isVibrationEnabled = true,
                currentLanguage = "ru"
            ),
            viewModel.state.value
        )

        verify(exactly = 1) {
            languageManager.getCurrentLanguage()
        }
    }

    @Test
    fun `toggle sound changes state and saves setting`() = runTest(testDispatcher) {
        advanceUntilIdle()

        coEvery {
            settingsRepository.setSoundEnabled(false)
        } returns Unit

        viewModel.onEvent(SettingsEvent.ToggleSound)

        advanceUntilIdle()

        assertEquals(false, viewModel.state.value.isSoundEnabled)

        coVerify(exactly = 1) {
            settingsRepository.setSoundEnabled(false)
        }
    }

    @Test
    fun `toggle sound from disabled enables sound`() = runTest(testDispatcher) {
        every {
            settingsRepository.isSoundEnabled()
        } returns flowOf(false)

        viewModel = SettingsViewModel(
            context = context,
            settingsRepository = settingsRepository,
            progressResetManager = progressResetManager,
            adsConsentManager = adsConsentManager,
            languageManager = languageManager,
            musicPlayer = musicPlayer,
            soundPlayer = soundPlayer,
            notificationScheduler = notificationScheduler,
            questionRepository = questionRepository
        )

        advanceUntilIdle()

        coEvery {
            settingsRepository.setSoundEnabled(true)
        } returns Unit

        viewModel.onEvent(SettingsEvent.ToggleSound)

        advanceUntilIdle()

        assertEquals(true, viewModel.state.value.isSoundEnabled)

        coVerify(exactly = 1) {
            settingsRepository.setSoundEnabled(true)
        }
    }

    @Test
    fun `toggle music enables music and starts player`() = runTest(testDispatcher) {
        advanceUntilIdle()

        coEvery {
            settingsRepository.setMusicEnabled(false)
        } returns Unit

        viewModel.onEvent(SettingsEvent.ToggleMusic)

        advanceUntilIdle()

        assertEquals(false, viewModel.state.value.isMusicEnabled)

        coVerify(exactly = 1) {
            settingsRepository.setMusicEnabled(false)
        }

        verify(exactly = 1) {
            musicPlayer.stopMusic()
        }
    }

    @Test
    fun `toggle music from disabled enables music and starts player`() =
        runTest(testDispatcher) {

            every {
                settingsRepository.isMusicEnabled()
            } returns flowOf(false)

            viewModel = SettingsViewModel(
                context = context,
                settingsRepository = settingsRepository,
                progressResetManager = progressResetManager,
                adsConsentManager = adsConsentManager,
                languageManager = languageManager,
                musicPlayer = musicPlayer,
                soundPlayer = soundPlayer,
                notificationScheduler = notificationScheduler,
                questionRepository = questionRepository
            )

            advanceUntilIdle()

            coEvery {
                settingsRepository.setMusicEnabled(true)
            } returns Unit

            viewModel.onEvent(SettingsEvent.ToggleMusic)

            advanceUntilIdle()

            assertEquals(true, viewModel.state.value.isMusicEnabled)

            coVerify(exactly = 1) {
                settingsRepository.setMusicEnabled(true)
            }

            coVerify(exactly = 1) {
                musicPlayer.startMusic()
            }
        }

    @Test
    fun `toggle vibration changes state and saves setting`() =
        runTest(testDispatcher) {

            advanceUntilIdle()

            coEvery {
                settingsRepository.setVibrationEnabled(false)
            } returns Unit

            viewModel.onEvent(SettingsEvent.ToggleVibration)

            advanceUntilIdle()

            assertEquals(false, viewModel.state.value.isVibrationEnabled)

            coVerify(exactly = 1) {
                settingsRepository.setVibrationEnabled(false)
            }
        }

    @Test
    fun `Change language updates language manager and state`() = runTest(testDispatcher) {
        every { languageManager.getCurrentLanguage() } returns "ru"
        every { languageManager.setLanguage("en") } returns "en"
        every { languageManager.restartApp() } just Runs

        viewModel.onEvent(
            SettingsEvent.ChangeLanguage("en")
        )

        advanceUntilIdle()

        verify(exactly = 1) {
            languageManager.setLanguage("en")
        }

        verify(exactly = 1) {
            languageManager.restartApp()
        }

        assertEquals(
            "en",
            viewModel.state.value.currentLanguage
        )
    }

    @Test
    fun `reset statistics resets all game progress`() =
        runTest(testDispatcher) {

            advanceUntilIdle()

            coEvery {
                progressResetManager.resetAll()
            } returns Unit

            viewModel.onEvent(SettingsEvent.ResetStatistics)

            advanceUntilIdle()

            coVerify(exactly = 1) {
                progressResetManager.resetAll()
            }
        }

    @Test
    fun `personalized ads toggle saves new consent`() = runTest(testDispatcher) {
        advanceUntilIdle()

        every {
            adsConsentManager.setConsent(false)
        } just Runs

        viewModel.onEvent(SettingsEvent.SetPersonalizedAds(false))

        advanceUntilIdle()

        assertEquals(false, viewModel.state.value.isPersonalizedAdsEnabled)

        verify(exactly = 1) {
            adsConsentManager.setConsent(false)
        }
    }

    @Test
    fun `play click sound delegates to sound player`() =
        runTest(testDispatcher) {

            viewModel.playClickSound()

            verify(exactly = 1) {
                soundPlayer.playClick()
            }
        }
}