package com.abvsoft.compare.presentation.screen.duel

import android.content.Context
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.R
import com.abvsoft.compare.core.ads.InterstitialManager
import com.abvsoft.compare.core.analytics.GameAnalytics
import com.abvsoft.compare.core.manager.VibrationManager
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.domain.model.Difficulty
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.cancel
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.TestScope
import kotlinx.coroutines.test.advanceTimeBy
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runCurrent
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test

/**
 * Тесты движка «Дуэли» (4 варианта ответа, 20 с на вопрос). Таймеры движка
 * самоповторяющиеся (20с на вопрос → 0.9с пауза → новый вопрос, вопросы
 * докидываются бесконечно), поэтому advanceUntilIdle не используется —
 * только runCurrent / advanceTimeBy по шагам, а в конце каждого теста
 * viewModelScope гасится ([DuelViewModel.shutdown]): иначе финальная
 * прокрутка планировщика уходит в бесконечный цикл.
 *
 * Бот детерминирован через [stubRandom]: первый бросок — задержка
 * «раздумий» (доля от диапазона профиля), второй — точность ответа.
 */
@OptIn(ExperimentalCoroutinesApi::class)
class DuelViewModelTest {

    private val testDispatcher = StandardTestDispatcher()

    private val questionRepository: QuestionRepository = mockk()
    private val settingsRepository: SettingsRepository = mockk(relaxed = true)
    private val soundPlayer: SoundPlayer = mockk(relaxed = true)
    private val vibrationManager: VibrationManager = mockk(relaxed = true)
    private val gameAnalytics: GameAnalytics = mockk(relaxed = true)
    private val interstitialManager: InterstitialManager = mockk(relaxed = true)
    private val context: Context = mockk(relaxed = true)

    @Before
    fun setUp() {
        Dispatchers.setMain(testDispatcher)
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    private fun createViewModel(
        player1: String = "Аня",
        player2: String = "Борис",
        botDifficulty: Int = 0
    ): DuelViewModel {
        val savedStateHandle = SavedStateHandle(
            mapOf(
                "player1" to player1,
                "player2" to player2,
                "botDifficulty" to botDifficulty
            )
        )
        return DuelViewModel(
            savedStateHandle = savedStateHandle,
            questionRepository = questionRepository,
            settingsRepository = settingsRepository,
            soundPlayer = soundPlayer,
            vibrationManager = vibrationManager,
            gameAnalytics = gameAnalytics,
            interstitialManager = interstitialManager,
            context = context
        )
    }

    /**
     * Старт матча: прокачивает планировщик до появления первого вопроса
     * (загрузка → отсчёт 3-2-1 → вопрос). Двойной шаг — resume после
     * mockk-стаба может потребовать второй dispatch.
     */
    private fun TestScope.startMatch() {
        advanceTimeBy(1)
        runCurrent()
        runCurrent()
        advanceTimeBy(DuelViewModel.COUNTDOWN_STEP_MILLIS * 3)
        runCurrent()
        runCurrent()
    }

    /** Гасит самоповторяющиеся таймеры дуэли перед завершением теста. */
    private fun DuelViewModel.shutdown() {
        viewModelScope.cancel()
    }

    /** Двигает виртуальное время через паузу между розыгрышами. */
    private fun TestScope.passRoundPause() {
        testScheduler.advanceTimeBy(900)
        runCurrent()
    }

    /**
     * Детерминирует бота: значения выдаются по порядку на каждый вызов
     * [DuelViewModel.random01] (задержка, точность, затем — следующий
     * раунд...); после исчерпания повторяется последнее.
     */
    private fun stubRandom(viewModel: DuelViewModel, vararg values: Double) {
        val iterator = values.iterator()
        val last = values.last()
        viewModel.random01 = { if (iterator.hasNext()) iterator.next() else last }
    }

    private fun correctAnswer(question: Question): Int = question.correctIndex

    private fun wrongAnswer(question: Question): Int = (question.correctIndex + 1) % 4

    private fun createQuestions(count: Int): List<Question> {
        return (1..count).map { index ->
            Question(
                id = "test_q$index",
                text = "Test question $index",
                options = listOf("Option A", "Option B", "Option C", "Option D"),
                correctIndex = index % 4,
                explanation = "Test explanation $index",
                difficulty = Difficulty.EASY
            )
        }
    }

    @Test
    fun `Duel starts with first question and zero scores`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

        val viewModel = createViewModel()
        startMatch()

        val state = viewModel.state.value
        assertTrue(
            "Expected Active state, but was $state",
            state is DuelState.Active
        )
        val active = state as DuelState.Active
        assertEquals("Аня", active.player1Name)
        assertEquals("Борис", active.player2Name)
        assertEquals(0, active.player1Score)
        assertEquals(0, active.player2Score)
        assertEquals(1, active.questionNumber)
        assertFalse(active.player2IsBot)
        assertNull(active.roundResult)
        verify { gameAnalytics.logModeStarted(GameMode.Duel.id) }

        viewModel.shutdown()
    }

