package com.abvsoft.compare.presentation.component

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.composed
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.unit.dp

/**
 * Короткая вспышка цветом ответа по краям экрана.
 *
 * Рисуется в корневом Box ПОСЛЕ нижней шторки, поэтому видна и в момент,
 * когда фидбек уже открыт: зелёная — верно, красная — ошибка.
 */
@Composable
fun AnswerFlashOverlay(
    color: Color,
    trigger: Int,
    modifier: Modifier = Modifier
) {
    if (trigger <= 0) return

    val alpha = remember { Animatable(0f) }

    LaunchedEffect(trigger) {
        alpha.snapTo(0.45f)
        alpha.animateTo(
            targetValue = 0f,
            animationSpec = tween(durationMillis = 520, easing = LinearEasing)
        )
    }

    Canvas(modifier = modifier.fillMaxSize()) {
        drawRect(
            brush = Brush.radialGradient(
                colors = listOf(Color.Transparent, color.copy(alpha = alpha.value)),
                center = center,
                radius = size.maxDimension * 0.75f
            )
        )
    }
}

/**
 * Горизонтальная тряска контента (ошибка/таймаут).
 * [trigger] — любое новое значение перезапускает анимацию; 0 = покой.
 */
fun Modifier.shake(trigger: Int, amplitude: Float = 10f): Modifier = composed {
    val offset = remember { Animatable(0f) }

    LaunchedEffect(trigger) {
        if (trigger <= 0) return@LaunchedEffect
        for (factor in listOf(1f, -0.85f, 0.65f, -0.45f, 0.25f, 0f)) {
            offset.animateTo(
                targetValue = factor,
                animationSpec = tween(durationMillis = 42, easing = LinearEasing)
            )
        }
        offset.snapTo(0f)
    }

    graphicsLayer { translationX = offset.value * amplitude.dp.toPx() }
}
