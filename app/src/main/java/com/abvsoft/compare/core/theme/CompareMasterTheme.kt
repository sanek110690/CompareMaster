package com.abvsoft.compare.core.theme

import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.material3.MaterialTheme

private val RecordsScheme = lightColorScheme(
    primary = AppAccent,
    onPrimary = CardBg,
    primaryContainer = AppSurface,
    onPrimaryContainer = AppInk,
    secondary = AppGold,
    onSecondary = AppInk,
    secondaryContainer = AppGoldLight,
    onSecondaryContainer = AppInk,
    tertiary = AppAccentLight,
    background = AppBg,
    onBackground = AppInk,
    surface = CardBg,
    onSurface = AppInk,
    surfaceVariant = AppSurface,
    onSurfaceVariant = AppInkMuted,
    outline = AppDivider,
    error = AppError,
)

@Composable
fun CompareMasterTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = RecordsScheme,
        typography = NeutralTypography,
        content = content
    )
}