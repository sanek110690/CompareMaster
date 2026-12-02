package com.abvsoft.compare.presentation.screen.menu

import android.Manifest
import android.app.Activity
import android.content.Context
import android.content.pm.PackageManager
import android.os.Build
import androidx.core.content.ContextCompat
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.core.ads.AdManager
import com.abvsoft.compare.core.ads.InterstitialManager
import com.abvsoft.compare.core.notifications.NotificationScheduler
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.localEpochDay
import com.abvsoft.compare.data.local.datastore.SettingsDataStore
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.onEach
import kotlinx.coroutines.flow.launchIn
import kotlinx.coroutines.launch
import jakarta.inject.Inject

/** Состояние карточки «Испытание дня» на экране режимов. */
data class DailyChallengeUiState(
    val isCompletedToday: Boolean = false,
    /** Сегодняшняя попытка уже сыграна, но бонусная (за рекламу) — ещё нет. */
    val canSecondAttempt: Boolean = false,
    /** Реклама оплачена, но игра не завершена — можно повторить бесплатно. */
    val hasUnfinishedBonusAttempt: Boolean = false,
    val streak: Int = 0,
    /** Результат последнего завершённого испытания — для «Итога дня». */
    val score: Int = 0,
    val correct: Int = 0,
    val total: Int = 0
)

/** Состояние карточки сезонного ивента на главной. */
data class EventChallengeUiState(
    val eventId: String = "",
    val seasonDay: Int = -1,
    /** День сезона последнего сыгранного испытания (0 — не играли). */
    val lastDay: Int = 0,
    val isCompletedToday: Boolean = false,
    /** Сегодняшняя попытка уже сыграна, но бонусная (за рекламу) — ещё нет. */
    val canSecondAttempt: Boolean = false,
    /** Реклама оплачена, но игра не завершена — можно повторить бесплатно. */
    val hasUnfinishedBonusAttempt: Boolean = false,
    val streak: Int = 0,
    val score: Int = 0,
    val correct: Int = 0,
    val total: Int = 0
)

/** Состояние баннера/карточки «Колесо фортуны» в меню. */
data class WheelUiBanner(
    /** Номер дня последней прокрутки (0 — не крутили). */
    val lastSpinDay: Long = 0L,
    /** Остаток приза «×2 очки», минут. */
    val doubleScoreMinutesLeft: Int = 0,
    /** Неиспользованные заряды бесплатных подсказок (призы колеса). */
    val freeFifty: Int = 0,
    val freeFreeze: Int = 0,
    val freeFriend: Int = 0,
    val freeSkip: Int = 0
)

