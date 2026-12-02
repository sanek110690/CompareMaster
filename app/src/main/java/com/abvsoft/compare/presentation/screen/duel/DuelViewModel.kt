package com.abvsoft.compare.presentation.screen.duel

import android.content.Context
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.R
import com.abvsoft.compare.core.ads.InterstitialManager
import com.abvsoft.compare.core.analytics.GameAnalytics
import com.abvsoft.compare.core.manager.VibrationManager
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import dagger.hilt.android.qualifiers.ApplicationContext
import jakarta.inject.Inject
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import kotlin.random.Random

/**
 * Движок «Дуэли»: два игрока отвечают на один и тот же вопрос — каждый на
 * своей половине экрана (или второй игрок — бот приложения). Первый верный
 * ответ приносит очко; промах выбивает игрока до конца раунда (соперник
 * может забрать розыгрыш); тайм-аут — очко никому. Матч до
 * [GameMode.DUEL_TARGET_SCORE] очков.
 *
 * Порядок тапов арбитрируется в ViewModel (Main dispatcher) — кто первым
 * вызвал [onAnswer] с верным вариантом, тот и забрал раунд. Против бота
 * «тап» бота — отложенная корутина: задержка «раздумий» и точность берутся
 * из профиля [DuelBot].
 *
 * Результаты матча НЕ пишутся в общую статистику и ранг (см. GameMode.Duel).
 * Виртуальное время подменяется в [currentTimeMillis] — в тестах движок
 * полностью детерминирован; броски бота — через [random01].
 */
