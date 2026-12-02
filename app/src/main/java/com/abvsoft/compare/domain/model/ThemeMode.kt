package com.abvsoft.compare.domain.model

import androidx.annotation.StringRes
import com.abvsoft.compare.R

sealed class ThemeMode(
    val value: String,
    @param:StringRes val displayNameResId: Int
) {
    data object Light : ThemeMode("light", R.string.settings_theme_light)
    data object Dark : ThemeMode("dark", R.string.settings_theme_dark)
    data object System : ThemeMode("system", R.string.settings_theme_system)

    companion object {
        fun fromValue(value: String): ThemeMode {
            return when (value) {
                Light.value -> Light
                Dark.value -> Dark
                else -> System
            }
        }

        val allModes: List<ThemeMode> by lazy {
            listOf(Light, Dark, System)
        }
    }
}