@HiltViewModel
class MainMenuViewModel @Inject constructor(
    @param:ApplicationContext private val context: Context,
    private val soundPlayer: SoundPlayer,
    private val settingsRepository: SettingsRepository,
    private val notificationScheduler: NotificationScheduler,
    private val adManager: AdManager,
    private val interstitialManager: InterstitialManager
) : ViewModel() {

    /**
     * Предзагрузка рекламы в меню: к моменту первой партии и первого выхода
     * в меню объявления уже готовы (выше fill). Загрузка бесплатна и идемпотентна —
     * AdManager сам пропускает повторные запросы, показы не меняются.
     */
    fun preloadAds() {
        adManager.loadRewarded()
        adManager.loadInterstitial()
    }

    /**
     * Бонусная попытка испытания дня/ивента за просмотр рекламы.
     * [onUnavailable] — ролик ещё не загружен (показываем тост).
     */
    fun showSecondAttemptAd(
        activity: Activity,
        onRewarded: () -> Unit,
        onUnavailable: () -> Unit = {}
    ) {
        if (!adManager.isRewardedLoaded()) {
            adManager.loadRewarded()
            onUnavailable()
            return
        }
        adManager.showRewarded(
            activity = activity,
            onRewarded = {
                viewModelScope.launch { interstitialManager.markRewardedShown() }
                onRewarded()
            },
            placement = "second_attempt"
        )
    }

    private val _askForNotifications = MutableStateFlow(false)

    /** Первый запуск на Android 13+: попросить разрешение на уведомления. */
    val askForNotifications: StateFlow<Boolean> = _askForNotifications.asStateFlow()

    private val _showOnboarding = MutableStateFlow(false)

    /** Онбординг показывается один раз — при самом первом запуске. */
    val showOnboarding: StateFlow<Boolean> = _showOnboarding.asStateFlow()

    private val _selectedDifficulty = MutableStateFlow(SettingsDataStore.DIFFICULTY_MIX)

    /** Выбранная сложность: 0 = Микс, 1–4 — явный выбор (запоминается). */
    val selectedDifficulty: StateFlow<Int> = _selectedDifficulty.asStateFlow()

    /** Установить сложность прямо с экрана режимов (без перехода в настройки). */
    fun setSelectedDifficulty(difficulty: Int) {
        viewModelScope.launch {
            settingsRepository.setSelectedDifficulty(difficulty)
        }
    }

    /** Выбранные жанры (music): pipe-разделённый список, пусто = все. */
    private val _selectedGenres = MutableStateFlow("")

    val selectedGenres: StateFlow<String> = _selectedGenres.asStateFlow()

    fun setSelectedGenres(genres: String) {
        viewModelScope.launch {
            settingsRepository.setSelectedGenres(genres)
        }
    }

    private val _dailyChallenge = MutableStateFlow(DailyChallengeUiState())

    /** Испытание дня: пройдено ли сегодня и сколько дней серия. */
    val dailyChallenge: StateFlow<DailyChallengeUiState> = _dailyChallenge.asStateFlow()

    private val _holidayChallenge = MutableStateFlow(EventChallengeUiState())

    /** Новогодний ивент: день сезона, пройдено ли сегодня, серия. */
    val holidayChallenge: StateFlow<EventChallengeUiState> = _holidayChallenge.asStateFlow()

    private val _halloweenChallenge = MutableStateFlow(EventChallengeUiState())

    /** Хэллоуин: день сезона, пройдено ли сегодня, серия. */
    val halloweenChallenge: StateFlow<EventChallengeUiState> = _halloweenChallenge.asStateFlow()

    private val _spaceWeekChallenge = MutableStateFlow(EventChallengeUiState())

    /** Космическая неделя: день сезона, пройдено ли сегодня, серия. */
    val spaceWeekChallenge: StateFlow<EventChallengeUiState> = _spaceWeekChallenge.asStateFlow()

    private val _valentinesChallenge = MutableStateFlow(EventChallengeUiState())

    /** День всех влюблённых: день сезона, пройдено ли сегодня, серия. */
    val valentinesChallenge: StateFlow<EventChallengeUiState> = _valentinesChallenge.asStateFlow()

    private val _womensDayChallenge = MutableStateFlow(EventChallengeUiState())

    /** 8 Марта: день сезона, пройдено ли сегодня, серия. */
    val womensDayChallenge: StateFlow<EventChallengeUiState> = _womensDayChallenge.asStateFlow()

    private val _victoryDayChallenge = MutableStateFlow(EventChallengeUiState())

    /** День Победы: день сезона, пройдено ли сегодня, серия. */
    val victoryDayChallenge: StateFlow<EventChallengeUiState> = _victoryDayChallenge.asStateFlow()

    private val _wheel = MutableStateFlow(WheelUiBanner())

    /** Колесо фортуны: доступна ли сегодня прокрутка и активные призы. */
    val wheel: StateFlow<WheelUiBanner> = _wheel.asStateFlow()

    init {
        viewModelScope.launch {
            val needsPermission = Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
                    ContextCompat.checkSelfPermission(
                        context,
                        Manifest.permission.POST_NOTIFICATIONS
                    ) != PackageManager.PERMISSION_GRANTED

            if (needsPermission && !settingsRepository.hasAskedForNotifications()) {
                _askForNotifications.value = true
            }

            if (!settingsRepository.isOnboardingCompleted().first()) {
                _showOnboarding.value = true
            }
        }

        settingsRepository.observeSelectedDifficulty()
            .onEach { _selectedDifficulty.value = it }
            .launchIn(viewModelScope)

        settingsRepository.observeSelectedGenres()
            .onEach { _selectedGenres.value = it }
            .launchIn(viewModelScope)

        settingsRepository.observeDailyChallenge()
            .onEach { data ->
                val today = localEpochDay()
                val isCompletedToday = data.lastDay == today
                val bonusCompleted = data.secondAttemptDay == today
                val bonusAdPaid = data.secondAttemptAdDay == today
                val isPerfect = isCompletedToday && data.correct >= data.total && data.total > 0
                _dailyChallenge.value = DailyChallengeUiState(
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeEventData(SeasonalEvent.NEW_YEAR.id)
            .onEach { data ->
                val sd = SeasonalEvent.NEW_YEAR.seasonDay()
                val isCompletedToday = data.lastDay == sd
                val bonusCompleted = data.secondAttemptDay == sd
                val bonusAdPaid = data.secondAttemptAdDay == sd
                val isPerfect = isCompletedToday && data.correct >= data.total && sd > 0
                _holidayChallenge.value = EventChallengeUiState(
                    eventId = SeasonalEvent.NEW_YEAR.id,
                    seasonDay = sd,
                    lastDay = data.lastDay,
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeEventData(SeasonalEvent.HALLOWEEN.id)
            .onEach { data ->
                val sd = SeasonalEvent.HALLOWEEN.seasonDay()
                val isCompletedToday = data.lastDay == sd
                val bonusCompleted = data.secondAttemptDay == sd
                val bonusAdPaid = data.secondAttemptAdDay == sd
                val isPerfect = isCompletedToday && data.correct >= data.total && sd > 0
                _halloweenChallenge.value = EventChallengeUiState(
                    eventId = SeasonalEvent.HALLOWEEN.id,
                    seasonDay = sd,
                    lastDay = data.lastDay,
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeEventData(SeasonalEvent.SPACE_WEEK.id)
            .onEach { data ->
                val sd = SeasonalEvent.SPACE_WEEK.seasonDay()
                val isCompletedToday = data.lastDay == sd
                val bonusCompleted = data.secondAttemptDay == sd
                val bonusAdPaid = data.secondAttemptAdDay == sd
                val isPerfect = isCompletedToday && data.correct >= data.total && sd > 0
                _spaceWeekChallenge.value = EventChallengeUiState(
                    eventId = SeasonalEvent.SPACE_WEEK.id,
                    seasonDay = sd,
                    lastDay = data.lastDay,
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeEventData(SeasonalEvent.VALENTINES.id)
            .onEach { data ->
                val sd = SeasonalEvent.VALENTINES.seasonDay()
                val isCompletedToday = data.lastDay == sd
                val bonusCompleted = data.secondAttemptDay == sd
                val bonusAdPaid = data.secondAttemptAdDay == sd
                val isPerfect = isCompletedToday && data.correct >= data.total && sd > 0
                _valentinesChallenge.value = EventChallengeUiState(
                    eventId = SeasonalEvent.VALENTINES.id,
                    seasonDay = sd,
                    lastDay = data.lastDay,
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeEventData(SeasonalEvent.WOMENS_DAY.id)
            .onEach { data ->
                val sd = SeasonalEvent.WOMENS_DAY.seasonDay()
                val isCompletedToday = data.lastDay == sd
                val bonusCompleted = data.secondAttemptDay == sd
                val bonusAdPaid = data.secondAttemptAdDay == sd
                val isPerfect = isCompletedToday && data.correct >= data.total && sd > 0
                _womensDayChallenge.value = EventChallengeUiState(
                    eventId = SeasonalEvent.WOMENS_DAY.id,
                    seasonDay = sd,
                    lastDay = data.lastDay,
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeEventData(SeasonalEvent.VICTORY_DAY.id)
            .onEach { data ->
                val sd = SeasonalEvent.VICTORY_DAY.seasonDay()
                val isCompletedToday = data.lastDay == sd
                val bonusCompleted = data.secondAttemptDay == sd
                val bonusAdPaid = data.secondAttemptAdDay == sd
                val isPerfect = isCompletedToday && data.correct >= data.total && sd > 0
                _victoryDayChallenge.value = EventChallengeUiState(
                    eventId = SeasonalEvent.VICTORY_DAY.id,
                    seasonDay = sd,
                    lastDay = data.lastDay,
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeWheelData()
            .onEach { data ->
                _wheel.value = WheelUiBanner(
                    lastSpinDay = data.lastSpinDay,
                    doubleScoreMinutesLeft =
                        (((data.doubleScoreUntil - System.currentTimeMillis()) +
                                59_999) / 60_000).coerceAtLeast(0).toInt(),
                    freeFifty = data.freeFifty,
                    freeFreeze = data.freeFreeze,
                    freeFriend = data.freeFriend,
                    freeSkip = data.freeSkip
                )
            }
            .launchIn(viewModelScope)
    }

    /** Закрыть онбординг (крестик, «Начать») и больше не показывать. */
    fun dismissOnboarding() {
        _showOnboarding.value = false
        viewModelScope.launch {
            settingsRepository.setOnboardingCompleted(true)
        }
    }

    fun playClickSound() {
        soundPlayer.playClick()
    }

    /** Пометка: реклама для бонусной попытки оплачена (вызывается перед навигацией). */
    fun markBonusAdWatched(modeId: String) {
        viewModelScope.launch {
            val mode = GameMode.fromId(modeId)
            when {
                mode is GameMode.Daily -> settingsRepository.setDailySecondAttemptAdDay(localEpochDay())
                mode.eventId != null -> {
                    SeasonalEvent.fromId(mode.eventId)?.let { event ->
                        settingsRepository.setEventSecondAttemptAdDay(mode.eventId, event.seasonDay())
                    }
                }
            }
        }
    }

    /** Перечитать все ивенты из DataStore и обновить UI-состояние. */
    fun refreshEvents() {
        viewModelScope.launch {
            SeasonalEvent.entries.forEach { event ->
                val data = settingsRepository.observeEventData(event.id).first()
                val sd = event.seasonDay()
                val isCompletedToday = data.lastDay == sd
                val bonusCompleted = data.secondAttemptDay == sd
                val bonusAdPaid = data.secondAttemptAdDay == sd
                val isPerfect = isCompletedToday && data.correct >= data.total && sd > 0
                val uiState = EventChallengeUiState(
                    eventId = event.id,
                    seasonDay = sd,
                    lastDay = data.lastDay,
                    isCompletedToday = isCompletedToday,
                    canSecondAttempt = isCompletedToday && !bonusCompleted && !bonusAdPaid && !isPerfect,
                    hasUnfinishedBonusAttempt = isCompletedToday && !bonusCompleted && bonusAdPaid && !isPerfect,
                    streak = data.streak,
                    score = data.score,
                    correct = data.correct,
                    total = data.total
                )
                when (event) {
                    SeasonalEvent.NEW_YEAR -> _holidayChallenge.value = uiState
                    SeasonalEvent.HALLOWEEN -> _halloweenChallenge.value = uiState
                    SeasonalEvent.SPACE_WEEK -> _spaceWeekChallenge.value = uiState
                    SeasonalEvent.VALENTINES -> _valentinesChallenge.value = uiState
                    SeasonalEvent.WOMENS_DAY -> _womensDayChallenge.value = uiState
                    SeasonalEvent.VICTORY_DAY -> _victoryDayChallenge.value = uiState
                }
            }
        }
    }

    /**
     * Результат системного диалога разрешения.
     * Запоминаем, что спросили, и при выдаче сразу включаем напоминания.
     */
    fun onNotificationPermissionResult(granted: Boolean) {
        _askForNotifications.value = false
        viewModelScope.launch {
            settingsRepository.setAskedForNotifications(true)
            if (granted) {
                settingsRepository.setRemindersEnabled(true)
                notificationScheduler.scheduleAll()
            }
        }
    }
}
