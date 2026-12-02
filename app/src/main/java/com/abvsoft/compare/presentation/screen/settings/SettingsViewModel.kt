package com.abvsoft.compare.presentation.screen.settings

import android.Manifest
import android.content.Context
import android.content.pm.PackageManager
import android.os.Build
import androidx.core.content.ContextCompat
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.core.ads.AdsConsentManager
import com.abvsoft.compare.core.manager.ProgressResetManager
import com.abvsoft.compare.core.notifications.NotificationChannelManager
import com.abvsoft.compare.core.notifications.NotificationHelper
import com.abvsoft.compare.core.notifications.NotificationScheduler
import com.abvsoft.compare.core.player.MusicPlayer
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.LanguageManager
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.launchIn
import kotlinx.coroutines.flow.onEach
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class SettingsViewModel @Inject constructor(
    @param:ApplicationContext private val context: Context,
    private val settingsRepository: SettingsRepository,
    private val progressResetManager: ProgressResetManager,
    private val adsConsentManager: AdsConsentManager,
    private val languageManager: LanguageManager,
    private val musicPlayer: MusicPlayer,
    private val soundPlayer: SoundPlayer,
    private val notificationScheduler: NotificationScheduler,
    private val questionRepository: QuestionRepository
) : ViewModel() {

    private val _state = MutableStateFlow(SettingsState())
    val state: StateFlow<SettingsState> = _state.asStateFlow()

    // Debug: переопределение сезонного ивента (только для debug-сборок).
    private val _debugEventId = MutableStateFlow<String?>(SeasonalEvent.debugOverrideEventId)
    val debugEventId: StateFlow<String?> = _debugEventId.asStateFlow()

    private val _debugEventDay = MutableStateFlow(SeasonalEvent.debugOverrideDay)
    val debugEventDay: StateFlow<Int> = _debugEventDay.asStateFlow()

    init {
        loadSettings()
    }

    private fun loadSettings() {
        // Сразу проверяем разрешение (для Android 13+)
        refreshRemindersState()

        settingsRepository.isSoundEnabled()
            .onEach { _state.value = _state.value.copy(isSoundEnabled = it) }
            .launchIn(viewModelScope)

        settingsRepository.isMusicEnabled()
            .onEach { _state.value = _state.value.copy(isMusicEnabled = it) }
            .launchIn(viewModelScope)

        settingsRepository.isVibrationEnabled()
            .onEach { _state.value = _state.value.copy(isVibrationEnabled = it) }
            .launchIn(viewModelScope)

        // Тумблер = разрешение ОС И сохранённое желание пользователя.
        settingsRepository.isRemindersEnabled()
            .onEach { stored ->
                _state.value = _state.value.copy(
                    isRemindersEnabled = hasNotificationPermission() && stored
                )
            }
            .launchIn(viewModelScope)

        settingsRepository.observeSelectedDifficulty()
            .onEach { _state.value = _state.value.copy(selectedDifficulty = it) }
            .launchIn(viewModelScope)

        settingsRepository.observeSelectedGenres()
            .onEach { _state.value = _state.value.copy(selectedGenres = it) }
            .launchIn(viewModelScope)

        _state.value = _state.value.copy(currentLanguage = languageManager.getCurrentLanguage())
        _state.value = _state.value.copy(isPersonalizedAdsEnabled = adsConsentManager.getConsent())
    }

    /** Есть ли разрешение на уведомления (до Android 13 оно не требуется). */
    private fun hasNotificationPermission(): Boolean {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.TIRAMISU) return true
        return ContextCompat.checkSelfPermission(
            context,
            Manifest.permission.POST_NOTIFICATIONS
        ) == PackageManager.PERMISSION_GRANTED
    }

    /**
     * Пересчитывает состояние тумблера и приводит расписание в соответствие.
     * Вызывается при инициализации, при каждом ON_RESUME и при возврате
     * из системных настроек уведомлений.
     */
    fun refreshRemindersState() {
        viewModelScope.launch {
            val enabled = hasNotificationPermission() &&
                    settingsRepository.isRemindersEnabled().first()

            _state.value = _state.value.copy(isRemindersEnabled = enabled)

            if (enabled) {
                notificationScheduler.scheduleAll()
            } else {
                notificationScheduler.cancelAll()
            }
        }
    }

    /**
     * Пользователь выдал разрешение POST_NOTIFICATIONS — включаем напоминания
     * и планируем работу. Без этого DataStore оставался выключенным,
     * и воркер всегда выходил на первой проверке.
     */
    fun onNotificationPermissionGranted() {
        viewModelScope.launch {
            settingsRepository.setRemindersEnabled(true)
            _state.value = _state.value.copy(isRemindersEnabled = true)
            notificationScheduler.scheduleAll()
        }
    }

    /** Возврат из системных настроек уведомлений. */
    fun onReturnedFromNotificationSettings() {
        if (hasNotificationPermission()) {
            onNotificationPermissionGranted()
        } else {
            refreshRemindersState()
        }
    }

    fun onEvent(event: SettingsEvent) {
        when (event) {
            is SettingsEvent.ToggleSound -> toggleSound()
            is SettingsEvent.ToggleMusic -> toggleMusic()
            is SettingsEvent.ToggleVibration -> toggleVibration()
            is SettingsEvent.ChangeLanguage -> changeLanguage(event.languageCode)
            is SettingsEvent.SetPersonalizedAds -> setPersonalizedAds(event.enabled)
            is SettingsEvent.SelectDifficulty -> selectDifficulty(event.difficulty)
            is SettingsEvent.SelectGenres -> selectGenres(event.genres)
            is SettingsEvent.ResetStatistics -> resetStatistics()
            is SettingsEvent.ToggleReminders -> toggleReminders()
        }
    }

    private fun setPersonalizedAds(enabled: Boolean) {
        adsConsentManager.setConsent(enabled)
        _state.value = _state.value.copy(isPersonalizedAdsEnabled = enabled)
    }

    private fun selectDifficulty(difficulty: Int) {
        _state.value = _state.value.copy(selectedDifficulty = difficulty)
        viewModelScope.launch {
            settingsRepository.setSelectedDifficulty(difficulty)
        }
    }

    private fun selectGenres(genres: String) {
        _state.value = _state.value.copy(selectedGenres = genres)
        viewModelScope.launch {
            settingsRepository.setSelectedGenres(genres)
        }
    }

    private fun toggleSound() {
        viewModelScope.launch {
            val newValue = !_state.value.isSoundEnabled
            settingsRepository.setSoundEnabled(newValue)
            _state.value = _state.value.copy(isSoundEnabled = newValue)
        }
    }

    private fun toggleMusic() {
        viewModelScope.launch {
            val newValue = !_state.value.isMusicEnabled
            settingsRepository.setMusicEnabled(newValue)
            _state.value = _state.value.copy(isMusicEnabled = newValue)

            if (newValue) musicPlayer.startMusic() else musicPlayer.stopMusic()
        }
    }

    private fun toggleVibration() {
        viewModelScope.launch {
            val newValue = !_state.value.isVibrationEnabled
            settingsRepository.setVibrationEnabled(newValue)
            _state.value = _state.value.copy(isVibrationEnabled = newValue)
        }
    }

    /**
     * Переключение напоминаний.
     * Пишем в DataStore только реальное желание пользователя; показ тумблера
     * дополнительно учитывает разрешение POST_NOTIFICATIONS.
     */
    private fun toggleReminders() {
        viewModelScope.launch {
            val newValue = !_state.value.isRemindersEnabled
            settingsRepository.setRemindersEnabled(newValue)
            _state.value = _state.value.copy(
                isRemindersEnabled = newValue && hasNotificationPermission()
            )

            if (newValue) {
                notificationScheduler.scheduleAll()
            } else {
                notificationScheduler.cancelAll()
            }
        }
    }

    private fun changeLanguage(languageCode: String) {
        val appliedLanguage = languageManager.setLanguage(languageCode)
        _state.value = _state.value.copy(currentLanguage = appliedLanguage)
        // Имена каналов в системных настройках тоже должны сменить язык сразу:
        // restartApp() пересоздаёт активити, но не процесс (Application.onCreate
        // не выполнится), поэтому каналы пересоздаём здесь — createChannels
        // с существующим id обновляет name/description на новый язык.
        NotificationChannelManager.createChannels(context)
        languageManager.restartApp()
    }

    private fun resetStatistics() {
        viewModelScope.launch {
            progressResetManager.resetAll()
        }
    }

    fun playClickSound() {
        soundPlayer.playClick()
    }

    /** Только для debug-сборки: установить переопределение ивента. */
    fun setDebugEvent(eventId: String?, day: Int = 2) {
        SeasonalEvent.debugOverrideEventId = eventId
        SeasonalEvent.debugOverrideDay = if (eventId != null) day else 0
        _debugEventId.value = eventId
        _debugEventDay.value = if (eventId != null) day else 0
    }

    /** Только для debug-сборки: сбросить переопределение ивента. */
    fun clearDebugOverride() {
        SeasonalEvent.clearDebugOverride()
        _debugEventId.value = null
        _debugEventDay.value = 0
    }

    /** Только для debug-сборки: получить maxDay для выбранного ивента. */
    fun getDebugEventMaxDay(eventId: String): Int {
        return SeasonalEvent.fromId(eventId)?.maxDay ?: 1
    }

    /** Только для debug-сборки: мгновенная проверка канала и разрешения. */
    fun showTestNotification() {
        NotificationHelper.showGeneralReminder(context)
    }

    /** Только для debug-сборки: мгновенная проверка пуша с фактом. */
    fun showTestFactNotification() {
        viewModelScope.launch {
            val fact = questionRepository.getRandomFact(
                settingsRepository.getLastFactQuestionId()
            )

            if (fact != null) {
                val shown = NotificationHelper.showFactNotification(context, fact.text)
                if (shown) {
                    settingsRepository.setLastFactQuestionId(fact.id)
                }
            } else {
                NotificationHelper.showGeneralReminder(context)
            }
        }
    }

    fun openPrivacyPolicy() {
        adsConsentManager.openPrivacyPolicy()
    }

    fun openAboutProject() {
        adsConsentManager.openAboutApp()
    }
}