@HiltViewModel
class DuelViewModel @Inject constructor(
    savedStateHandle: SavedStateHandle,
    private val questionRepository: QuestionRepository,
    private val settingsRepository: SettingsRepository,
    private val soundPlayer: SoundPlayer,
    private val vibrationManager: VibrationManager,
    private val gameAnalytics: GameAnalytics,
    private val interstitialManager: InterstitialManager,
    @param:ApplicationContext private val context: Context
) : ViewModel() {

    /** Соперник: null — дуэль вдвоём за одним экраном. */
    private val bot: DuelBot? = DuelBot.fromDifficultyValue(
        savedStateHandle.get<Int>("botDifficulty") ?: 0
    )

    private val player1Name: String =
        savedStateHandle.get<String>("player1")?.takeIf { it.isNotBlank() }
            ?: context.getString(R.string.duel_player_default_1)

    private val player2Name: String =
        bot?.let { context.getString(it.nameResId) }
            ?: savedStateHandle.get<String>("player2")?.takeIf { it.isNotBlank() }
                ?: context.getString(R.string.duel_player_default_2)

    /** Сложность вопросов: 1..4 или 0 (микс). Берётся из настроек приложения. */
    private var selectedDifficulty: Int = 0

    /** Виртуальное время: в тестах подменяется на управляемое. */
    internal var currentTimeMillis: () -> Long = System::currentTimeMillis

    /** Источник случайности для бота: 1-й бросок — задержка, 2-й — точность. */
    internal var random01: () -> Double = { Random.nextDouble() }

    private val _state = MutableStateFlow<DuelState>(DuelState.Loading)
    val state: StateFlow<DuelState> = _state.asStateFlow()

    private var questions: List<Question> = emptyList()
    private var currentIndex = 0
    private var isLoadingBatch = false

    private var score1 = 0
    private var score2 = 0

    private var questionTimerJob: Job? = null
    private var botTurnJob: Job? = null
    private var roundPauseJob: Job? = null

    init {
        loadQuestions()
    }

    /** Для UI: показывает interstitial на «Реванше»/«В меню»/выходе из партии. */
    fun getInterstitialManager(): InterstitialManager = interstitialManager

    /** Для UI: клик по кнопкам (звук). */
    fun playClickSound() {
        soundPlayer.playClick()
    }

    // ─────────────────────────────────────────────────────────────────────
    // Загрузка / перезапуск матча
    // ─────────────────────────────────────────────────────────────────────

    private fun loadQuestions() {
        questionTimerJob?.cancel()
        botTurnJob?.cancel()
        roundPauseJob?.cancel()

        score1 = 0
        score2 = 0
        currentIndex = 0
        isLoadingBatch = false
        questions = emptyList()

        // Аналитика: старт матча (реванш считается за новый матч).
        gameAnalytics.logModeStarted(GameMode.Duel.id)

        viewModelScope.launch {
            selectedDifficulty = settingsRepository.getSelectedDifficulty()
            questions = fetchBatch(BATCH_SIZE)
            startCountdown()
        }
    }

    /** «Реванш»: матч заново с нуля. */
    fun rematch() {
        if (_state.value is DuelState.Loading) return
        loadQuestions()
    }

    private suspend fun fetchBatch(count: Int): List<Question> {
        return if (selectedDifficulty in 1..4) {
            questionRepository.getQuestionsByDifficulty(selectedDifficulty, count)
        } else {
            questionRepository.getQuestions(count)
        }
    }

    /** Докидывает вопросы заранее, чтобы гонка не упёрлась в конец пачки. */
    private suspend fun ensureQuestionsAvailable() {
        if (currentIndex < questions.size - 2) return
        if (isLoadingBatch) return
        if (questions.isEmpty()) return

        isLoadingBatch = true
        val more = fetchBatch(BATCH_SIZE)
        questions = questions + more
        isLoadingBatch = false
    }

    // ─────────────────────────────────────────────────────────────────────
    // Ответы игроков
    // ─────────────────────────────────────────────────────────────────────

    /**
     * Тап игрока [playerIndex] (0 — player1, 1 — player2) по варианту
     * [optionIndex]. Первый верный тап завершает раунд; промах выбивает
     * игрока до конца раунда. Против бота тапы «за бота» не принимаются.
     */
    fun onAnswer(playerIndex: Int, optionIndex: Int) {
        val active = _state.value as? DuelState.Active ?: return
        if (active.roundResult != null) return
        if (active.hasAnsweredWrong(playerIndex)) return
        if (active.player2IsBot && playerIndex == 1) return

        if (optionIndex == active.question.correctIndex) {
            // Первый верный ответ завершает розыгрыш — раунд этому игроку.
            resolveRound(active, RoundResult.PlayerPoint(playerIndex))
        } else {
            soundPlayer.playWrong()
            vibrationManager.vibrateWrong()

            // Промах: игрок выбывает из текущего раунда, но раунд продолжается,
            // пока соперник не ответит верно или не истечёт таймер.
            val updated = active.copy(
                player1AnsweredWrong = if (playerIndex == 0) true else active.player1AnsweredWrong,
                player2AnsweredWrong = if (playerIndex == 1) true else active.player2AnsweredWrong
            )

            if (active.hasAnsweredWrong(playerIndex.other())) {
                // Промахнулись оба — раунд никому, следующий вопрос.
                resolveRound(updated, RoundResult.NoPoint)
            } else {
                _state.value = updated
            }
        }
    }

    private fun Int.other(): Int = if (this == 0) 1 else 0

    // ─────────────────────────────────────────────────────────────────────
    // Ход бота
    // ─────────────────────────────────────────────────────────────────────

    /**
     * Планирует ход бота на текущий вопрос: бросок на задержку «раздумий»
     * и бросок на точность. Верным ответом бот забирает раунд (если человек
     * не успел раньше); промах — бот выбывает, человек может ответить.
     */
    private fun startBotTurn() {
        val bot = bot ?: return
        botTurnJob?.cancel()

        val delayFraction = random01()
        val thinkMillis = bot.minDelayMillis +
            (delayFraction * (bot.maxDelayMillis - bot.minDelayMillis)).toLong()
        val answersCorrectly = random01() < bot.accuracy

        botTurnJob = viewModelScope.launch {
            delay(thinkMillis)
            val current = _state.value as? DuelState.Active ?: return@launch
            if (current.roundResult != null) return@launch

            if (answersCorrectly) {
                resolveRound(current, RoundResult.PlayerPoint(1))
            } else {
                val updated = current.copy(player2AnsweredWrong = true)
                if (current.player1AnsweredWrong) {
                    resolveRound(updated, RoundResult.NoPoint)
                } else {
                    _state.value = updated
                }
            }
        }
    }

    // ─────────────────────────────────────────────────────────────────────
    // Раунды и матч
    // ─────────────────────────────────────────────────────────────────────

    /**
     * Завершает раунд с исходом [result]: флеш результата, пауза —
     * следующий вопрос (или финал, если кто-то добрал до целевого счёта).
     */
    private fun resolveRound(active: DuelState.Active, result: RoundResult) {
        questionTimerJob?.cancel()
        botTurnJob?.cancel()
        roundPauseJob?.cancel()

        val newScore1 = active.player1Score +
            if (result is RoundResult.PlayerPoint && result.playerIndex == 0) 1 else 0
        val newScore2 = active.player2Score +
            if (result is RoundResult.PlayerPoint && result.playerIndex == 1) 1 else 0

        // Счёт между розыгрышами живёт в полях — Active пересоздаётся
        // на каждом вопросе (showCurrentQuestion).
        score1 = newScore1
        score2 = newScore2

        if (result is RoundResult.PlayerPoint) {
            soundPlayer.playCorrect()
            vibrationManager.vibrateCorrect()
        } else {
            soundPlayer.playWrong()
            vibrationManager.vibrateWrong()
        }

        // Матч: кто-то достиг целевого счёта — финал.
        if (newScore1 >= GameMode.DUEL_TARGET_SCORE || newScore2 >= GameMode.DUEL_TARGET_SCORE) {
            soundPlayer.playWin()
            _state.value = DuelState.Finished(
                player1Name = active.player1Name,
                player2Name = active.player2Name,
                player1Score = newScore1,
                player2Score = newScore2,
                winnerIndex = if (newScore1 > newScore2) 0 else 1
            )
            return
        }

        _state.value = active.copy(
            player1Score = newScore1,
            player2Score = newScore2,
            roundResult = result
        )

        // Пауза на чтение исхода — затем следующий вопрос.
        roundPauseJob = viewModelScope.launch {
            delay(ROUND_PAUSE_MILLIS)
            nextQuestion()
        }
    }

    /** Таймер вопроса: если никто не ответил за [QUESTION_TIMEOUT_MILLIS] — раунд никому. */
    private fun startQuestionTimer() {
        questionTimerJob?.cancel()
        questionTimerJob = viewModelScope.launch {
            delay(QUESTION_TIMEOUT_MILLIS)
            val active = _state.value as? DuelState.Active ?: return@launch
            if (active.roundResult != null) return@launch
            resolveRound(active, RoundResult.NoPoint)
        }
    }

    /** Отсчёт 3-2-1 перед первым вопросом (700 мс на цифру). */
    private suspend fun startCountdown() {
        for (i in 3 downTo 1) {
            _state.value = DuelState.Countdown(secondsRemaining = i)
            delay(COUNTDOWN_STEP_MILLIS)
        }
        showCurrentQuestion()
    }

    private suspend fun showCurrentQuestion() {
        val question = questions.getOrNull(currentIndex)
        if (question == null) {
            // Вопросы кончились (не должно случаться с докидыванием пачек) — финал по счёту.
            finishByQuestionsExhausted()
            return
        }

        _state.value = DuelState.Active(
            question = question,
            questionNumber = currentIndex + 1,
            player1Name = player1Name,
            player2Name = player2Name,
            player1Score = score1,
            player2Score = score2,
            player2IsBot = bot != null,
            questionStartMillis = currentTimeMillis()
        )
        startQuestionTimer()
        startBotTurn()
    }

    private suspend fun nextQuestion() {
        currentIndex++
        ensureQuestionsAvailable()
        showCurrentQuestion()
    }

    /** Финал «по остатку»: вопросы кончились — ничья в пользу первого игрока. */
    private fun finishByQuestionsExhausted() {
        questionTimerJob?.cancel()
        botTurnJob?.cancel()
        roundPauseJob?.cancel()
        soundPlayer.playWin()
        _state.value = DuelState.Finished(
            player1Name = player1Name,
            player2Name = player2Name,
            player1Score = score1,
            player2Score = score2,
            winnerIndex = if (score1 >= score2) 0 else 1
        )
    }

    companion object {
        /** Пачка вопросов: докидывается заранее, матч по сути бесконечен. */
        private const val BATCH_SIZE = 30

        /** Тайм-аут вопроса: 20 секунд — четыре варианта читать дольше, чем «правда/ложь». */
        internal const val QUESTION_TIMEOUT_MILLIS = 20_000L

        /** Шаг отсчёта перед матчем: 3-2-1 по 700 мс. */
        internal const val COUNTDOWN_STEP_MILLIS = 700L

        /** Пауза на флеш исхода раунда перед следующим вопросом. */
        private const val ROUND_PAUSE_MILLIS = 900L
    }
}
