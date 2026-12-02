package com.abvsoft.compare.presentation.component.ui

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito

/**
 * Кнопка варианта ответа: белый стикер с кислотным квадратом-буквой A–D
 * и чернильной обводкой. Используется в игре и в Путешествии.
 * Подсветка верного/неверного не нужна: ответ сразу открывает шторку
 * фидбека, мгновенный отклик дают вспышка и шейк экрана.
 */
@Composable
fun AppAnswerButton(
    text: String,
    letter: String,
    accent: Color,
    enabled: Boolean,
    modifier: Modifier = Modifier,
    onClick: () -> Unit
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    val letterShape = RoundedCornerShape(8.dp)
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val pressFraction by animateFloatAsState(
        targetValue = if (pressed && enabled) 1f else 0f,
        animationSpec = tween(durationMillis = 90),
        label = "app_answer_press"
    )
    val shift = UiDefaults.ShadowOffset * pressFraction

    Row(
        modifier = modifier
            .appPressScale(pressFraction)
            .offset(x = shift, y = shift)
            .appShadow(
                shape = shape,
                offsetX = UiDefaults.ShadowOffset - shift,
                offsetY = UiDefaults.ShadowOffset - shift,
                color = AppColors.Ink
            )
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(AppColors.Card, shape)
            .clip(shape)
            .clickable(
                interactionSource = interactionSource,
                indication = null,
                enabled = enabled,
                role = Role.Button
            ) { onClick() }
            .padding(horizontal = 10.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Box(
            modifier = Modifier
                .size(30.dp)
                .border(UiDefaults.BorderWidth, AppColors.Ink, letterShape)
                .background(accent, letterShape),
            contentAlignment = Alignment.Center
        ) {
            Text(
                text = letter,
                fontSize = 14.sp,
                fontWeight = if (UiDefaults.SoftDesign) FontWeight.Bold else FontWeight.ExtraBold,
                fontFamily = Nunito,
                color = AppColors.Ink
            )
        }

        Spacer(modifier = Modifier.width(10.dp))

        Text(
            text = text,
            fontSize = 14.sp,
            lineHeight = 17.sp,
            fontWeight = if (UiDefaults.SoftDesign) FontWeight.Bold else FontWeight.ExtraBold,
            fontFamily = Nunito,
            color = AppColors.Ink,
            // maxLines = 4 — чтобы длинные ответы не убегали за край кнопки.
            maxLines = 4,
            overflow = TextOverflow.Ellipsis,
        )
    }
}
