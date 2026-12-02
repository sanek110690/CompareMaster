package com.abvsoft.compare.presentation.screen.game

import androidx.lifecycle.SavedStateHandle
import com.abvsoft.compare.core.ads.AdManager
import com.abvsoft.compare.core.ads.InterstitialManager
import com.abvsoft.compare.core.analytics.GameAnalytics
import com.abvsoft.compare.core.manager.RatingManager
import com.abvsoft.compare.core.manager.VibrationManager
import com.abvsoft.compare.core.notifications.NotificationScheduler
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.data.local.database.dao.AnswerHistoryDao
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.core.util.localEpochDay
import com.abvsoft.compare.domain.model.DailyChallengeData
import com.abvsoft.compare.domain.model.Difficulty
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.domain.model.WheelReward
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.every
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.flowOf
import io.mockk.mockk
import io.mockk.verify
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.delay
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.advanceUntilIdle
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runCurrent
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class GameViewModelTest {

    private val testDispatcher = StandardTestDispatcher()

    private val questionRepository: QuestionRepository = mockk()
    private val gameStatsRepository: GameStatsRepository = mockk(relaxed = true)
    private val settingsRepository: SettingsRepository = mockk(relaxed = true)
    private val achievementManager: AchievementManager = mockk(relaxed = true)
    private val soundPlayer: SoundPlayer = mockk(relaxed = true)
    private val vibrationManager: VibrationManager = mockk(relaxed = true)
    private val ratingManager: RatingManager = mockk(relaxed = true)
    private val adManager: AdManager = mockk(relaxed = true)

    private val interstitialManager: InterstitialManager = mockk(relaxed = true)

    private val gameAnalytics: GameAnalytics = mockk(relaxed = true)

    private val notificationScheduler: NotificationScheduler = mockk(relaxed = true)
    private val answerHistoryDao = mockk<AnswerHistoryDao>(relaxed = true)

    @Before
    fun setUp() {
        Dispatchers.setMain(testDispatcher)
        Question.shuffleEnabled = false
        // Проверка ачивок ивентов читает observeEventData().first() на финише игры.
        every { settingsRepository.observeEventData(any()) } returns flowOf(EventChallengeData())
        every { settingsRepository.observeSelectedGenres() } returns flowOf("")
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
        Question.shuffleEnabled = true
    }

    /** Верный ответ — тап по варианту с correctIndex. */
    private fun correctAnswer(question: Question): GameEvent.Answer =
        GameEvent.Answer(question.correctIndex)

    /** Неверный ответ — соседний вариант по модулю 4. */
    private fun wrongAnswer(question: Question): GameEvent.Answer =
        GameEvent.Answer((question.correctIndex + 1) % 4)

    @Test
    fun `Classic game loads first question and enters active state`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        val viewModel = createViewModel()

        // When
        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(questions.first(), activeState.currentQuestion)
        assertEquals(1, activeState.questionNumber)
        assertEquals(15, activeState.totalQuestions)
        assertEquals(0, activeState.score)
        assertEquals(0, activeState.correctAnswers)
        assertEquals(null, activeState.livesRemaining)
        assertEquals(null, activeState.timeRemaining)
        assertEquals(null, activeState.skipsRemaining)

        assertNotNull(activeState.currentQuestion)
    }

    @Test
    fun `Correct answer increases score and moves to next question`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        val viewModel = createViewModel()

        advanceUntilIdle()

        val initialState = viewModel.state.value as GameState.Active

        // When
        viewModel.onEvent(correctAnswer(questions[0]))
        viewModel.onEvent(GameEvent.NextQuestion)

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(2, activeState.questionNumber)
        assertEquals(questions[1], activeState.currentQuestion)
        assertEquals(1, activeState.correctAnswers)
        assertTrue(activeState.score > initialState.score)
    }

    @Test
    fun `Wrong answer does not increase score or correct answers`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        val viewModel = createViewModel()

        advanceUntilIdle()

        val initialState = viewModel.state.value as GameState.Active

        // When
        viewModel.onEvent(wrongAnswer(questions[0]))

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(1, activeState.questionNumber)
        assertEquals(questions.first(), activeState.currentQuestion)
        assertEquals(0, activeState.correctAnswers)
        assertEquals(initialState.score, activeState.score)
    }

    @Test
    fun `Next question moves to the next question`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        val viewModel = createViewModel()

        advanceUntilIdle()

        // When
        viewModel.onEvent(GameEvent.NextQuestion)

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(2, activeState.questionNumber)
        assertEquals(questions[1], activeState.currentQuestion)
        assertEquals(0, activeState.score)
        assertEquals(0, activeState.correctAnswers)
    }

    @Test
    fun `Wrong answer in Perfect mode ends the game`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(
            modeId = "perfect"
        )

        advanceUntilIdle()

        // When — неверный ответ: шторка фидбека, затем закрытие → GameOver
        viewModel.onEvent(wrongAnswer(questions[0]))
        advanceUntilIdle()

        // Then — ещё Active (шторка открыта)
        assertTrue("Expected Active state after wrong answer", viewModel.state.value is GameState.Active)

        // When — шторка закрыта
        viewModel.onEvent(GameEvent.DismissFeedback)
        advanceUntilIdle()

        // Then — GameOver
        val state = viewModel.state.value
        assertTrue("Expected GameOver state, but was $state", state is GameState.GameOver)

        val gameOverState = state as GameState.GameOver
        assertEquals(0, gameOverState.finalScore)
        assertEquals(0, gameOverState.correctAnswers)
        assertEquals(1, gameOverState.totalQuestions)
    }

    @Test
    fun `Correct answer in Perfect mode increases score and correct answers`() =
        runTest(testDispatcher) {
            // Given
            val questions = createQuestions(20)

            coEvery {
                questionRepository.getQuestions(20)
            } returns questions

            val viewModel = createViewModel(
                modeId = "perfect"
            )

            advanceUntilIdle()

            val initialState = viewModel.state.value as GameState.Active

            // When
            viewModel.onEvent(correctAnswer(questions[0]))
            viewModel.onEvent(GameEvent.NextQuestion)

            advanceUntilIdle()

            // Then
            val state = viewModel.state.value

            assertTrue(
                "Expected Active state, but was $state",
                state is GameState.Active
            )

            val activeState = state as GameState.Active

            assertEquals(2, activeState.questionNumber)
            assertEquals(questions[1], activeState.currentQuestion)
            assertEquals(1, activeState.correctAnswers)
            assertTrue(activeState.score > initialState.score)
        }

    @Test
    fun `AllIn game starts with a zero bank`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "all_in")

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value
        assertTrue("Expected Active state, but was $state", state is GameState.Active)

        val activeState = state as GameState.Active
        assertEquals(0, activeState.score)
        assertEquals(1, activeState.questionNumber)
        // Бесконечный режим: totalQuestions = пройденные вопросы
        assertEquals(1, activeState.totalQuestions)
    }

    @Test
    fun `First correct answer in AllIn gives 25`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "all_in")
        advanceUntilIdle()

        // When
        viewModel.onEvent(correctAnswer(questions[0]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        // Then — 0 → 25: первый верный ответ даёт стартовые 25
        val activeState = viewModel.state.value as GameState.Active
        assertEquals(GameMode.ALL_IN_FIRST_CORRECT, activeState.score)
        assertEquals(1, activeState.correctAnswers)
    }

    @Test
    fun `Next correct answer in AllIn doubles the bank`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "all_in")
        advanceUntilIdle()

        // When — два верных ответа: 0 → 25 → 50
        viewModel.onEvent(correctAnswer(questions[0]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        viewModel.onEvent(correctAnswer(questions[1]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        // Then
        val activeState = viewModel.state.value as GameState.Active
        assertEquals(GameMode.ALL_IN_FIRST_CORRECT * 2, activeState.score)
        assertEquals(2, activeState.correctAnswers)
    }

    @Test
    fun `Wrong answer in AllIn burns the bank and ends game after feedback`() =
        runTest(testDispatcher) {
            // Given
            val questions = createQuestions(20)

            coEvery {
                questionRepository.getQuestions(20)
            } returns questions

            val viewModel = createViewModel(modeId = "all_in")
            advanceUntilIdle()

            // When — неверный ответ: банк сгорает, но партия ещё активна (шторка)
            viewModel.onEvent(wrongAnswer(questions[0]))
            advanceUntilIdle()

            val duringFeedback = viewModel.state.value
            assertTrue(
                "Expected Active state, but was $duringFeedback",
                duringFeedback is GameState.Active
            )
            assertEquals(0, (duringFeedback as GameState.Active).score)

            // «Продолжить» в шторке — теперь итог
            viewModel.onEvent(GameEvent.DismissFeedback)
            advanceUntilIdle()

            // Then
            val gameOver = viewModel.state.value
            assertTrue(
                "Expected GameOver state, but was $gameOver",
                gameOver is GameState.GameOver
            )
            val gameOverState = gameOver as GameState.GameOver
            assertEquals(0, gameOverState.finalScore)
            assertEquals(0, gameOverState.correctAnswers)
            assertEquals(1, gameOverState.totalQuestions)
        }

    @Test
    fun `Cash out in AllIn ends game with the current bank`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "all_in")
        advanceUntilIdle()

        // Два верных ответа: 0 → 25 → 50
        viewModel.onEvent(correctAnswer(questions[0]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        viewModel.onEvent(correctAnswer(questions[1]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        // When
        viewModel.onEvent(GameEvent.CashOut)
        advanceUntilIdle()

        // Then — забранный банк: без бонуса «без ошибок» и без удвоения за рекламу
        val gameOver = viewModel.state.value
        assertTrue(
            "Expected GameOver state, but was $gameOver",
            gameOver is GameState.GameOver
        )
        val gameOverState = gameOver as GameState.GameOver
        assertEquals(GameMode.ALL_IN_FIRST_CORRECT * 2, gameOverState.finalScore)
        assertEquals(false, gameOverState.canDoubleScore)
    }

    @Test
    fun `Cash out at zero bank ends game with zero score`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "all_in")
        advanceUntilIdle()

        // When — на нуле кнопки «Забрать» в UI нет, но событие обрабатывается корректно
        viewModel.onEvent(GameEvent.CashOut)
        advanceUntilIdle()

        // Then
        val gameOver = viewModel.state.value
        assertTrue(
            "Expected GameOver state, but was $gameOver",
            gameOver is GameState.GameOver
        )
        val gameOverState = gameOver as GameState.GameOver
        assertEquals(0, gameOverState.finalScore)
        assertEquals(0, gameOverState.totalQuestions)
    }

    @Test
    fun `Game start logs mode_started analytics event`() = runTest(testDispatcher) {
        // Given
        coEvery {
            questionRepository.getQuestions(15)
        } returns createQuestions(15)

        // When
        val viewModel = createViewModel(modeId = "classic")
        advanceUntilIdle()

        // Then — старт партии пишет режим в аналитику
        assertTrue(viewModel.state.value is GameState.Active)
        verify { gameAnalytics.logModeStarted("classic") }
    }

    @Test
    fun `Second chance restores half of the burned bank and continues the game`() =
        runTest(testDispatcher) {
            // Given
            val questions = createQuestions(20)

            coEvery {
                questionRepository.getQuestions(20)
            } returns questions

            val viewModel = createViewModel(modeId = "all_in")
            advanceUntilIdle()

            // Один верный ответ: банк 25
            viewModel.onEvent(correctAnswer(questions[0]))
            viewModel.onEvent(GameEvent.NextQuestion)
            advanceUntilIdle()

            // Неверный ответ на questions[1]: банк сгорел, в состоянии оффер «Второй шанс»
            viewModel.onEvent(wrongAnswer(questions[1]))
            advanceUntilIdle()

            val burnedState = viewModel.state.value as GameState.Active
            assertEquals(0, burnedState.score)
            assertEquals(12, burnedState.secondChanceBank) // половина от 25

            // When — Rewarded просмотрен
            viewModel.onEvent(GameEvent.SecondChanceWithAd)
            advanceUntilIdle()

            // Then — банк восстановлен наполовину, партия продолжается
            val restoredState = viewModel.state.value
            assertTrue(
                "Expected Active state, but was $restoredState",
                restoredState is GameState.Active
            )
            val restored = restoredState as GameState.Active
            assertEquals(12, restored.score)
            assertEquals(null, restored.secondChanceBank)

            // Аналитика: оффер был показан, шанс использован (вернули 12)
            verify { gameAnalytics.logSecondChanceShown() }
            verify { gameAnalytics.logSecondChanceUsed(12) }

            // «Продолжить» в шторке ведёт к новому вопросу, а не в GameOver
            viewModel.onEvent(GameEvent.DismissFeedback)
            advanceUntilIdle()

            val nextState = viewModel.state.value
            assertTrue(
                "Expected Active state, but was $nextState",
                nextState is GameState.Active
            )
            assertEquals(3, (nextState as GameState.Active).questionNumber)
        }

    @Test
    fun `Second chance can be used only once per game`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "all_in")
        advanceUntilIdle()

        // 25 → ошибка → 12 → снова ошибка (банк 12 сгорел, оффер 6).
        viewModel.onEvent(correctAnswer(questions[0]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        viewModel.onEvent(wrongAnswer(questions[1]))
        advanceUntilIdle()
        viewModel.onEvent(GameEvent.SecondChanceWithAd)
        advanceUntilIdle()

        // «Продолжить» в шторке — переход к следующему вопросу (иначе новый
        // Answer игнорируется: вопрос ещё «отвеченный»).
        viewModel.onEvent(GameEvent.DismissFeedback)
        advanceUntilIdle()

        viewModel.onEvent(wrongAnswer(questions[2]))
        advanceUntilIdle()

        val secondBurn = viewModel.state.value as GameState.Active
        assertEquals(0, secondBurn.score)
        assertEquals(6, secondBurn.secondChanceBank)

        // When — повторный «Второй шанс» должен быть проигнорирован
        viewModel.onEvent(GameEvent.SecondChanceWithAd)
        advanceUntilIdle()

        // Then — банк не вернулся, шторка закрывается в GameOver
        val stateAfterRetry = viewModel.state.value
        assertTrue(
            "Expected Active state, but was $stateAfterRetry",
            stateAfterRetry is GameState.Active
        )
        assertEquals(0, (stateAfterRetry as GameState.Active).score)

        viewModel.onEvent(GameEvent.DismissFeedback)
        advanceUntilIdle()

        val gameOver = viewModel.state.value
        assertTrue(
            "Expected GameOver state, but was $gameOver",
            gameOver is GameState.GameOver
        )
        assertEquals(0, (gameOver as GameState.GameOver).finalScore)
    }

    @Test
    fun `Wrong answer in Survival mode loses one life`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(
            modeId = "survival"
        )

        advanceUntilIdle()

        val initialState = viewModel.state.value as GameState.Active

        assertEquals(3, initialState.livesRemaining)

        // When
        viewModel.onEvent(wrongAnswer(questions[0]))

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected LifeLost state, but was $state",
            state is GameState.LifeLost
        )

        val lifeLostState = state as GameState.LifeLost

        assertEquals(2, lifeLostState.livesRemaining)
    }

    @Test
    fun `Accept life lost after losing a life moves to next question`() = runTest(testDispatcher) {
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "survival")

        advanceUntilIdle()

        viewModel.onEvent(wrongAnswer(questions[0]))
        advanceUntilIdle()

        assertTrue(viewModel.state.value is GameState.LifeLost)

        viewModel.onEvent(GameEvent.AcceptLifeLost)
        advanceUntilIdle()

        val state = viewModel.state.value
        assertTrue("Expected Active state, but was $state", state is GameState.Active)

        val activeState = state as GameState.Active
        assertEquals(2, activeState.questionNumber)
        assertEquals(questions[1], activeState.currentQuestion)
        assertEquals(2, activeState.livesRemaining)   // 3 - 1 = 2
    }

    @Test
    fun `Wrong answer with last life in Survival mode ends the game`() = runTest(testDispatcher) {
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "survival")

        advanceUntilIdle()

        // First life lost
        viewModel.onEvent(wrongAnswer(questions[0]))
        advanceUntilIdle()
        assertTrue(viewModel.state.value is GameState.LifeLost)

        // Continue to question 2
        viewModel.onEvent(GameEvent.AcceptLifeLost)
        advanceUntilIdle()

        // Second life lost
        viewModel.onEvent(wrongAnswer(questions[1]))
        advanceUntilIdle()
        assertTrue(viewModel.state.value is GameState.LifeLost)

        // Continue to question 3
        viewModel.onEvent(GameEvent.AcceptLifeLost)
        advanceUntilIdle()

        // When - last life lost
        viewModel.onEvent(wrongAnswer(questions[2]))
        advanceUntilIdle()

        // LifeLost (not GameOver) — ждём AcceptLifeLost
        assertTrue(viewModel.state.value is GameState.LifeLost)
        assertEquals(0, (viewModel.state.value as GameState.LifeLost).livesRemaining)

        // Игрок отказывается от рекламы → GameOver
        viewModel.onEvent(GameEvent.AcceptLifeLost)
        advanceUntilIdle()

        // Then
        val state = viewModel.state.value
        assertTrue("Expected GameOver state, but was $state", state is GameState.GameOver)

        val gameOverState = state as GameState.GameOver
        assertEquals(0, gameOverState.finalScore)
        assertEquals(0, gameOverState.correctAnswers)
        assertEquals(3, gameOverState.totalQuestions)
    }

    @Test
    fun `Timeout in Classic mode does not increase score or correct answers`() =
        runTest(testDispatcher) {
            // Given
            val questions = createQuestions(15)

            coEvery {
                questionRepository.getQuestions(15)
            } returns questions

            val viewModel = createViewModel(
                modeId = "classic"
            )

            advanceUntilIdle()

            val initialState = viewModel.state.value as GameState.Active

            // When
            viewModel.onEvent(GameEvent.Timeout)

            advanceUntilIdle()

            // Then
            val state = viewModel.state.value

            assertTrue(
                "Expected Active state, but was $state",
                state is GameState.Active
            )

            val activeState = state as GameState.Active

            assertEquals(1, activeState.questionNumber)
            assertEquals(initialState.currentQuestion, activeState.currentQuestion)
            assertEquals(initialState.score, activeState.score)
            assertEquals(initialState.correctAnswers, activeState.correctAnswers)
        }

    @Test
    fun `Timeout in Perfect mode ends the game`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(
            modeId = "perfect"
        )

        advanceUntilIdle()

        // When — таймаут: шторка фидбека, затем закрытие → GameOver
        viewModel.onEvent(GameEvent.Timeout)
        advanceUntilIdle()

        // Then — ещё Active (шторка открыта)
        assertTrue("Expected Active state after timeout", viewModel.state.value is GameState.Active)

        // When — шторка закрыта
        viewModel.onEvent(GameEvent.DismissFeedback)
        advanceUntilIdle()

        // Then — GameOver
        val state = viewModel.state.value
        assertTrue("Expected GameOver state, but was $state", state is GameState.GameOver)

        val gameOverState = state as GameState.GameOver
        assertEquals(0, gameOverState.finalScore)
        assertEquals(0, gameOverState.correctAnswers)
        assertEquals(1, gameOverState.totalQuestions)
    }

    @Test
    fun `Timeout in Survival mode loses one life`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(
            modeId = "survival"
        )

        advanceUntilIdle()

        // When
        viewModel.onEvent(GameEvent.Timeout)

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected LifeLost state, but was $state",
            state is GameState.LifeLost
        )

        val lifeLostState = state as GameState.LifeLost

        assertEquals(2, lifeLostState.livesRemaining)
    }

    @Test
    fun `Skip moves to next question and decreases remaining skips`() = runTest(testDispatcher) {
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel(modeId = "perfect")

        advanceUntilIdle()

        val initialState = viewModel.state.value as GameState.Active

        // Perfect: maxSkips = 1
        assertEquals(1, initialState.skipsRemaining)

        // When
        viewModel.onEvent(GameEvent.Skip)
        advanceUntilIdle()

        // Then
        val state = viewModel.state.value
        assertTrue(state is GameState.Active)

        val activeState = state as GameState.Active
        assertEquals(2, activeState.questionNumber)
        assertEquals(questions[1], activeState.currentQuestion)
        assertEquals(0, activeState.skipsRemaining)   // 1 - 1 = 0
        assertEquals(0, activeState.correctAnswers)
        assertEquals(0, activeState.score)
    }

    @Test
    fun `TimeAttack game starts with correct time remaining`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        val viewModel = createViewModel(modeId = "time_attack")

        // When
        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(1, activeState.questionNumber)
        assertEquals(15, activeState.totalQuestions)
        assertEquals(15_000L, activeState.timeRemaining)
        assertEquals(0, activeState.score)
        assertEquals(0, activeState.correctAnswers)
    }

    @Test
    fun `Restart resets game state and loads questions again`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        val viewModel = createViewModel()

        advanceUntilIdle()

        // When
        viewModel.onEvent(correctAnswer(questions.first()))
        advanceUntilIdle()

        viewModel.onEvent(GameEvent.Restart)
        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(questions.first(), activeState.currentQuestion)
        assertEquals(1, activeState.questionNumber)
        assertEquals(15, activeState.totalQuestions)
        assertEquals(0, activeState.score)
        assertEquals(0, activeState.correctAnswers)
        assertEquals(null, activeState.livesRemaining)
        assertEquals(null, activeState.timeRemaining)
        assertEquals(null, activeState.skipsRemaining)
    }

    @Test
    fun `Timeout in Classic mode keeps current question active`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        val viewModel = createViewModel()

        advanceUntilIdle()

        val initialState = viewModel.state.value as GameState.Active

        // When
        viewModel.onEvent(GameEvent.Timeout)
        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(initialState.currentQuestion, activeState.currentQuestion)
        assertEquals(initialState.questionNumber, activeState.questionNumber)
        assertEquals(initialState.score, activeState.score)
        assertEquals(initialState.correctAnswers, activeState.correctAnswers)
    }

    @Test
    fun `Skip does nothing after maximum skips are used`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        val viewModel = createViewModel("perfect")

        advanceUntilIdle()

        // When
        viewModel.onEvent(GameEvent.Skip)
        advanceUntilIdle()

        viewModel.onEvent(GameEvent.Skip)
        advanceUntilIdle()

        viewModel.onEvent(GameEvent.Skip)
        advanceUntilIdle()

        val stateAfterMaxSkips = viewModel.state.value as GameState.Active

        // One more skip after reaching the limit
        viewModel.onEvent(GameEvent.Skip)
        advanceUntilIdle()

        // Then
        val finalState = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $finalState",
            finalState is GameState.Active
        )

        val activeState = finalState as GameState.Active

        assertEquals(
            stateAfterMaxSkips.questionNumber,
            activeState.questionNumber
        )

        assertEquals(
            stateAfterMaxSkips.currentQuestion,
            activeState.currentQuestion
        )

        assertEquals(
            0,
            activeState.skipsRemaining
        )
    }

    @Test
    fun `Daily challenge first completion is recorded in stats`() = runTest(testDispatcher) {
        // Партия из одного вопроса — доводим до конца, чтобы сработал endGame.
        val questions = createQuestions(1)
        coEvery {
            questionRepository.getDailyChallengeQuestions(any(), any())
        } returns questions
        every {
            settingsRepository.observeDailyChallenge()
        } returns MutableStateFlow(DailyChallengeData())

        val viewModel = createViewModel(modeId = "daily")

        advanceUntilIdle()

        viewModel.onEvent(correctAnswer(questions[0]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        assertTrue(
            "Expected GameOver state, but was ${viewModel.state.value}",
            viewModel.state.value is GameState.GameOver
        )

        // Первая попытка дня: dayNumber, score, correct, total — secondAttempt=false по умолчанию.
        coVerify { settingsRepository.completeDailyChallenge(any(), any(), any(), any(), secondAttempt = false) }
        coVerify { gameStatsRepository.saveResult(any()) }
    }

    @Test
    fun `Daily challenge replay on the same day is not recorded`() = runTest(testDispatcher) {
        val questions = createQuestions(1)
        coEvery {
            questionRepository.getDailyChallengeQuestions(any(), any())
        } returns questions
        every {
            settingsRepository.observeDailyChallenge()
        } returns MutableStateFlow(DailyChallengeData(lastDay = localEpochDay()))

        val viewModel = createViewModel(modeId = "daily")

        advanceUntilIdle()

        viewModel.onEvent(correctAnswer(questions[0]))
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        assertTrue(
            "Expected GameOver state, but was ${viewModel.state.value}",
            viewModel.state.value is GameState.GameOver
        )

        // Повтор в тот же день: ни серии/итога, ни статистики, ни счёта игр.
        coVerify(exactly = 0) {
            settingsRepository.completeDailyChallenge(any(), any(), any(), any(), any<Boolean>())
        }
        coVerify(exactly = 0) { gameStatsRepository.saveResult(any()) }
        coVerify(exactly = 0) { ratingManager.incrementGamesPlayed() }
    }

    @Test
    fun `Empty questions result in GameOver state`() = runTest(testDispatcher) {
        // Given
        coEvery {
            questionRepository.getQuestions(15)
        } returns emptyList()

        // When
        val viewModel = createViewModel()

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected GameOver state, but was $state",
            state is GameState.GameOver
        )

        val gameOverState = state as GameState.GameOver

        assertEquals(0, gameOverState.finalScore)
        assertEquals(0, gameOverState.correctAnswers)
        assertEquals(0, gameOverState.totalQuestions)
        assertTrue(gameOverState.newAchievements.isEmpty())
    }

    @Test
    fun `Survival loads next batch after last question`() = runTest(testDispatcher) {
        // Given
        val firstBatch = createQuestions(20)
        val secondBatch = createQuestions(20).mapIndexed { index, question ->
            question.copy(
                id = "batch2_$index"
            )
        }

        coEvery {
            questionRepository.getQuestions(20)
        } returns firstBatch

        coEvery {
            questionRepository.getQuestionsByDifficulty(
                difficulty = 1,
                count = 20
            )
        } returns secondBatch

        val viewModel = createViewModel(
            modeId = "survival"
        )

        advanceUntilIdle()

        // When
        repeat(20) {
            viewModel.onEvent(GameEvent.NextQuestion)
            advanceUntilIdle()
        }

        // Then
        val state = viewModel.state.value

        assertTrue(
            "Expected Active state, but was $state",
            state is GameState.Active
        )

        val activeState = state as GameState.Active

        assertEquals(21, activeState.questionNumber)
        assertEquals(secondBatch.first(), activeState.currentQuestion)
        assertEquals(21, activeState.totalQuestions)
        assertEquals(3, activeState.livesRemaining)
    }

    @Test
    fun `Duplicate answer arriving while the first one is saving is ignored`() =
        runTest(testDispatcher) {
            // Given
            val questions = createQuestions(15)

            coEvery {
                questionRepository.getQuestions(15)
            } returns questions

            // Сохранение серии «зависает»: именно в это окно, пока первый ответ
            // ещё не дописан, проскакивало второе событие
            coEvery {
                gameStatsRepository.incrementGlobalStreak()
            } coAnswers {
                delay(1_000)
                1
            }

            val viewModel = createViewModel()

            advanceUntilIdle()

            // When
            viewModel.onEvent(correctAnswer(questions[0]))
            runCurrent()

            // Второй ответ и тайм-аут приходят, пока первый ещё сохраняется
            viewModel.onEvent(correctAnswer(questions[0]))
            viewModel.onEvent(GameEvent.Timeout)
            runCurrent()

            // Даём первому ответу досчитаться
            advanceUntilIdle()

            // Состояние обновляется на следующем вопросе
            viewModel.onEvent(GameEvent.NextQuestion)

            advanceUntilIdle()

            // Then — зачтён ровно один ответ, тайм-аут проигнорирован
            val state = viewModel.state.value as GameState.Active

            assertEquals(1, state.correctAnswers)
            assertEquals(10, state.score)

            coVerify(exactly = 1) {
                gameStatsRepository.incrementGlobalStreak()
            }

            coVerify(exactly = 0) {
                gameStatsRepository.resetGlobalStreak()
            }
        }

    @Test
    fun `Timeout right after the answer does not end the game in Perfect mode`() =
        runTest(testDispatcher) {
            // Given
            val questions = createQuestions(20)

            coEvery {
                questionRepository.getQuestions(20)
            } returns questions

            val viewModel = createViewModel(modeId = "perfect")

            advanceUntilIdle()

            // When — таймер успел сработать в том же кадре, что и ответ
            viewModel.onEvent(correctAnswer(questions[0]))
            viewModel.onEvent(GameEvent.Timeout)

            advanceUntilIdle()

            // Then — тайм-аут проигнорирован, игра не завершилась
            val state = viewModel.state.value

            assertTrue(
                "Timeout не должен завершать игру после ответа, но было $state",
                state is GameState.Active
            )

            // Тайм-аут не должен был сбросить глобальную серию
            coVerify(exactly = 0) {
                gameStatsRepository.resetGlobalStreak()
            }

            // Ответ зачтён ровно один раз: состояние обновляется на следующем вопросе
            viewModel.onEvent(GameEvent.NextQuestion)
            advanceUntilIdle()

            assertEquals(1, (viewModel.state.value as GameState.Active).correctAnswers)
        }

    @Test
    fun `Wheel x2 bonus doubles points while it is active`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        // Приз колеса «×2 очки» активен: дедлайн далеко в будущем.
        coEvery {
            settingsRepository.getWheelDoubleScoreUntil()
        } returns Long.MAX_VALUE / 2

        val viewModel = createViewModel()

        advanceUntilIdle()

        // When
        viewModel.onEvent(correctAnswer(questions[0]))
        advanceUntilIdle()
        viewModel.onEvent(GameEvent.NextQuestion)
        advanceUntilIdle()

        // Then — лёгкий вопрос даёт 10 очков, с ×2 становится 20
        val state = viewModel.state.value as GameState.Active

        assertEquals(20, state.score)
    }

    @Test
    fun `Free fifty from wheel applies hint without ad`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        // Колесо выдало заряд бесплатной подсказки 50/50.
        coEvery {
            settingsRepository.getFreeHintCount(WheelReward.FreeFifty)
        } returns 1
        coEvery {
            settingsRepository.consumeFreeHint(WheelReward.FreeFifty)
        } returns true

        val viewModel = createViewModel()

        advanceUntilIdle()

        // When — подсказка применена без рекламы
        viewModel.useFreeFiftyFifty()
        advanceUntilIdle()

        // Then — заряд списан, два неверных варианта скрыты
        coVerify(exactly = 1) {
            settingsRepository.consumeFreeHint(WheelReward.FreeFifty)
        }

        val state = viewModel.state.value as GameState.Active
        assertEquals(2, state.hintHiddenOptions.size)
    }

    @Test
    fun `Free freeze from wheel pauses timer without ad`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        coEvery {
            settingsRepository.getFreeHintCount(WheelReward.FreeFreeze)
        } returns 1
        coEvery {
            settingsRepository.consumeFreeHint(WheelReward.FreeFreeze)
        } returns true

        // Заморозка имеет смысл только в режиме с таймером.
        val viewModel = createViewModel(modeId = "time_attack")

        advanceUntilIdle()

        // When
        viewModel.useFreeFreezeTime()
        advanceUntilIdle()

        // Then — таймер заморожен, заряд списан
        coVerify(exactly = 1) {
            settingsRepository.consumeFreeHint(WheelReward.FreeFreeze)
        }

        val state = viewModel.state.value as GameState.Active
        assertEquals(true, state.isTimeFrozen)
    }

    @Test
    fun `Free phone friend from wheel gives advice without ad`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(15)

        coEvery {
            questionRepository.getQuestions(15)
        } returns questions

        coEvery {
            settingsRepository.getFreeHintCount(WheelReward.FreeFriend)
        } returns 1
        coEvery {
            settingsRepository.consumeFreeHint(WheelReward.FreeFriend)
        } returns true

        val viewModel = createViewModel()

        advanceUntilIdle()

        // When
        viewModel.useFreePhoneFriend()
        advanceUntilIdle()

        // Then — совет получен, рекламные частоты не тронуты
        coVerify(exactly = 1) {
            settingsRepository.consumeFreeHint(WheelReward.FreeFriend)
        }
        coVerify(exactly = 0) {
            interstitialManager.markRewardedShown()
        }

        val state = viewModel.state.value as GameState.Active
        assertNotNull(state.phoneFriendAdvice)
    }

    @Test
    fun `Free skip from wheel skips question without ad`() = runTest(testDispatcher) {
        // Given
        val questions = createQuestions(20)

        coEvery {
            questionRepository.getQuestions(20)
        } returns questions

        coEvery {
            settingsRepository.getFreeHintCount(WheelReward.FreeSkip)
        } returns 1
        coEvery {
            settingsRepository.consumeFreeHint(WheelReward.FreeSkip)
        } returns true

        // Скип за заряд колеса — режим «Без ошибок».
        val viewModel = createViewModel(modeId = "perfect")

        advanceUntilIdle()

        // When
        viewModel.useFreeSkip()
        advanceUntilIdle()

        // Then — вопрос пропущен без рекламы, на экране следующий
        coVerify(exactly = 1) {
            settingsRepository.consumeFreeHint(WheelReward.FreeSkip)
        }

        val state = viewModel.state.value as GameState.Active
        assertEquals("test_q2", state.currentQuestion.id)
    }

    private fun createViewModel(
        modeId: String = "classic"
    ): GameViewModel {
        val savedStateHandle = SavedStateHandle(
            mapOf("modeId" to modeId)
        )

        return GameViewModel(
            questionRepository = questionRepository,
            gameStatsRepository = gameStatsRepository,
            achievementManager = achievementManager,
            soundPlayer = soundPlayer,
            vibrationManager = vibrationManager,
            ratingManager = ratingManager,
            savedStateHandle = savedStateHandle,
            adManager = adManager,
            interstitialManager = interstitialManager,
            gameAnalytics = gameAnalytics,
            settingsRepository = settingsRepository,
            notificationScheduler = notificationScheduler,
            answerHistoryDao = answerHistoryDao
        )
    }

    private fun createQuestions(count: Int): List<Question> {
        return (1..count).map { index ->
            Question(
                id = "test_q$index",
                text = "Test question $index",
                options = listOf("Alpha $index", "Beta $index", "Gamma $index", "Delta $index"),
                correctIndex = index % 4,
                explanation = "Test explanation $index",
                difficulty = Difficulty.EASY,
                imageUrl = null
            )
        }
    }
}
