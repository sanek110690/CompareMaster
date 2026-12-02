package com.abvsoft.compare.presentation.component

import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow
import kotlinx.coroutines.delay

/**
 * Таймер ответа: белая карточка с чернильной обводкой и офсет-тенью,
 * циановая полоса времени; на последних трёх секундах — красная с пульсом.
 */
@Composable
fun TimerDisplay(
    timeRemaining: Long,
    resetKey: Any,
    modifier: Modifier = Modifier,
    isPaused: Boolean = false,
    onTimeout: (() -> Unit)? = null
) {
    var currentTime by remember(resetKey) {
        mutableLongStateOf(timeRemaining)
    }

    LaunchedEffect(resetKey, isPaused) {
        if (isPaused) return@LaunchedEffect
        if (currentTime <= 0) return@LaunchedEffect

        while (currentTime > 0) {
            delay(100)
            currentTime = (currentTime - 100).coerceAtLeast(0)
        }

        onTimeout?.invoke()
    }

    val secondsRemaining = ((currentTime + 999) / 1000).toInt()

    val progress = if (timeRemaining > 0) {
        (currentTime / timeRemaining.toFloat()).coerceIn(0f, 1f)
    } else {
        0f
    }

    val isCritical = secondsRemaining in 1..3
    val timeColor = if (isCritical) AppColors.Wrong else AppColors.AccentCyan

    // Пульс карточки на последних 3 секундах
    val pulseScale = if (isCritical) {
        val transition = rememberInfiniteTransition(label = "timer_pulse")
        transition.animateFloat(
            initialValue = 1f,
            targetValue = 1.02f,
            animationSpec = infiniteRepeatable(
                animation = tween(360, easing = FastOutSlowInEasing),
                repeatMode = RepeatMode.Reverse
            ),
            label = "timer_pulse_scale"
        ).value
    } else {
        1f
    }

    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)

    Row(
        modifier = modifier
            .fillMaxWidth()
            .scale(pulseScale)
            .appShadow(
                shape = shape,
                offsetX = UiDefaults.ShadowOffset,
                offsetY = UiDefaults.ShadowOffset,
                color = AppColors.Ink
            )
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(AppColors.Card, shape)
            .padding(horizontal = 12.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(
            painter = painterResource(R.drawable.ic_timer),
            contentDescription = null,
            tint = timeColor,
            modifier = Modifier.size(22.dp)
        )

        Spacer(modifier = Modifier.width(12.dp))

        // Полоса времени
        Box(
            modifier = Modifier
                .weight(1f)
                .height(10.dp)
                .clip(RoundedCornerShape(5.dp))
                .border(UiDefaults.BorderWidth, AppColors.Ink, RoundedCornerShape(5.dp))
                .background(AppColors.PaperDark)
        ) {
            Box(
                modifier = Modifier
                    .fillMaxWidth(progress)
                    .fillMaxHeight()
                    .background(timeColor)
            )
        }

        Spacer(modifier = Modifier.width(12.dp))

        // Текст секунд
        Text(
            text = "${secondsRemaining}с",
            fontSize = 16.sp,
            fontWeight = FontWeight.ExtraBold,
            fontFamily = Nunito,
            color = AppColors.Ink,
            modifier = Modifier.widthIn(min = 32.dp),
            textAlign = TextAlign.End,
            maxLines = 1,
            overflow = TextOverflow.Clip
        )
    }
}
