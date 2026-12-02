package com.abvsoft.compare.core.theme

import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.res.colorResource
import com.abvsoft.compare.R

/**
 * Material3-схема приложения: тёплая бумага, чернила и кислотные акценты.
 * Собирается только из ключей colors.xml.
 *
 * Приложение всегда светлое: тёмной темы нет, dynamic color тоже —
 * системный палитро-генератор разрушил бы фирменный стиль на Android 12+.
 */
@Composable
private fun appColorScheme(): ColorScheme = lightColorScheme(
    primary = colorResource(R.color.ink),
    onPrimary = colorResource(R.color.paper),
    primaryContainer = colorResource(R.color.accent_yellow),
    onPrimaryContainer = colorResource(R.color.ink),
    secondary = colorResource(R.color.accent_cyan),
    onSecondary = colorResource(R.color.ink),
    secondaryContainer = colorResource(R.color.paper_dark),
    onSecondaryContainer = colorResource(R.color.ink),
    tertiary = colorResource(R.color.accent_pink),
    onTertiary = colorResource(R.color.ink),
    tertiaryContainer = colorResource(R.color.paper_dark),
    onTertiaryContainer = colorResource(R.color.ink),
    background = colorResource(R.color.paper),
    onBackground = colorResource(R.color.ink),
    surface = colorResource(R.color.card),
    onSurface = colorResource(R.color.ink),
    surfaceVariant = colorResource(R.color.paper_dark),
    onSurfaceVariant = colorResource(R.color.ink_soft),
    outline = colorResource(R.color.ink),
    outlineVariant = colorResource(R.color.paper_dark),
    error = colorResource(R.color.wrong),
    onError = colorResource(R.color.card),
    errorContainer = colorResource(R.color.paper_dark),
    onErrorContainer = colorResource(R.color.wrong),
    inversePrimary = colorResource(R.color.accent_yellow),
    inverseSurface = colorResource(R.color.ink),
    inverseOnSurface = colorResource(R.color.paper),
    scrim = colorResource(R.color.ink),
    surfaceDim = colorResource(R.color.paper_dark),
    surfaceBright = colorResource(R.color.card),
    surfaceContainerLowest = colorResource(R.color.card),
    surfaceContainerLow = colorResource(R.color.paper),
    surfaceContainer = colorResource(R.color.paper_dark),
    surfaceContainerHigh = colorResource(R.color.paper_dark),
    surfaceContainerHighest = colorResource(R.color.paper_dark)
)

/**
 * Параметры [themeMode] и [dynamicColor] оставлены для совместимости сигнатуры,
 * но игнорируются: схема приложения одна и всегда светлая.
 */
@Composable
fun TrueOrFalseTheme(
    themeMode: String = "light",
    dynamicColor: Boolean = false,
    content: @Composable () -> Unit
) {
    MaterialTheme(
        colorScheme = appColorScheme(),
        typography = getAdaptiveTypography(),
        content = content
    )
}
