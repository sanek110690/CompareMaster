package com.abvsoft.compare.presentation.screen.settings

data class SettingsState(
    val isSoundEnabled: Boolean = true,
    val isMusicEnabled: Boolean = true,
    val isVibrationEnabled: Boolean = true,
    val isRemindersEnabled: Boolean = false,
    val currentLanguage: String = "ru",
    val isPersonalizedAdsEnabled: Boolean = true,
    val selectedDifficulty: Int = 0,
    /** Выбранные жанры (music): pipe-список, пусто = все. */
    val selectedGenres: String = ""
)