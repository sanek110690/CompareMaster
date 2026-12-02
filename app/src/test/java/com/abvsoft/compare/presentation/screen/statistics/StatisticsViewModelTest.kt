package com.abvsoft.compare.presentation.screen.statistics

import com.abvsoft.compare.R
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.JourneyStatistics
import com.abvsoft.compare.domain.model.ModeStatistics
import com.abvsoft.compare.domain.model.OverallStatistics
import com.abvsoft.compare.domain.model.RecentGame
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import junit.framework.TestCase.assertEquals
import junit.framework.TestCase.assertTrue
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
class StatisticsViewModelTest {

    private val testDispatcher = StandardTestDispatcher()

    private val gameStatsRepository = mockk<GameStatsRepository>()
    private val journeyRepository = mockk<JourneyRepository>()
    private val settingsRepository = mockk<SettingsRepository>()
    private val soundPlayer = mockk<SoundPlayer>(relaxed = true)
    private lateinit var viewModel: StatisticsViewModel

    @Before
    fun setup() {
        Dispatchers.setMain(testDispatcher)

        // VM грузит статистику в init — стабы обязательны до его создания,
        // иначе корутина init падает на нестабленном моке (mock не relaxed).
        coEvery { gameStatsRepository.getOverallStatistics() } returns null
        coEvery { gameStatsRepository.getModeStatistics() } returns emptyList()
        coEvery { gameStatsRepository.getRecentGames(10) } returns emptyList()

        coEvery {
            journeyRepository.getJourneyStatistics()
        } returns JourneyStatistics(
            levelsCompleted = 0,
            totalLevels = 30,
            starsEarned = 0,
            totalStars = 90,
            bestStars = 0,
            worldsCompleted = 0,
            perfectLevels = 0
        )

        every { settingsRepository.observeEventData(any()) } returns
            flowOf(EventChallengeData())

        viewModel = StatisticsViewModel(
            gameStatsRepository = gameStatsRepository,
            journeyRepository = journeyRepository,
            settingsRepository = settingsRepository,
            soundPlayer = soundPlayer
        )
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    @Test
    fun `init triggers statistics load immediately`() = runTest(testDispatcher) {
        // Загрузка переехала в init: состояние Loading живёт только до первого
        // такта планировщика, поэтому проверяем сам факт инициативной загрузки.
        advanceUntilIdle()

        assertTrue(viewModel.state.value is StatisticsState.Content)

        coVerify(exactly = 1) { gameStatsRepository.getOverallStatistics() }
        coVerify(exactly = 1) { gameStatsRepository.getModeStatistics() }
        coVerify(exactly = 1) { gameStatsRepository.getRecentGames(10) }
    }

    @Test
    fun `loadStatistics loads content successfully`() = runTest(testDispatcher) {
        // relaxed: StatisticsViewModel читает overall.totalScore для расчёта ранга
        val overall = mockk<OverallStatistics>(relaxed = true)
        val modeStats = listOf(mockk<ModeStatistics>())
        val recentGames = listOf(mockk<RecentGame>())

        coEvery {
            gameStatsRepository.getOverallStatistics()
        } returns overall

        coEvery {
            gameStatsRepository.getModeStatistics()
        } returns modeStats

        coEvery {
            gameStatsRepository.getRecentGames(10)
        } returns recentGames

        // init-загрузка уходит со стабами из setup; перезагрузка уже с данными теста
        advanceUntilIdle()

        viewModel.loadStatistics()
        advanceUntilIdle()

        val state = viewModel.state.value

        assertTrue(state is StatisticsState.Content)

        val content = state as StatisticsState.Content

        assertEquals(overall, content.overall)
        assertEquals(modeStats, content.modeStats)
        assertEquals(recentGames, content.recentGames)

        coVerify(exactly = 2) {
            gameStatsRepository.getOverallStatistics()
        }

        coVerify(exactly = 2) {
            gameStatsRepository.getModeStatistics()
        }

        coVerify(exactly = 2) {
            gameStatsRepository.getRecentGames(10)
        }
    }

    @Test
    fun `loadStatistics can be called again`() = runTest(testDispatcher) {
        // Стабы — в setup(); init уже сделал первую загрузку.
        advanceUntilIdle()

        viewModel.loadStatistics()

        advanceUntilIdle()

        assertTrue(viewModel.state.value is StatisticsState.Content)

        coVerify(exactly = 2) {
            gameStatsRepository.getOverallStatistics()
        }

        coVerify(exactly = 2) {
            gameStatsRepository.getModeStatistics()
        }

        coVerify(exactly = 2) {
            gameStatsRepository.getRecentGames(10)
        }
    }

    @Test
    fun `getModeNameResId returns correct resource for classic`() {
        assertEquals(
            R.string.mode_classic,
            viewModel.getModeNameResId("classic")
        )
    }

    @Test
    fun `getModeNameResId returns correct resource for time attack`() {
        assertEquals(
            R.string.mode_time_attack,
            viewModel.getModeNameResId("time_attack")
        )
    }

    @Test
    fun `getModeNameResId returns correct resource for survival`() {
        assertEquals(
            R.string.mode_survival,
            viewModel.getModeNameResId("survival")
        )
    }

    @Test
    fun `getModeNameResId returns correct resource for perfect`() {
        assertEquals(
            R.string.mode_perfect,
            viewModel.getModeNameResId("perfect")
        )
    }

    @Test
    fun `getModeNameResId returns correct resource for journey`() {
        assertEquals(
            R.string.mode_journey,
            viewModel.getModeNameResId("journey")
        )
    }

    @Test
    fun `getModeNameResId returns app name for unknown mode`() {
        assertEquals(
            R.string.app_name,
            viewModel.getModeNameResId("unknown_mode")
        )
    }

    @Test
    fun `playClickSound delegates to sound player`() {
        viewModel.playClickSound()

        verify(exactly = 1) {
            soundPlayer.playClick()
        }
    }
}