package com.abvsoft.compare.presentation.component

import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow
import kotlin.math.roundToInt

/**
 * Пилюля издания на главном экране.
 *
 * Медленно парит вверх-вниз (±4dp) — бесконечная анимация.
 * Каждый flavor переопределяет [R.string.edition_badge] своим именем.
 */
@Composable
fun EditionBadge(
    text: String,
    modifier: Modifier = Modifier
) {
    if (text.isBlank()) return

    val infiniteTransition = rememberInfiniteTransition(label = "badgeFloat")
    val floatOffset by infiniteTransition.animateFloat(
        initialValue = -8f,
        targetValue = 8f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 2600, easing = androidx.compose.animation.core.EaseInOutCubic),
            repeatMode = RepeatMode.Reverse
        ),
        label = "floatY"
    )

    Box(
        modifier = modifier
            .offset { IntOffset(0, floatOffset.roundToInt()) }
            .appShadow(
                shape = RoundedCornerShape(99.dp),
                offsetX = 2.dp,
                offsetY = 2.dp,
                color = AppColors.Ink
            )
            .border(
                width = UiDefaults.BorderWidth,
                color = AppColors.Ink,
                shape = RoundedCornerShape(99.dp)
            )
            .background(
                color = AppColors.AccentYellow,
                shape = RoundedCornerShape(99.dp)
            )
            .padding(horizontal = 18.dp, vertical = 7.dp)
    ) {
        Text(
            text = text,
            style = MaterialTheme.typography.labelLarge,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            color = AppColors.Paper,
            textAlign = TextAlign.Center,
            letterSpacing = 0.5.sp
        )
    }
}