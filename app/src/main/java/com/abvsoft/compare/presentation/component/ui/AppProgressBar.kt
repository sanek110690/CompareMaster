package com.abvsoft.compare.presentation.component.ui

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.ProgressBarRangeInfo
import androidx.compose.ui.semantics.progressBarRangeInfo
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.core.theme.AppColors

/**
 * Прогресс-бар приложения: чернильная капсула-обводка, бумажный трек
 * и кислотная заливка прогресса с мягкой анимацией.
 */
@Composable
fun AppProgressBar(
    progress: Float,
    modifier: Modifier = Modifier,
    fillColor: Color = AppColors.AccentYellow,
    trackColor: Color = AppColors.PaperDark,
    borderColor: Color = AppColors.Ink,
    height: Dp = 14.dp
) {
    val shape = CircleShape
    val clamped = progress.coerceIn(0f, 1f)
    val animated by animateFloatAsState(
        targetValue = clamped,
        animationSpec = tween(durationMillis = 350),
        label = "app_progress"
    )

    Box(
        modifier = modifier
            .height(height)
            .clip(shape)
            .border(UiDefaults.BorderWidth, borderColor, shape)
            .background(trackColor, shape)
            // Для TalkBack: озвучиваем прогресс как индикатор (0..1),
            // иначе заливка — просто декоративные боксы.
            .semantics(mergeDescendants = true) {
                progressBarRangeInfo = ProgressBarRangeInfo(clamped, 0f..1f)
            }
    ) {
        Box(
            modifier = Modifier
                .fillMaxHeight()
                .fillMaxWidth(animated)
                .background(fillColor, shape)
        )
    }
}