    @Test
    fun `Countdown runs before the first question`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

        val viewModel = createViewModel()
        advanceTimeBy(1)
        runCurrent()
        runCurrent()

        // После загрузки — отсчёт, начинающийся с трёх.
        val countdown = viewModel.state.value
        assertTrue(
            "Expected Countdown state, but was $countdown",
            countdown is DuelState.Countdown
        )
        assertEquals(3, (countdown as DuelState.Countdown).secondsRemaining)

        // 700 мс на цифру: 3 → 2 → 1 → первый вопрос.
        advanceTimeBy(DuelViewModel.COUNTDOWN_STEP_MILLIS)
        runCurrent()
        assertEquals(2, (viewModel.state.value as DuelState.Countdown).secondsRemaining)

        advanceTimeBy(DuelViewModel.COUNTDOWN_STEP_MILLIS)
        runCurrent()
        assertEquals(1, (viewModel.state.value as DuelState.Countdown).secondsRemaining)

        advanceTimeBy(DuelViewModel.COUNTDOWN_STEP_MILLIS)
        runCurrent()
        assertTrue(
            "Expected Active state, but was ${viewModel.state.value}",
            viewModel.state.value is DuelState.Active
        )

        viewModel.shutdown()
    }

    @Test
    fun `First correct tap scores and the second player cannot steal the round`() =
        runTest(testDispatcher) {
            coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

            val viewModel = createViewModel()
            startMatch()

            val active = viewModel.state.value as DuelState.Active

            // Оба тапят верно почти одновременно — очко берёт первый (player1).
            viewModel.onAnswer(0, correctAnswer(active.question))
            viewModel.onAnswer(1, correctAnswer(active.question))

            val after = viewModel.state.value as DuelState.Active
            assertEquals(1, after.player1Score)
            assertEquals(0, after.player2Score)
            assertEquals(RoundResult.PlayerPoint(0), after.roundResult)

            // Пауза — следующий вопрос.
            passRoundPause()
            val next = viewModel.state.value as DuelState.Active
            assertEquals(2, next.questionNumber)
            assertNull(next.roundResult)

            viewModel.shutdown()
        }

    @Test
    fun `Wrong answer locks the player and the opponent takes the round`() =
        runTest(testDispatcher) {
            coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

            val viewModel = createViewModel()
            startMatch()

            val active = viewModel.state.value as DuelState.Active

            // player1 ошибся: выбывает до конца розыгрыша, соперник играет дальше.
            viewModel.onAnswer(0, wrongAnswer(active.question))

            val afterWrong = viewModel.state.value as DuelState.Active
            assertTrue(afterWrong.player1AnsweredWrong)
            assertFalse(afterWrong.player2AnsweredWrong)

            // Повторный тап выбывшего игнорируется — даже верный.
            viewModel.onAnswer(0, correctAnswer(active.question))
            val still = viewModel.state.value as DuelState.Active
            assertEquals(0, still.player1Score)
            assertNull(still.roundResult)

            // player2 забирает розыгрыш.
            viewModel.onAnswer(1, correctAnswer(active.question))
            val resolved = viewModel.state.value as DuelState.Active
            assertEquals(1, resolved.player2Score)
            assertEquals(RoundResult.PlayerPoint(1), resolved.roundResult)

            // Флаг промаха сбрасывается на новом вопросе.
            passRoundPause()
            val next = viewModel.state.value as DuelState.Active
            assertFalse(next.player1AnsweredWrong)
            assertFalse(next.player2AnsweredWrong)

            viewModel.shutdown()
        }

    @Test
    fun `After a wrong answer the player can score on the next round`() =
        runTest(testDispatcher) {
            coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

            val viewModel = createViewModel()
            startMatch()

            // player1 ошибается, player2 забирает розыгрыш.
            val q1 = (viewModel.state.value as DuelState.Active).question
            viewModel.onAnswer(0, wrongAnswer(q1))
            viewModel.onAnswer(1, correctAnswer(q1))
            passRoundPause()

            // На новом вопросе player1 снова может играть и берёт очко.
            val q2 = (viewModel.state.value as DuelState.Active).question
            viewModel.onAnswer(0, correctAnswer(q2))

            val resolved = viewModel.state.value as DuelState.Active
            assertEquals(RoundResult.PlayerPoint(0), resolved.roundResult)
            assertEquals(1, resolved.player1Score)

            viewModel.shutdown()
        }

    @Test
    fun `Both players wrong ends the round with no point`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

        val viewModel = createViewModel()
        startMatch()

        val q1 = (viewModel.state.value as DuelState.Active).question
        viewModel.onAnswer(0, wrongAnswer(q1))
        viewModel.onAnswer(1, wrongAnswer(q1))

        val resolved = viewModel.state.value as DuelState.Active
        assertEquals(RoundResult.NoPoint, resolved.roundResult)
        assertEquals(0, resolved.player1Score)
        assertEquals(0, resolved.player2Score)

        // Вопрос ушёл — следующий без очков.
        passRoundPause()
        val next = viewModel.state.value as DuelState.Active
        assertEquals(2, next.questionNumber)

        viewModel.shutdown()
    }

    @Test
    fun `Question timeout ends the round with no point`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

        val viewModel = createViewModel()
        startMatch()

        // Никто не ответил: вопрос уходит по тайм-ауту (20 секунд).
        testScheduler.advanceTimeBy(DuelViewModel.QUESTION_TIMEOUT_MILLIS)
        testScheduler.runCurrent()

        val resolved = viewModel.state.value as DuelState.Active
        assertEquals(RoundResult.NoPoint, resolved.roundResult)

        passRoundPause()
        val next = viewModel.state.value as DuelState.Active
        assertEquals(2, next.questionNumber)
        assertEquals(0, next.player1Score)
        assertEquals(0, next.player2Score)

        viewModel.shutdown()
    }

    @Test
    fun `First player to reach the target score wins the match`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

        val viewModel = createViewModel()
        startMatch()

        // player1 берёт 7 розыгрышей подряд (correctIndex чередуется — отвечаем по факту).
        repeat(GameMode.DUEL_TARGET_SCORE) { round ->
            val active = viewModel.state.value as DuelState.Active
            assertEquals(round + 1, active.questionNumber)
            viewModel.onAnswer(0, correctAnswer(active.question))
            if (round < GameMode.DUEL_TARGET_SCORE - 1) {
                passRoundPause()
            }
        }

        val finished = viewModel.state.value
        assertTrue(
            "Expected Finished state, but was $finished",
            finished is DuelState.Finished
        )
        val result = finished as DuelState.Finished
        assertEquals(0, result.winnerIndex)
        assertEquals(GameMode.DUEL_TARGET_SCORE, result.player1Score)
        assertEquals(0, result.player2Score)
        assertEquals("Аня", result.player1Name)

        viewModel.shutdown()
    }

    @Test
    fun `Rematch resets scores and starts a new match`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)

        val viewModel = createViewModel()
        startMatch()

        // Доводим до победы player1.
        repeat(GameMode.DUEL_TARGET_SCORE) { round ->
            val active = viewModel.state.value as DuelState.Active
            viewModel.onAnswer(0, correctAnswer(active.question))
            if (round < GameMode.DUEL_TARGET_SCORE - 1) {
                passRoundPause()
            }
        }
        assertTrue(viewModel.state.value is DuelState.Finished)

        // Реванш: новый матч с нуля.
        viewModel.rematch()
        startMatch()

        val state = viewModel.state.value
        assertTrue(
            "Expected Active state after rematch, but was $state",
            state is DuelState.Active
        )
        val active = state as DuelState.Active
        assertEquals(0, active.player1Score)
        assertEquals(0, active.player2Score)
        assertEquals(1, active.questionNumber)

        // Старт + реванш = два матча в аналитике.
        verify(exactly = 2) { gameAnalytics.logModeStarted(GameMode.Duel.id) }

        viewModel.shutdown()
    }

    @Test
    fun `Blank names fall back to localized defaults`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)
        every { context.getString(R.string.duel_player_default_1) } returns "Игрок 1"
        every { context.getString(R.string.duel_player_default_2) } returns "Игрок 2"

        val viewModel = createViewModel(player1 = "  ", player2 = "")
        startMatch()

        val active = viewModel.state.value as DuelState.Active
        assertEquals("Игрок 1", active.player1Name)
        assertEquals("Игрок 2", active.player2Name)

        viewModel.shutdown()
    }

    // ─────────────────────────────────────────────────────────────────────
    // Бот
    // ─────────────────────────────────────────────────────────────────────

    @Test
    fun `Bot answers correctly after its delay and scores`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)
        every { context.getString(R.string.duel_bot_name_turtle) } returns "Черепаха"

        val viewModel = createViewModel(player2 = "", botDifficulty = DuelBot.EASY.difficultyValue)
        // Броски бота: задержка = минимум (6 с), ответ верный (0.0 < 0.45).
        stubRandom(viewModel, 0.0, 0.0)

        startMatch()

        val active = viewModel.state.value as DuelState.Active
        assertTrue(active.player2IsBot)
        assertEquals("Черепаха", active.player2Name)
        assertNull(active.roundResult)

        // Бот «думает» 6 секунд и отвечает верным вариантом.
        testScheduler.advanceTimeBy(DuelBot.EASY.minDelayMillis)
        testScheduler.runCurrent()

        val resolved = viewModel.state.value as DuelState.Active
        assertEquals(RoundResult.PlayerPoint(1), resolved.roundResult)
        assertEquals(1, resolved.player2Score)
        assertEquals(0, resolved.player1Score)

        viewModel.shutdown()
    }

    @Test
    fun `Bot miss keeps the round open and the player takes it`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)
        every { context.getString(R.string.duel_bot_name_turtle) } returns "Черепаха"

        val viewModel = createViewModel(player2 = "", botDifficulty = DuelBot.EASY.difficultyValue)
        // Бот: задержка минимальная, ответ НЕверный (0.9 >= 0.45).
        stubRandom(viewModel, 0.0, 0.9)

        startMatch()

        // Бот «думает» и промахивается — раунд продолжается.
        testScheduler.advanceTimeBy(DuelBot.EASY.minDelayMillis)
        testScheduler.runCurrent()

        val afterMiss = viewModel.state.value as DuelState.Active
        assertTrue(afterMiss.player2AnsweredWrong)
        assertNull(afterMiss.roundResult)

        // Игрок отвечает верно и забирает розыгрыш.
        val question = afterMiss.question
        viewModel.onAnswer(0, correctAnswer(question))
        val resolved = viewModel.state.value as DuelState.Active
        assertEquals(RoundResult.PlayerPoint(0), resolved.roundResult)
        assertEquals(1, resolved.player1Score)

        viewModel.shutdown()
    }

    @Test
    fun `Bot mode ignores manual taps for player two`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)
        every { context.getString(R.string.duel_bot_name_turtle) } returns "Черепаха"

        val viewModel = createViewModel(player2 = "", botDifficulty = DuelBot.EASY.difficultyValue)
        stubRandom(viewModel, 0.99, 0.99) // максимальная задержка, промах

        startMatch()

        val active = viewModel.state.value as DuelState.Active

        // Тап «за бота» игнорируется: раунд не разыгран, счёт не меняется.
        viewModel.onAnswer(1, correctAnswer(active.question))
        val still = viewModel.state.value as DuelState.Active
        assertEquals(0, still.player2Score)
        assertNull(still.roundResult)

        // Бот позже промахивается — очка нет.
        testScheduler.advanceTimeBy(DuelBot.EASY.maxDelayMillis)
        testScheduler.runCurrent()
        val afterBot = viewModel.state.value as DuelState.Active
        assertTrue(afterBot.player2AnsweredWrong)
        assertEquals(0, afterBot.player2Score)

        viewModel.shutdown()
    }

    @Test
    fun `Player's correct answer cancels the pending bot turn`() = runTest(testDispatcher) {
        coEvery { questionRepository.getQuestions(30) } returns createQuestions(30)
        every { context.getString(R.string.duel_bot_name_turtle) } returns "Черепаха"

        val viewModel = createViewModel(player2 = "", botDifficulty = DuelBot.EASY.difficultyValue)
        // Бот: максимальная задержка (14 с), ответ был бы неверным.
        stubRandom(viewModel, 0.99, 0.99)

        startMatch()

        val q1 = (viewModel.state.value as DuelState.Active).question

        // Игрок отвечает первым — раунд разыгран, ход бота отменён.
        viewModel.onAnswer(0, correctAnswer(q1))
        val resolved = viewModel.state.value as DuelState.Active
        assertEquals(RoundResult.PlayerPoint(0), resolved.roundResult)
        assertEquals(1, resolved.player1Score)

        // Прокручиваем время за пределы отменённого хода бота (14 с) и паузы:
        // отменённая корутина не должна «выстрелить» и насчитать очко боту.
        // На новом вопросе бот планирует ход заново (броски исчерпаны —
        // повторяется последний) и промахивается, раунд продолжается.
        testScheduler.advanceTimeBy(900 + DuelBot.EASY.maxDelayMillis)
        testScheduler.runCurrent()

        val second = viewModel.state.value as DuelState.Active
        assertEquals(2, second.questionNumber)
        assertNull(second.roundResult)
        assertEquals(1, second.player1Score)
        assertEquals(0, second.player2Score)
        assertTrue(second.player2AnsweredWrong)

        viewModel.shutdown()
    }
}
