package com.abvsoft.compare.presentation.screen.achievements

import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.domain.model.Achievement
import com.abvsoft.compare.domain.model.AchievementCondition
import io.mockk.coEvery
import io.mockk.coVerify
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
class AchievementsViewModelTest {

    private val testDispatcher = StandardTestDispatcher()

    private val achievementManager = mockk<AchievementManager>()
    private val soundPlayer = mockk<SoundPlayer>(relaxed = true)

    private lateinit var viewModel: AchievementsViewModel

    private val achievement1 = Achievement(
        id = mockk(),
        titleResId = 1,
        descriptionResId = 2,
        iconResId = 3,
        condition = AchievementCondition.GamesPlayed(10),
        isUnlocked = true,
        progress = 10,
        targetProgress = 10
    )

    private val achievement2 = Achievement(
        id = mockk(),
        titleResId = 4,
        descriptionResId = 5,
        iconResId = 6,
        condition = AchievementCondition.PerfectGames(5),
        isUnlocked = false,
        progress = 2,
        targetProgress = 5
    )

    private val achievements = listOf(
        achievement1,
        achievement2
    )

    @Before
    fun setup() {
        Dispatchers.setMain(testDispatcher)

        coEvery {
            achievementManager.getAchievements()
        } returns flowOf(achievements)

        viewModel = AchievementsViewModel(
            achievementManager = achievementManager,
            soundPlayer = soundPlayer
        )
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    @Test
    fun `init loads achievements immediately`() = runTest(testDispatcher) {
        // Загрузка переехала в init: состояние Loading живёт только до первого
        // такта планировщика, поэтому проверяем сам факт инициативной загрузки.
        advanceUntilIdle()

        assert(viewModel.state.value is AchievementsState.Content)

        coVerify(exactly = 1) {
            achievementManager.getAchievements()
        }
    }

    @Test
    fun `loadAchievements changes state to content`() =
        runTest(testDispatcher) {

            advanceUntilIdle()

            val state = viewModel.state.value

            assert(state is AchievementsState.Content)

            val content = state as AchievementsState.Content

            assertEquals(achievements, content.achievements)
            assertEquals(1, content.unlockedCount)
            assertEquals(2, content.totalCount)
        }

    @Test
    fun `loadAchievements handles empty achievements`() =
        runTest(testDispatcher) {

            coEvery {
                achievementManager.getAchievements()
            } returns flowOf(emptyList())

            viewModel.loadAchievements()

            advanceUntilIdle()

            val state = viewModel.state.value

            assert(state is AchievementsState.Content)

            val content = state as AchievementsState.Content

            assertEquals(emptyList<Achievement>(), content.achievements)
            assertEquals(0, content.unlockedCount)
            assertEquals(0, content.totalCount)
        }

    @Test
    fun `loadAchievements counts all unlocked achievements`() =
        runTest(testDispatcher) {

            val unlockedAchievements = listOf(
                achievement1.copy(isUnlocked = true),
                achievement2.copy(isUnlocked = true),
                Achievement(
                    id = mockk(),
                    titleResId = 7,
                    descriptionResId = 8,
                    iconResId = 9,
                    condition = AchievementCondition.TotalCorrectAnswers(100),
                    isUnlocked = false
                )
            )

            coEvery {
                achievementManager.getAchievements()
            } returns flowOf(unlockedAchievements)

            viewModel.loadAchievements()

            advanceUntilIdle()

            val state = viewModel.state.value
            assert(state is AchievementsState.Content)

            val content = state as AchievementsState.Content

            assertEquals(2, content.unlockedCount)
            assertEquals(3, content.totalCount)
        }

    @Test
    fun `loadAchievements can be called again`() =
        runTest(testDispatcher) {

            advanceUntilIdle()

            viewModel.loadAchievements()

            advanceUntilIdle()

            val state = viewModel.state.value

            assert(state is AchievementsState.Content)

            val content = state as AchievementsState.Content

            assertEquals(achievements, content.achievements)
            assertEquals(1, content.unlockedCount)
            assertEquals(2, content.totalCount)

            coVerify(exactly = 2) {
                achievementManager.getAchievements()
            }
        }

    @Test
    fun `playClickSound delegates to sound player`() =
        runTest(testDispatcher) {

            viewModel.playClickSound()

            verify(exactly = 1) {
                soundPlayer.playClick()
            }
        }
}