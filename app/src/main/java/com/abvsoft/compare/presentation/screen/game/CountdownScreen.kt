package com.abvsoft.compare.presentation.screen.game

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.scale
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow
import com.abvsoft.compare.presentation.component.getModeVisuals
import kotlinx.coroutines.delay

/**
 * Отсчёт перед партией: большая цифра в кислотном стикере цвета режима.
 */
@Composable
fun CountdownScreen(
    seconds: Int,
    mode: GameMode
) {
    var scale by remember { mutableFloatStateOf(0.5f) }
    val modeVisuals = getModeVisuals(mode.id)

    // Анимация появления на каждой цифре
    LaunchedEffect(seconds) {
        scale = 0.5f
        delay(50)
        scale = 1f
    }

    val animatedScale by animateFloatAsState(
        targetValue = scale,
        animationSpec = tween(400),
        label = "countdown_scale"
    )

    val stickerShape = RoundedCornerShape(28.dp)

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper),
        contentAlignment = Alignment.Center
    ) {
        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            modifier = Modifier.scale(animatedScale)
        ) {
            Box(
                modifier = Modifier
                    .size(180.dp)
                    .offset(x = 6.dp, y = 6.dp)
                    .appShadow(stickerShape, 8.dp, 8.dp, AppColors.Ink)
                    .border(UiDefaults.BorderWidth, AppColors.Ink, stickerShape)
                    .background(modeVisuals.color, stickerShape),
                contentAlignment = Alignment.Center
            ) {
                Text(
                    text = "$seconds",
                    fontSize = 110.sp,
                    fontWeight = FontWeight.ExtraBold,
                    fontFamily = Nunito,
                    color = AppColors.Ink
                )
            }

            Spacer(modifier = Modifier.height(20.dp))

            Text(
                text = stringResource(mode.nameResId),
                style = androidx.compose.material3.MaterialTheme.typography.titleLarge,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.InkSoft,
                modifier = Modifier.padding(horizontal = 24.dp)
            )
        }
    }
}
