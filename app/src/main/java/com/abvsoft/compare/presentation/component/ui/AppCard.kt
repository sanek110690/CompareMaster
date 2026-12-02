package com.abvsoft.compare.presentation.component.ui

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.core.theme.AppColors

/**
 * Фирменная карточка: белая заливка, чернильная обводка и плоская офсет-тень.
 * Если задан [onClick] — карточка «вдавливается» в тень при нажатии
 * (контент сдвигается на офсет, тень под ним исчезает).
 */
@Composable
fun AppCard(
    modifier: Modifier = Modifier,
    onClick: (() -> Unit)? = null,
    enabled: Boolean = true,
    backgroundColor: Color = AppColors.Card,
    borderColor: Color = AppColors.Ink,
    shadowColor: Color = AppColors.Ink,
    borderWidth: Dp = UiDefaults.BorderWidth,
    shadowOffset: Dp = UiDefaults.ShadowOffset,
    cornerRadius: Dp = UiDefaults.CornerRadius,
    contentPadding: PaddingValues = PaddingValues(horizontal = 16.dp, vertical = 14.dp),
    content: @Composable () -> Unit
) {
    val shape = RoundedCornerShape(cornerRadius)
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val pressFraction by animateFloatAsState(
        targetValue = if (pressed && onClick != null && enabled) 1f else 0f,
        animationSpec = tween(durationMillis = 90),
        label = "app_card_press"
    )
    val shift = shadowOffset * pressFraction

    Box(
        modifier = modifier
            .appPressScale(pressFraction)
            .offset(x = shift, y = shift)
            .appShadow(
                shape = shape,
                offsetX = shadowOffset - shift,
                offsetY = shadowOffset - shift,
                color = shadowColor
            )
            .border(borderWidth, borderColor, shape)
            .background(backgroundColor, shape)
            .clip(shape)
            .then(
                if (onClick != null) {
                    Modifier.clickable(
                        interactionSource = interactionSource,
                        indication = null,
                        enabled = enabled,
                        role = Role.Button
                    ) { onClick() }
                } else {
                    Modifier
                }
            )
            .alpha(if (enabled || onClick == null) 1f else 0.55f)
            .padding(contentPadding)
    ) {
        content()
    }
}
