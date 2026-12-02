package com.abvsoft.compare.presentation.screen.game

import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.core.ads.AdManager
import com.abvsoft.compare.core.ads.InterstitialManager
import com.abvsoft.compare.core.analytics.GameAnalytics
import com.abvsoft.compare.core.manager.RatingManager
import com.abvsoft.compare.core.manager.VibrationManager
import com.abvsoft.compare.core.notifications.NotificationScheduler
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.core.util.localEpochDay
import com.abvsoft.compare.data.local.database.dao.AnswerHistoryDao
import com.abvsoft.compare.data.local.database.entity.AnswerHistoryEntity
import com.abvsoft.compare.data.local.datastore.SettingsDataStore
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.domain.model.GameResult
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.domain.model.Rank
import com.abvsoft.compare.domain.model.WheelReward
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import com.abvsoft.compare.domain.score.ScoreCalculator
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class GameViewModel @Inject constructor(
    private val questionRepository: QuestionRepository,
    private val gameStatsRepository: GameStatsRepository,
    private val settingsRepository: SettingsRepository,
    private val achievementManager: AchievementManager,
    private val soundPlayer: SoundPlayer,
    private val vibrationManager: VibrationManager,
    private val ratingManager: RatingManager,
    private val adManager: AdManager,
    private val interstitialManager: InterstitialManager,
    private val gameAnalytics: GameAnalytics,
    private val notificationScheduler: NotificationScheduler,
    private val answerHistoryDao: AnswerHistoryDao,
    savedStateHandle: SavedStateHandle
) : ViewModel() {

    private val modeId =
        savedStateHandle.get<String>("modeId") ?: GameMode.Classic.id

    /** Открыта ли бонусная попытка дня/ивента (за рекламу). */
    private var isBonusAttempt =
        savedStateHandle.get<Boolean>("secondAttempt") ?: false

    private val gameMode =
        GameMode.fromId(modeId)

    private val _state =
        MutableStateFlow<GameState>(GameState.Loading)

    val state: StateFlow<GameState> =
        _state.asStateFlow()

    private var questions: List<Question> = emptyList()
    private var currentIndex = 0

    private var score = 0
    private var correctCount = 0
    private var answeredCount = 0

    private var lives = gameMode.lives ?: 0
    private var questionStartTime = 0L

    private var consecutiveCorrect = 0
    private var maxStreak = 0

    private var skipsUsed = 0
    private var startTime = 0L
    private var isCompleteHandled = false

    private var rewardedUsedThisGame = false
    private var rewardedUsedForSkip = false

    /** Подсказка 50/50: одна на партию. */
    private var hintUsed = false

    /**
     * Заморозка времени.
     * [freezeTimePending] — таймер приостановлен в ожидании исхода рекламы.
     * [freezeTimeConfirmed] — реклама досмотрена, заморозка на текущий вопрос.
     */
    private var freezeTimePending = false
    private var freezeTimeConfirmed = false

    private var answeredIndex = -1
    private var isLoadingNextBatch = false

    /**
     * «Ва-банк»: после неверного ответа банк сгорел, но партия заканчивается
     * не сразу — игроку показывается шторка с объяснением, и только после
     * «Продолжить» наступает GameOver.
     */
    private var pendingAllInGameOver = false
    private var pendingPerfectGameOver = false

    /**
     * «Ва-банк»: сколько банк готов вернуть за «Второй шанс» (половина
     * сгоревшего). 0 — оффера нет. [secondChanceUsed] — шанс даётся раз в партию.
     */
    private var secondChanceBank = 0
    private var secondChanceUsed = false

    /** Звонок другу: один на партию. */
    private var phoneFriendUsed = false

    /** Явно выбранная сложность (0 = Микс); читается один раз при старте партии. */
    private var selectedDifficulty = SettingsDataStore.DIFFICULTY_MIX

    /** Выбранные жанры (только music): пустой список = все. */
    private var selectedGenres: List<String> = emptyList()

    /**
     * Колесо фортуны: до какого времени действует приз «×2 очки» (epoch ms;
     * 0 — не активен) и сколько бонусных пропусков хода выдано в «Ва-банк».
     * ×2 не касается «Ва-банка» (у него свой удваивающийся банк) и дуэли
     * (у неё свой ViewModel с подсчётом очков).
     */
    private var wheelDoubleScoreUntil = 0L

    // Заряды бесплатных подсказок (призы колеса): читаются на старте партии,
    // при активации списываются в хранилище вместо rewarded-рекламы.
    private var freeFifty = 0
    private var freeFreeze = 0
    private var freeFriend = 0
    private var freeSkip = 0

    private var lastResultId: Long = 0L
    private val answerHistory = mutableListOf<AnswerHistoryEntity>()
    /** Ошибки последней партии для экрана «Работа над ошибками». */
    val mistakesForReview: List<AnswerHistoryEntity>
        get() = answerHistory.filter { !it.isCorrect }
    private var previousTotalScoreBeforeGame: Int = 0
    private var previousRankBeforeGame: Rank? = null
    private var scoreDoubled = false

    init {
        loadQuestions()
    }

    // ─────────────────────────────────────────────────────
    // Public API для UI (Ads)
    // ─────────────────────────────────────────────────────

    fun isRewardedAvailable(): Boolean {
        return gameMode is GameMode.Survival &&
                !rewardedUsedThisGame &&
                adManager.isRewardedLoaded()
    }

    fun canSkipWithAd(): Boolean {
        return gameMode is GameMode.Perfect &&
                !rewardedUsedForSkip &&
                (adManager.isRewardedLoaded() || freeSkip > 0)
    }

    /** Подсказка 50/50 теперь за rewarded: чип активен, только если реклама загружена
     *  или есть выигранный на колесе бесплатный заряд. */
    fun canUseHintWithAd(): Boolean =
        adManager.isRewardedLoaded() || freeFifty > 0

    /** Звонок другу доступен: в Classic/AllIn, не использован, есть реклама или заряд. */
    fun canUsePhoneFriend(): Boolean {
        return isPhoneFriendVisible() &&
                (adManager.isRewardedLoaded() || freeFriend > 0)
    }

    /** Звонок другу виден: Classic, AllIn или сезонный ивент, и ещё не использован. */
    fun isPhoneFriendVisible(): Boolean {
        return (gameMode is GameMode.Classic || gameMode is GameMode.AllIn ||
                gameMode.eventId != null) && !phoneFriendUsed
    }

    // ── Заряды колеса: списываются вместо рекламы ──

    /** Есть ли выигранный на колесе заряд подсказки (кэш на старте партии). */
    fun hasFreeHint(reward: WheelReward): Boolean = when (reward) {
        WheelReward.FreeFifty -> freeFifty > 0
        WheelReward.FreeFreeze -> freeFreeze > 0
        WheelReward.FreeFriend -> freeFriend > 0
        WheelReward.FreeSkip -> freeSkip > 0
        else -> false
    }

    /**
     * Бесплатная подсказка 50/50 за заряд колеса. Заряд списывается из
     * хранилища; если его не оказалось (рассинхрон кэша) — ничего не делаем.
     */
    fun useFreeFiftyFifty() {
        if (_state.value !is GameState.Active) return
        viewModelScope.launch {
            if (!settingsRepository.consumeFreeHint(WheelReward.FreeFifty)) {
                return@launch
            }
            freeFifty--
            useHint()
        }
    }

    /** Бесплатная заморозка за заряд колеса: таймер встаёт на паузу до конца вопроса. */
    fun useFreeFreezeTime() {
        if (_state.value !is GameState.Active) return
        if (freezeTimeConfirmed) return
        viewModelScope.launch {
            if (!settingsRepository.consumeFreeHint(WheelReward.FreeFreeze)) {
                return@launch
            }
            freeFreeze--
            freezeTimeConfirmed = true
            pauseTimer()
        }
    }

    /** Бесплатный скип («Без ошибок») за заряд колеса. */
    fun useFreeSkip() {
        if (_state.value !is GameState.Active) return
        if (isCompleteHandled) return
        viewModelScope.launch {
            if (!settingsRepository.consumeFreeHint(WheelReward.FreeSkip)) {
                return@launch
            }
            freeSkip--
            skipQuestionInternal()
        }
    }

    /** Закрыть совет друга и вернуться к вопросу. */
    fun dismissPhoneFriend() {
        if (_state.value is GameState.Active) {
            _state.value = (_state.value as GameState.Active).copy(phoneFriendAdvice = null)
        }
    }

    /** Позвонить другу (после досмотренной рекламы): отметить показ, дать совет. */
    fun usePhoneFriend() {
        viewModelScope.launch {
            interstitialManager.markRewardedShown()
        }
        applyPhoneFriend()
    }

    /** Позвонить другу за заряд колеса — без отметки рекламных частот. */
    fun useFreePhoneFriend() {
        viewModelScope.launch {
            if (!settingsRepository.consumeFreeHint(WheelReward.FreeFriend)) {
                return@launch
            }
            freeFriend--
            applyPhoneFriend()
        }
    }

    /** Сгенерировать совет и обновить состояние. */
    private fun applyPhoneFriend() {
        if (_state.value !is GameState.Active) return
        if (phoneFriendUsed) return

        phoneFriendUsed = true

        val currentState = _state.value as GameState.Active
        val question = currentState.currentQuestion
        val correctIndex = question.correctIndex

        // Вероятность правильного совета по сложности
        val correctChance = when (question.difficulty.value) {
            1 -> 0.90f
            2 -> 0.80f
            3 -> 0.65f
            4 -> 0.50f
            else -> 0.70f
        }

        val isCorrect = kotlin.random.Random.nextFloat() < correctChance
        val suggestedIndex = if (isCorrect) {
            correctIndex
        } else {
            // Выбрать случайный неверный вариант
            val wrongIndices = (0..3).filter { it != correctIndex }
            wrongIndices.random()
        }

        // Имя друга не задаётся здесь: VM без контекста, имена лежат в
        // string-array friend_names и выбираются в PhoneFriendResultSheet.
        val suggestedLetter = ('A' + suggestedIndex).toString()

        val advice = PhoneFriendAdvice(
            suggestedOptionIndex = suggestedIndex,
            suggestedLetter = suggestedLetter,
            confidence = correctChance
        )

        _state.value = currentState.copy(
            phoneFriendAdvice = advice,
            phoneFriendAvailable = false
        )
    }

    /** Заморозка времени доступна (кнопка активна): реклама загружена и не использована. */
    fun canFreezeTime(): Boolean {
        return isFreezeTimeVisible() && adManager.isRewardedLoaded()
    }

    /** Заморозка времени видна (реклама необязательна): режим с таймером и ещё не использована. */
    fun isFreezeTimeVisible(): Boolean {
        return gameMode.timePerQuestion != null && !freezeTimeConfirmed
    }

    /** Приостановить таймер ответа (для рекламы и т.п.). */
    fun pauseTimer() {
        if (_state.value is GameState.Active) {
            _state.value = (_state.value as GameState.Active).copy(isTimeFrozen = true)
        }
    }

    /** Возобновить таймер ответа. */
    fun resumeTimer() {
        if (_state.value is GameState.Active) {
            _state.value = (_state.value as GameState.Active).copy(isTimeFrozen = false)
        }
    }

    /**
     * Немедленно приостановить таймер перед показом рекламы заморозки.
     * Вызывается из UI до showRewarded.
     */
    fun prepareFreezeTime() {
        if (_state.value !is GameState.Active) return
        if (freezeTimeConfirmed) return
        freezeTimePending = true
        pauseTimer()
    }

    /** Реклама досмотрена — заморозка подтверждена на текущий вопрос. */
    fun confirmFreezeTime() {
        freezeTimePending = false
        freezeTimeConfirmed = true
        viewModelScope.launch {
            interstitialManager.markRewardedShown()
        }
    }

    /** Реклама не досмотрена — таймер возвращается. */
    fun cancelFreezeTime() {
        if (!freezeTimePending) return
        freezeTimePending = false
        resumeTimer()
    }

    fun getAdManager(): AdManager = adManager

    fun getInterstitialManager(): InterstitialManager = interstitialManager

    fun playClickSound() {
        soundPlayer.playClick()
    }

    // ─────────────────────────────────────────────────────
    // Загрузка вопросов / countdown / batch
    // ─────────────────────────────────────────────────────

    private fun loadQuestions() {
        viewModelScope.launch {
            _state.value = GameState.Loading

            // Рестарт — тоже новая партия: каждый старт партии считается.
            gameAnalytics.logModeStarted(gameMode.id)

            delay(300)

            startTime = System.currentTimeMillis()
            isCompleteHandled = false
            answeredIndex = -1
            pendingAllInGameOver = false
            pendingPerfectGameOver = false
            secondChanceBank = 0
            secondChanceUsed = false

            // Сброс заморозки времени
            freezeTimePending = false
            freezeTimeConfirmed = false
            // Сброс звонка другу
            phoneFriendUsed = false

            val count =
                if (gameMode.defaultQuestions == Int.MAX_VALUE) {
                    BATCH_SIZE
                } else {
                    gameMode.defaultQuestions
                }

            selectedDifficulty = settingsRepository.getSelectedDifficulty()
            val genresStr = settingsRepository.observeSelectedGenres().first()
            selectedGenres = if (genresStr.isBlank()) emptyList() else genresStr.split("|")

            // Колесо фортуны: дедлайн ×2 и заряды бесплатных подсказок.
            wheelDoubleScoreUntil = settingsRepository.getWheelDoubleScoreUntil()
            freeFifty = settingsRepository.getFreeHintCount(WheelReward.FreeFifty)
            freeFreeze = settingsRepository.getFreeHintCount(WheelReward.FreeFreeze)
            freeFriend = settingsRepository.getFreeHintCount(WheelReward.FreeFriend)
            freeSkip = settingsRepository.getFreeHintCount(WheelReward.FreeSkip)

            questions = when {
                // Испытание дня: сид от даты, одинаковые у всех — селектор сложности не влияет.
                gameMode is GameMode.Daily ->
                    questionRepository.getDailyChallengeQuestions(
                        dayNumber = localEpochDay(),
                        count = count
                    )

                // Сезонные ивенты: сид от дня сезона, пул eventId.
                gameMode.eventId != null ->
                    SeasonalEvent.fromId(gameMode.eventId)?.let { event ->
                        questionRepository.getEventChallengeQuestions(
                            eventId = event.id,
                            seasonDay = event.seasonDay(),
                            count = count
                        )
                    } ?: emptyList()

                selectedGenres.isNotEmpty() && selectedDifficulty in 1..4 ->
                    questionRepository.getQuestionsByGenresAndDifficulty(
                        selectedGenres, selectedDifficulty, count
                    )

                selectedGenres.isNotEmpty() ->
                    questionRepository.getQuestionsByGenres(selectedGenres, count)

                selectedDifficulty in 1..4 ->
                    questionRepository.getQuestionsByDifficulty(selectedDifficulty, count)

                else ->
                    questionRepository.getQuestions(count)
            }

            // Перемешиваем варианты в каждом вопросе — чтобы учить ответ, а не позицию.
            questions = questions.map { it.shuffledOptions() }

            // Предзагрузка рекламы для всех режимов, кроме Journey
            if (gameMode !is GameMode.Journey) {
                adManager.loadRewarded()
                adManager.loadInterstitial()
            }

            if (questions.isNotEmpty()) {
                showCountdown()
            } else {
                _state.value = GameState.GameOver(
                    finalScore = 0,
                    correctAnswers = 0,
                    totalQuestions = 0
                )
            }
        }
    }

    private fun showCountdown() {
        viewModelScope.launch {
            for (i in 3 downTo 1) {
                _state.value = GameState.Countdown(
                    secondsRemaining = i,
                    mode = gameMode
                )
                delay(700)
            }
            showCurrentQuestion()
        }
    }

    private suspend fun loadNextBatch() {
        if (isLoadingNextBatch) return
        isLoadingNextBatch = true
        try {
            // Явный выбор игрока отключает адаптив; «Микс» — адаптив как раньше.
            val difficulty =
                if (selectedDifficulty in 1..4) {
                    selectedDifficulty
                } else {
                    getCurrentDifficulty()
                }
            val newQuestions =
                if (selectedGenres.isNotEmpty()) {
                    questionRepository.getQuestionsByGenresAndDifficulty(
                        selectedGenres, difficulty, BATCH_SIZE
                    )
                } else {
                    questionRepository.getQuestionsByDifficulty(difficulty, BATCH_SIZE)
                }
            if (newQuestions.isNotEmpty()) {
                questions = questions + newQuestions.map { it.shuffledOptions() }
            }
        } finally {
            isLoadingNextBatch = false
        }
    }

    private fun getCurrentDifficulty(): Int {
        return when {
            correctCount < 10 -> 1
            correctCount < 25 -> 2
            correctCount < 45 -> 3
            else -> 4
        }
    }

    private suspend fun showCurrentQuestion() {
        if (gameMode.defaultQuestions == Int.MAX_VALUE) {
            if (currentIndex >= questions.size - 5 && !isLoadingNextBatch) {
                loadNextBatch()
            }
            val currentQuestion = questions.getOrNull(currentIndex)
            if (currentQuestion == null) {
                _state.value = GameState.GameOver(
                    finalScore = score,
                    correctAnswers = correctCount,
                    totalQuestions = answeredCount
                )
                return
            }
            showActiveQuestion(currentQuestion)
            return
        }

        val currentQuestion = questions.getOrNull(currentIndex)
        if (currentQuestion == null) {
            endGame()
            return
        }
        showActiveQuestion(currentQuestion)
    }

    private fun showActiveQuestion(currentQuestion: Question) {
        // Сброс ожидания заморозки (pending): на новом вопросе не ждём рекламу.
        // freezeTimeConfirmed не сбрасывается — заморозка один раз за игру.
        freezeTimePending = false

        viewModelScope.launch {
            delay(500)
            questionStartTime = System.currentTimeMillis()
        }

        _state.value = GameState.Active(
            currentQuestion = currentQuestion,
            questionNumber = currentIndex + 1,
            totalQuestions =
                if (gameMode.defaultQuestions == Int.MAX_VALUE) {
                    currentIndex + 1
                } else {
                    questions.size
                },
            score = score,
            correctAnswers = correctCount,
            // «Ва-банк»: combo-метр не показываем — множитель серии заменяет
            // удвоение банка, и вторая шкала сбивала бы с толку.
            streak = if (gameMode is GameMode.AllIn) 0 else consecutiveCorrect,
            livesRemaining =
                if (gameMode.lives != null) lives else null,
            timeRemaining =
                gameMode.timePerQuestion?.times(1000),
            skipsRemaining =
                if (gameMode.canSkip) gameMode.maxSkips - skipsUsed else null,
            hintAvailable = !hintUsed,
            phoneFriendAvailable = !phoneFriendUsed
        )
    }

    // ─────────────────────────────────────────────────────
    // Events
    // ─────────────────────────────────────────────────────

    fun onEvent(event: GameEvent) {
        when (event) {
            is GameEvent.Answer -> {
                viewModelScope.launch { handleAnswer(event.optionIndex) }
            }

            GameEvent.NextQuestion -> nextQuestion()
            GameEvent.Restart -> restartGame()
            GameEvent.ExitToMenu -> Unit
            GameEvent.DismissFeedback -> nextQuestion()
            GameEvent.Skip -> skipQuestion()
            GameEvent.UseHint -> useHint()
            GameEvent.CashOut -> cashOut()
            GameEvent.SecondChanceWithAd -> secondChanceWithAd()

            GameEvent.Timeout -> {
                viewModelScope.launch { handleTimeout() }
            }

            GameEvent.AcceptLifeLost -> acceptLifeLost()
            GameEvent.SaveLifeWithAd -> saveLifeWithAd()
            GameEvent.SkipWithAd -> skipWithAd()
        }
    }

    private suspend fun handleTimeout() {
        if (_state.value !is GameState.Active) return
        if (isCompleteHandled) return
        if (answeredIndex == currentIndex) return
        answeredIndex = currentIndex

        val currentState = _state.value as GameState.Active
        val currentQuestion = currentState.currentQuestion
        recordAnswer(currentQuestion, -1, false)

        soundPlayer.playWrong()
        vibrationManager.vibrateWrong()

        answeredCount++
        consecutiveCorrect = 0
        gameStatsRepository.resetGlobalStreak()
        handleIncorrectAnswer()
    }

    private suspend fun handleAnswer(optionIndex: Int) {
        val currentState = _state.value as? GameState.Active ?: return
        if (isCompleteHandled) return
        if (answeredIndex == currentIndex) return
        answeredIndex = currentIndex

        val currentQuestion = currentState.currentQuestion
        val isCorrect = optionIndex == currentQuestion.correctIndex

        recordAnswer(currentQuestion, optionIndex, isCorrect)

        answeredCount++

        if (isCorrect) {
            soundPlayer.playCorrect()
            vibrationManager.vibrateCorrect()

            consecutiveCorrect++
            maxStreak = maxOf(maxStreak, consecutiveCorrect)

            gameStatsRepository.incrementGlobalStreak()

            if (gameMode is GameMode.AllIn) {
                // «Ва-банк»: первый верный ответ даёт 25, дальше банк удваивается.
                score = if (score == 0) {
                    GameMode.ALL_IN_FIRST_CORRECT
                } else {
                    score * 2
                }
            } else {
                val points = ScoreCalculator.calculate(
                    mode = gameMode,
                    difficulty = currentQuestion.difficulty,
                    streak = consecutiveCorrect
                )

                // Приз колеса «×2 очки»: 30 минут во всех режимах, кроме
                // «Ва-банка» (его ветка выше) и дуэли (свой ViewModel).
                val multiplier =
                    if (wheelDoubleScoreUntil > System.currentTimeMillis()) 2 else 1

                score += points * multiplier
            }
            correctCount++
        } else {
            soundPlayer.playWrong()
            vibrationManager.vibrateWrong()

            consecutiveCorrect = 0
            gameStatsRepository.resetGlobalStreak()
            handleIncorrectAnswer()
        }
    }

    private fun handleIncorrectAnswer() {
        when (gameMode) {
            is GameMode.Perfect -> {
                // Партия закончится при закрытии шторки фидбека (DismissFeedback
                // → nextQuestion) — игрок должен увидеть объяснение факта.
                pendingPerfectGameOver = true
                return
            }
            is GameMode.AllIn -> {
                // Банк сгорел. Партия закончится после закрытия шторки
                // фидбека — игрок должен увидеть объяснение факта.
                // Одновременно готовим «Второй шанс»: половина сгоревшего
                // банка за Rewarded, один раз за партию (если было что терять).
                secondChanceBank = score / 2
                score = 0
                pendingAllInGameOver = true
                // Оффер в аналитику — только когда кнопка реально покажется.
                if (secondChanceBank > 0 && !secondChanceUsed) {
                    gameAnalytics.logSecondChanceShown()
                }
                // Переиздаём Active: шапка за шторкой показывает «Банк: 0»,
                // шторка — кнопку «Второй шанс».
                (_state.value as? GameState.Active)?.let { current ->
                    _state.value = current.copy(
                        score = 0,
                        secondChanceBank = secondChanceBank.takeIf { it > 0 }
                    )
                }
                return
            }
            is GameMode.Survival -> {
                _state.value = GameState.LifeLost(livesRemaining = lives - 1)
                return
            }
            else -> Unit
        }
    }

    /** «Ва-банк»: забрать банк и закончить партию. */
    private fun cashOut() {
        if (gameMode !is GameMode.AllIn) return
        if (_state.value !is GameState.Active) return
        if (isCompleteHandled) return
        if (pendingAllInGameOver) return

        gameAnalytics.logCashOut(score)
        endGame()
    }

    /**
     * «Ва-банк»: доступен ли «Второй шанс» — Rewarded-кнопка в шторке после
     * сгоревшего банка. Виден, пока шторка открыта, шанс не потрачен,
     * есть что возвращать и реклама загружена.
     */
    fun canUseSecondChance(): Boolean {
        return gameMode is GameMode.AllIn &&
                pendingAllInGameOver &&
                !secondChanceUsed &&
                secondChanceBank > 0 &&
                adManager.isRewardedLoaded()
    }

    /** «Ва-банк»: Rewarded просмотрен — вернуть половину банка и продолжить. */
    private fun secondChanceWithAd() {
        if (gameMode !is GameMode.AllIn) return
        if (!pendingAllInGameOver) return
        if (secondChanceUsed) return
        if (secondChanceBank <= 0) return

        secondChanceUsed = true

        viewModelScope.launch {
            interstitialManager.markRewardedShown()
        }

        val restored = secondChanceBank
        gameAnalytics.logSecondChanceUsed(restored)

        score = secondChanceBank
        secondChanceBank = 0
        pendingAllInGameOver = false

        // Переиздаём Active: шапка показывает восстановленный банк,
        // шторка убирает кнопку «Второй шанс» — «Продолжить» ведёт к новому вопросу.
        (_state.value as? GameState.Active)?.let { current ->
            _state.value = current.copy(score = score, secondChanceBank = null)
        }
    }

    private fun acceptLifeLost() {
        if (gameMode !is GameMode.Survival) return
        if (isCompleteHandled) return

        lives--

        if (lives <= 0) {
            lives = 0
            endGame()
            return
        }
        nextQuestion()
    }

    private fun saveLifeWithAd() {
        if (gameMode !is GameMode.Survival) return
        if (isCompleteHandled) return

        rewardedUsedThisGame = true

        viewModelScope.launch {
            interstitialManager.markRewardedShown()
        }

        nextQuestion()
    }

    private fun skipWithAd() {
        if (_state.value !is GameState.Active) return
        if (isCompleteHandled) return
        if (rewardedUsedForSkip) return

        rewardedUsedForSkip = true

        viewModelScope.launch {
            interstitialManager.markRewardedShown()
        }

        skipQuestionInternal()
    }

    /** Записывает ответ в историю для экрана «Работа над ошибками». */
    private fun recordAnswer(question: Question, selectedIndex: Int, isCorrect: Boolean) {
        answerHistory.add(
            AnswerHistoryEntity(
                gameResultId = 0, // будет проставлено при сохранении
                questionId = question.id,
                questionText = question.text,
                selectedOptionIndex = selectedIndex,
                correctOptionIndex = question.correctIndex,
                optionsJson = question.options.joinToString("||"),
                isCorrect = isCorrect,
                modeId = gameMode.id,
                timestamp = System.currentTimeMillis()
            )
        )
    }

    /** Заморозить таймер на 10 секунд за просмотр рекламы. */
    private fun nextQuestion() {
        if (isCompleteHandled) return

        // «Ва-банк»: шторка после неверного ответа закрыта — время итога.
        if (pendingAllInGameOver) {
            endGame()
            return
        }

        // «Без ошибок»: шторка после неверного ответа закрыта — конец игры.
        if (pendingPerfectGameOver) {
            endGame()
            return
        }

        viewModelScope.launch {
            currentIndex++

            if (
                currentIndex >= questions.size &&
                gameMode.defaultQuestions == Int.MAX_VALUE
            ) {
                loadNextBatch()
            }

            if (
                currentIndex >= questions.size &&
                gameMode.defaultQuestions != Int.MAX_VALUE
            ) {
                endGame()
                return@launch
            }

            showCurrentQuestion()
        }
    }

    private fun endGame() {
        if (isCompleteHandled) return
        isCompleteHandled = true

        val isPerfectGame = answeredCount > 0 && correctCount == answeredCount
        if (isPerfectGame && gameMode !is GameMode.AllIn) {
            // «Ва-банк»: бонус не нужен — банк и так растёт экспоненциально.
            score += ScoreCalculator.perfectGameBonus()
        }

        viewModelScope.launch {
            // Испытание дня и ивенты: одна бесплатная попытка + одна за рекламу.
            // Бесплатная пишется в общую статистику как раньше; бонусная —
            // только обновляет лучший результат карточки дня/ивента и не
            // качает очки/ачивки. Защита от повторов помимо этого остаётся.
            val dailyData = if (gameMode is GameMode.Daily) {
                settingsRepository.observeDailyChallenge().first()
            } else null
            val event = gameMode.eventId?.let { SeasonalEvent.fromId(it) }
            val eventData = event?.let {
                settingsRepository.observeEventData(it.id).first()
            }

            val dailyAlreadyPlayed =
                dailyData != null && dailyData.lastDay == localEpochDay()
            val dailySecondUsed =
                dailyData != null && dailyData.secondAttemptDay == localEpochDay()
            val eventAlreadyPlayed = event != null && eventData != null &&
                    eventData.lastDay == event.seasonDay()
            val eventSecondUsed = event != null && eventData != null &&
                    eventData.secondAttemptDay == event.seasonDay()

            // Бонусная попытка разрешена, только если она открыта за рекламу
            // и сегодняшняя бесплатная уже сыграна.
            val bonusDaily = isBonusAttempt && dailyAlreadyPlayed && !dailySecondUsed
            val bonusEvent = isBonusAttempt && eventAlreadyPlayed && !eventSecondUsed

            val shouldAsk = !settingsRepository.hasAskedForNotifications()
            if (shouldAsk) settingsRepository.setAskedForNotifications(true)

            if ((dailyAlreadyPlayed || eventAlreadyPlayed) &&
                !bonusDaily && !bonusEvent
            ) {
                soundPlayer.playGameOver()
                vibrationManager.vibrateLong()
                _state.value = GameState.GameOver(
                    finalScore = score,
                    correctAnswers = correctCount,
                    totalQuestions = answeredCount,
                    newAchievements = emptyList(),
                    newRank = null,
                    scoreDoubled = false,
                    canDoubleScore = false,
                    canSecondAttempt = ((dailyAlreadyPlayed && !dailySecondUsed) ||
                            (eventAlreadyPlayed && !eventSecondUsed)) && correctCount < answeredCount,
                    shouldRequestNotificationPermission = shouldAsk
                )
                return@launch
            }

            if (bonusDaily || bonusEvent) {
                // Вторая попытка: результат дня/ивента — лучший из двух,
                // общая статистика и достижения не трогаются.
                if (bonusDaily) {
                    settingsRepository.completeDailyChallenge(
                        dayNumber = localEpochDay(),
                        score = score,
                        correct = correctCount,
                        total = answeredCount,
                        secondAttempt = true
                    )
                }
                if (bonusEvent) {
                    settingsRepository.completeEventChallenge(
                        eventId = event.id,
                        seasonDay = event.seasonDay(),
                        score = score,
                        correct = correctCount,
                        total = answeredCount,
                        secondAttempt = true
                    )
                }
                soundPlayer.playGameOver()
                vibrationManager.vibrateLong()
                _state.value = GameState.GameOver(
                    finalScore = score,
                    correctAnswers = correctCount,
                    totalQuestions = answeredCount,
                    newAchievements = emptyList(),
                    newRank = null,
                    scoreDoubled = false,
                    canDoubleScore = false,
                    canSecondAttempt = false,
                    shouldRequestNotificationPermission = shouldAsk
                )
                return@launch
            }

            val previousTotalScore =
                gameStatsRepository.getTotalStats()?.totalScore ?: 0
            val previousRank = Rank.fromScore(previousTotalScore)

            ratingManager.incrementGamesPlayed()

            val result = GameResult(
                modeId = gameMode.id,
                score = score,
                correctAnswers = correctCount,
                totalQuestions = answeredCount,
                timeSpent = System.currentTimeMillis() - startTime,
                date = System.currentTimeMillis()
            )

            previousTotalScoreBeforeGame = previousTotalScore
            previousRankBeforeGame = previousRank
            lastResultId = gameStatsRepository.saveResult(result)

            // Работа над ошибками: сохраняем историю ответов этой партии.
            if (answerHistory.isNotEmpty()) {
                val items = answerHistory.map { it.copy(gameResultId = lastResultId) }
                answerHistoryDao.insertAll(items)
            }

            // Ежедневный квест: учитываем завершённую партию (награда — доп. вращение).
            settingsRepository.recordGamePlayedForQuest(localEpochDay())

            // Испытание дня: партия дошла до конца — фиксируем день, серию и результат.
            if (gameMode is GameMode.Daily) {
                settingsRepository.completeDailyChallenge(
                    dayNumber = localEpochDay(),
                    score = score,
                    correct = correctCount,
                    total = answeredCount
                )
            }

            // Сезонные ивенты: фиксируем день сезона, серию и результат.
            if (gameMode.eventId != null) {
                val event = SeasonalEvent.fromId(gameMode.eventId)
                if (event != null) {
                    settingsRepository.completeEventChallenge(
                        eventId = event.id,
                        seasonDay = event.seasonDay(),
                        score = score,
                        correct = correctCount,
                        total = answeredCount
                    )
                }
            }

            val newTotalScore = previousTotalScore + score
            val newRank = Rank.fromScore(newTotalScore)
            val rankUp = newRank.takeIf { it.ordinal > previousRank.ordinal }

            val totalGames = gameStatsRepository.getTotalStats()?.gamesPlayed ?: 0
            val modeGamesCount = getModeGamesCount()
            val overall = gameStatsRepository.getOverallStatistics()
            val totalCorrectAnswers = overall?.totalCorrectAnswers ?: 0
            val totalScore = overall?.totalScore ?: 0
            val perfectGamesCount = gameStatsRepository.getPerfectGamesCount()
            val globalStreak = gameStatsRepository.getGlobalStreakValue()

            val newAchievements = achievementManager.checkAchievements(
                gameResult = result,
                totalGamesCount = totalGames,
                modeGamesCount = modeGamesCount,
                totalCorrectAnswers = totalCorrectAnswers,
                streak = globalStreak,
                perfectGamesCount = perfectGamesCount,
                totalScore = totalScore,
                eventDaysCompleted = loadEventDaysCompleted()
            )

            if (newAchievements.isNotEmpty()) {
                soundPlayer.playAchievement()
                vibrationManager.vibrateShort()
            } else {
                soundPlayer.playGameOver()
                vibrationManager.vibrateLong()
            }

            _state.value = GameState.GameOver(
                finalScore = score,
                correctAnswers = correctCount,
                totalQuestions = answeredCount,
                newAchievements = newAchievements,
                newRank = rankUp,
                scoreDoubled = false,
                // «Ва-банк»: удвоение за рекламу отключено — забранный банк
                // может быть огромным, ×2 сломало бы экономику рангов.
                // «Испытание дня»: ×2 удваивает очки в общей статистике,
                // но не в «Итоге дня» — расходится, тоже отключено.
                canDoubleScore = gameMode !is GameMode.Journey &&
                        gameMode !is GameMode.AllIn &&
                        gameMode !is GameMode.Daily &&
                        gameMode.eventId == null,
                // Бесплатная попытка дня/ивента только что сыграна —
                // доступна одна бонусная за рекламу (кроме идеальной игры).
                canSecondAttempt = (gameMode is GameMode.Daily || gameMode.eventId != null) &&
                        correctCount < answeredCount,
                shouldRequestNotificationPermission = shouldAsk
            )
        }
    }

    /**
     * Разрешение на уведомления выдано после игры — включаем напоминания
     * и планируем работу (иначе DataStore остался бы выключенным).
     */
    fun onNotificationPermissionGranted() {
        viewModelScope.launch {
            settingsRepository.setRemindersEnabled(true)
            notificationScheduler.scheduleAll()
        }
    }

    /**
     * Бонусная (вторая) попытка дня/ивента после просмотра рекламы:
     * помечаем партию как бонусную, фиксируем оплату рекламы,
     * сбрасываем счётчик interstitial (чтобы не показывать две рекламы подряд)
     * и перезапускаем.
     */
    fun startSecondAttempt() {
        isBonusAttempt = true
        viewModelScope.launch {
            val mode = gameMode
            when {
                mode is GameMode.Daily -> settingsRepository.setDailySecondAttemptAdDay(localEpochDay())
                mode.eventId != null -> {
                    SeasonalEvent.fromId(mode.eventId)?.let { event ->
                        settingsRepository.setEventSecondAttemptAdDay(mode.eventId, event.seasonDay())
                    }
                }
            }
            interstitialManager.markRewardedShown()
        }
        onEvent(GameEvent.Restart)
    }

    fun canShowDoubleAd(): Boolean {
        return gameMode !is GameMode.Journey &&
                gameMode !is GameMode.AllIn &&
                gameMode !is GameMode.Daily &&
                gameMode.eventId == null &&
                score > 0 &&
                adManager.isRewardedLoaded()
    }

    fun doubleScoreWithAd() {
        val currentState = _state.value as? GameState.GameOver ?: return
        if (!currentState.canDoubleScore || scoreDoubled) return

        scoreDoubled = true
        score *= 2

        viewModelScope.launch {
            gameStatsRepository.updateResultScore(lastResultId, score)

            val newTotalScore = previousTotalScoreBeforeGame + score
            val newRank = Rank.fromScore(newTotalScore)

            val previousRank = previousRankBeforeGame
            val rankUp = if (previousRank != null && newRank.ordinal > previousRank.ordinal) {
                newRank
            } else {
                null
            }

            val totalGames = gameStatsRepository.getTotalStats()?.gamesPlayed ?: 0
            val modeGamesCount = getModeGamesCount()
            val overall = gameStatsRepository.getOverallStatistics()
            val totalCorrectAnswers = overall?.totalCorrectAnswers ?: 0
            val totalScore = overall?.totalScore ?: 0
            val perfectGamesCount = gameStatsRepository.getPerfectGamesCount()
            val globalStreak = gameStatsRepository.getGlobalStreakValue()

            val updatedResult = GameResult(
                id = lastResultId,
                modeId = gameMode.id,
                score = score,
                correctAnswers = correctCount,
                totalQuestions = answeredCount,
                timeSpent = System.currentTimeMillis() - startTime,
                date = System.currentTimeMillis()
            )

            val newAchievements = achievementManager.checkAchievements(
                gameResult = updatedResult,
                totalGamesCount = totalGames,
                modeGamesCount = modeGamesCount,
                totalCorrectAnswers = totalCorrectAnswers,
                streak = globalStreak,
                perfectGamesCount = perfectGamesCount,
                totalScore = totalScore,
                eventDaysCompleted = loadEventDaysCompleted()
            )

            _state.value = currentState.copy(
                finalScore = score,
                scoreDoubled = true,
                canDoubleScore = false,
                newRank = rankUp ?: currentState.newRank,
                newAchievements = currentState.newAchievements + newAchievements
            )

            // Rewarded сбрасывает cooldown Interstitial
            interstitialManager.markRewardedShown()

            adManager.loadRewarded()
        }
    }

    private fun restartGame() {
        answerHistory.clear()
        currentIndex = 0
        score = 0
        correctCount = 0
        answeredCount = 0
        lives = gameMode.lives ?: 0
        consecutiveCorrect = 0
        maxStreak = 0
        skipsUsed = 0
        isCompleteHandled = false
        answeredIndex = -1
        isLoadingNextBatch = false
        rewardedUsedThisGame = false
        rewardedUsedForSkip = false
        hintUsed = false
        scoreDoubled = false
        pendingAllInGameOver = false
        secondChanceBank = 0
        secondChanceUsed = false

        loadQuestions()
    }

    private fun skipQuestion() {
        if (_state.value !is GameState.Active) return
        if (isCompleteHandled) return

        if (gameMode.canSkip) {
            if (skipsUsed >= gameMode.maxSkips) return
            skipsUsed++
        } else {
            return
        }

        skipQuestionInternal()
    }

    /** Подсказка 50/50: одна на партию, прячет два неверных варианта.
     *  Событие приходит из UI после успешно досмотренного rewarded. */
    private fun useHint() {
        val currentState = _state.value as? GameState.Active ?: return
        if (isCompleteHandled) return
        if (!currentState.hintAvailable) return
        // Уже применена на текущем вопросе — повторно не срабатывает.
        if (currentState.hintHiddenOptions.isNotEmpty()) return

        val question = currentState.currentQuestion
        val wrongIndices = question.options.indices.filter { it != question.correctIndex }
        // Контент гарантирует 4 варианта, но страховка не помешает.
        if (wrongIndices.size < 2) return

        hintUsed = true
        _state.value = currentState.copy(
            hintAvailable = false,
            hintHiddenOptions = wrongIndices.shuffled().take(2).toSet()
        )
    }

    private fun skipQuestionInternal() {
        viewModelScope.launch {
            currentIndex++

            if (currentIndex >= questions.size) {
                if (gameMode.defaultQuestions == Int.MAX_VALUE) {
                    loadNextBatch()
                    if (currentIndex >= questions.size) {
                        endGame()
                        return@launch
                    }
                    showCurrentQuestion()
                } else {
                    endGame()
                }
            } else {
                showCurrentQuestion()
            }
        }
    }

    private suspend fun getModeGamesCount(): Map<String, Int> {
        return GameMode.allModes.associate { mode ->
            mode.id to gameStatsRepository.getGamesCount(mode.id)
        }
    }

    /** Возвращает последний пройденный день для каждого сезонного ивента. */
    private suspend fun loadEventDaysCompleted(): Map<String, Int> {
        return SeasonalEvent.entries.associate { event ->
            val data = settingsRepository.observeEventData(event.id).first()
            event.id to data.lastDay
        }
    }

    companion object {
        private const val BATCH_SIZE = 20
    }
}