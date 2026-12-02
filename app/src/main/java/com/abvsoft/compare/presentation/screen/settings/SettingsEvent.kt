package com.abvsoft.compare.presentation.screen.settings

sealed class SettingsEvent {
    data object ToggleSound : SettingsEvent()
    data object ToggleMusic : SettingsEvent()
    data object ToggleVibration : SettingsEvent()
    data object ToggleReminders : SettingsEvent()
    data class ChangeLanguage(val languageCode: String) : SettingsEvent()
    data class SetPersonalizedAds(val enabled: Boolean) : SettingsEvent()
    data class SelectDifficulty(val difficulty: Int) : SettingsEvent()
    data class SelectGenres(val genres: String) : SettingsEvent()
    data object ResetStatistics : SettingsEvent()
}