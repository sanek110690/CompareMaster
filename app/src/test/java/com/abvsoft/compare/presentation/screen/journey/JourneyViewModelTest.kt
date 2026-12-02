package com.abvsoft.compare.presentation.screen.journey

import com.abvsoft.compare.core.manager.VibrationManager
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.domain.model.JourneyProgress
import com.abvsoft.compare.domain.model.JourneyStatistics
import com.abvsoft.compare.domain.model.LevelConfig
import com.abvsoft.compare.domain.model.LevelResult
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import com.abvsoft.compare.domain.repository.QuestionRepository
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.mockk
import io.mockk.verify
import junit.framework.TestCase.assertEquals
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.advanceUntilIdle
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Before
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class JourneyViewModelTest {

    private val testDispatcher = StandardTestDispatcher()

    private val journeyRepository = mockk<JourneyRepository>()
    private val questionRepository = mockk<QuestionRepository>()
    private val soundPlayer = mockk<SoundPlayer>(relaxed = true)
    private val gameStatsRepository: GameStatsRepository = mockk(relaxed = true)
    private val achievementManager: AchievementManager = mockk(relaxed = true)
    private val vibrationManager: VibrationManager = mockk(relaxed = true)
    private lateinit var viewModel: JourneyViewModel

    private val progress = JourneyProgress(
        currentLevel = 1,
        maxUnlockedLevel = 1,
        starsPerLevel = emptyMap(),
        completedLevels = emptySet()
    )

    private val statistics = JourneyStatistics(
        levelsCompleted = 0,
        totalLevels = 30,
        starsEarned = 0,
        totalStars = 90,
        bestStars = 0,
        worldsCompleted = 0,
        perfectLevels = 0
    )

    @Before
    fun setup() {
        Dispatchers.setMain(testDispatcher)

        coEvery {
            journeyRepository.getProgress()
        } returns progress

        // Новое: getJourneyStatistics() замокан
        coEvery {
            journeyRepository.getJourneyStatistics()
        } returns statistics

        // Новое: checkAchievements возвращает пустой список
        // (на случай, если relaxed не сработает)
        coEvery {
            achievementManager.checkAchievements(
                gameResult = any(),
                totalGamesCount = any(),
                modeGamesCount = any(),
                totalCorrectAnswers = any(),
                streak = any(),
                perfectGamesCount = any(),
                totalScore = any(),
                journeyLevelsCompleted = any(),
                journeyStarsEarned = any(),
                journeyWorldsCompleted = any(),
                journeyPerfectLevels = any()
            )
        } returns emptyList()

        viewModel = JourneyViewModel(
            journeyRepository = journeyRepository,
            questionRepository = questionRepository,
            soundPlayer = soundPlayer,
            gameStatsRepository = gameStatsRepository,
            achievementManager = achievementManager,
            vibrationManager = vibrationManager
        )
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    @Test
    fun `Initial state is loading`() = runTest(testDispatcher) {
        assertEquals(
            JourneyState.Loading,
            viewModel.state.value
        )
    }

    @Test
    fun `Initial load changes state to content`() = runTest(testDispatcher) {
        advanceUntilIdle()

        val state = viewModel.state.value

        assert(state is JourneyState.Content)

        val content = state as JourneyState.Content

        assertEquals(progress, content.progress)
        assertEquals(
            LevelConfig.getAllLevels(),
            content.levels
        )

        coVerify(exactly = 1) {
            journeyRepository.getProgress()
        }
    }

    @Test
    fun `Start level loads questions and changes state to level ready`() =
        runTest(testDispatcher) {
            advanceUntilIdle()

            val level = LevelConfig.getAllLevels().first()

            val questions = emptyList<com.abvsoft.compare.domain.model.Question>()

            coEvery {
                questionRepository.getQuestionsByDifficulty(
                    difficulty = level.difficulty.value,
                    count = level.questionsCount
                )
            } returns questions

            viewModel.onEvent(
                JourneyEvent.StartLevel(level.levelNumber)
            )

            advanceUntilIdle()

            val state = viewModel.state.value

            assert(state is JourneyState.LevelReady)

            val levelReady = state as JourneyState.LevelReady

            assertEquals(level, levelReady.levelConfig)
            assertEquals(questions, levelReady.questions)

            coVerify(exactly = 1) {
                questionRepository.getQuestionsByDifficulty(
                    difficulty = level.difficulty.value,
                    count = level.questionsCount
                )
            }
        }

    @Test
    fun `Start level with unknown level does not change state`() =
        runTest(testDispatcher) {
            advanceUntilIdle()

            val stateBefore = viewModel.state.value

            viewModel.onEvent(
                JourneyEvent.StartLevel(999)
            )

            advanceUntilIdle()

            assertEquals(
                stateBefore,
                viewModel.state.value
            )

            coVerify(exactly = 0) {
                questionRepository.getQuestionsByDifficulty(
                    any(),
                    any()
                )
            }
        }

    @Test
    fun `Complete level saves result and returns to content`() =
        runTest(testDispatcher) {
            coEvery {
                journeyRepository.saveLevelResult(any())
            } returns Unit

            advanceUntilIdle()

            val result = LevelResult(
                levelNumber = 1,
                stars = 3,
                correctAnswers = 5,
                totalQuestions = 5,
                score = 100,
                timeSpent = 30_000L
            )

            viewModel.onEvent(
                JourneyEvent.CompleteLevel(result)
            )

            advanceUntilIdle()

            coVerify(exactly = 1) {
                journeyRepository.saveLevelResult(result)
            }

            coVerify(atLeast = 2) {
                journeyRepository.getProgress()
            }

            val state = viewModel.state.value

            assert(state is JourneyState.Content)

            val content = state as JourneyState.Content

            assertEquals(progress, content.progress)
            assertEquals(
                LevelConfig.getAllLevels(),
                content.levels
            )
        }

    @Test
    fun `Reset progress clears repository and reloads content`() =
        runTest(testDispatcher) {
            coEvery {
                journeyRepository.resetProgress()
            } returns Unit

            advanceUntilIdle()

            viewModel.onEvent(
                JourneyEvent.ResetProgress
            )

            advanceUntilIdle()

            coVerify(exactly = 1) {
                journeyRepository.resetProgress()
            }

            coVerify(atLeast = 2) {
                journeyRepository.getProgress()
            }

            val state = viewModel.state.value

            assert(state is JourneyState.Content)

            val content = state as JourneyState.Content

            assertEquals(progress, content.progress)
            assertEquals(
                LevelConfig.getAllLevels(),
                content.levels
            )
        }

    @Test
    fun `Reset to content loads current progress`() =
        runTest(testDispatcher) {
            advanceUntilIdle()

            viewModel.onEvent(
                JourneyEvent.ResetToContent
            )

            advanceUntilIdle()

            coVerify(atLeast = 2) {
                journeyRepository.getProgress()
            }

            val state = viewModel.state.value

            assert(state is JourneyState.Content)

            val content = state as JourneyState.Content

            assertEquals(progress, content.progress)
            assertEquals(
                LevelConfig.getAllLevels(),
                content.levels
            )
        }

    @Test
    fun `Play click sound delegates to sound player`() =
        runTest(testDispatcher) {
            advanceUntilIdle()

            viewModel.playClickSound()

            verify(exactly = 1) {
                soundPlayer.playClick()
            }
        }

    @Test
    fun `Restart level reloads questions and changes state to level ready`() =
        runTest(testDispatcher) {
            advanceUntilIdle()

            val level = LevelConfig.getAllLevels().first()

            val questions =
                emptyList<com.abvsoft.compare.domain.model.Question>()

            coEvery {
                questionRepository.getQuestionsByDifficulty(
                    difficulty = level.difficulty.value,
                    count = level.questionsCount
                )
            } returns questions

            viewModel.restartLevel(level.levelNumber)

            advanceUntilIdle()

            val state = viewModel.state.value

            assert(state is JourneyState.LevelReady)

            val levelReady = state as JourneyState.LevelReady

            assertEquals(level, levelReady.levelConfig)
            assertEquals(questions, levelReady.questions)

            coVerify(atLeast = 2) {
                journeyRepository.getProgress()
            }

            coVerify(exactly = 1) {
                questionRepository.getQuestionsByDifficulty(
                    difficulty = level.difficulty.value,
                    count = level.questionsCount
                )
            }
        }
}