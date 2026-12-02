package com.abvsoft.compare.presentation.component.ui

import androidx.annotation.DrawableRes
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito

/**
 * Основная кнопка приложения: кислотная заливка, чернильная обводка и офсет-тень.
 * При нажатии «вдавливается» в свою тень. Текст всегда ExtraBold Nunito.
 */
@Composable
fun AppButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    backgroundColor: Color = AppColors.AccentYellow,
    textColor: Color = AppColors.Ink,
    @DrawableRes iconRes: Int? = null,
    iconTint: Color = textColor,
    iconSize: Dp = 24.dp,
    minHeight: Dp = 56.dp,
    cornerRadius: Dp = UiDefaults.SmallCornerRadius,
    shadowOffset: Dp = UiDefaults.ShadowOffset,
    textStyle: TextStyle = MaterialTheme.typography.titleLarge
) {
    val shape = RoundedCornerShape(cornerRadius)
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val pressFraction by animateFloatAsState(
        targetValue = if (pressed && enabled) 1f else 0f,
        animationSpec = tween(durationMillis = 90),
        label = "app_button_press"
    )
    val shift = shadowOffset * pressFraction

    Box(
        modifier = modifier
            .heightIn(min = minHeight)
            .appPressScale(pressFraction)
            .offset(x = shift, y = shift)
            .appShadow(
                shape = shape,
                offsetX = shadowOffset - shift,
                offsetY = shadowOffset - shift,
                color = AppColors.Ink
            )
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(backgroundColor, shape)
            .clip(shape)
            .clickable(
                interactionSource = interactionSource,
                indication = null,
                enabled = enabled,
                role = Role.Button
            ) { onClick() }
            .alpha(if (enabled) 1f else 0.55f)
            .padding(horizontal = 20.dp, vertical = 12.dp),
        contentAlignment = Alignment.Center
    ) {
        Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center
        ) {
            if (iconRes != null) {
                Icon(
                    painter = painterResource(iconRes),
                    contentDescription = null,
                    tint = iconTint,
                    modifier = Modifier.size(iconSize)
                )
                Spacer(modifier = Modifier.width(10.dp))
            }
            Text(
                text = text,
                style = textStyle,
                fontFamily = Nunito,
                fontWeight = if (UiDefaults.SoftDesign) FontWeight.Bold else FontWeight.ExtraBold,
                color = textColor
            )
        }
    }
}

/**
 * Квадратная иконка-кнопка (назад, закрыть и т.п.).
 */
@Composable
fun AppIconButton(
    @DrawableRes iconRes: Int,
    contentDescription: String?,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    enabled: Boolean = true,
    backgroundColor: Color = AppColors.Card,
    iconTint: Color = AppColors.Ink,
    size: Dp = 44.dp,
    cornerRadius: Dp = UiDefaults.SmallCornerRadius
) {
    val shape = RoundedCornerShape(cornerRadius)
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val pressFraction by animateFloatAsState(
        targetValue = if (pressed && enabled) 1f else 0f,
        animationSpec = tween(durationMillis = 90),
        label = "app_icon_press"
    )
    val shift = UiDefaults.ShadowOffset * pressFraction

    Box(
        modifier = modifier
            .size(size)
            .appPressScale(pressFraction)
            .offset(x = shift, y = shift)
            .appShadow(
                shape = shape,
                offsetX = UiDefaults.ShadowOffset - shift,
                offsetY = UiDefaults.ShadowOffset - shift,
                color = AppColors.Ink
            )
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(backgroundColor, shape)
            .clip(shape)
            .clickable(
                interactionSource = interactionSource,
                indication = null,
                enabled = enabled,
                role = Role.Button
            ) { onClick() },
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = contentDescription,
            tint = iconTint,
            modifier = Modifier.size(22.dp)
        )
    }
}

/** Кнопка «Назад» с векторной стрелкой. */
@Composable
fun AppBackButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    contentDescription: String? = null,
    backgroundColor: Color = AppColors.Card
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val pressFraction by animateFloatAsState(
        targetValue = if (pressed) 1f else 0f,
        animationSpec = tween(durationMillis = 90),
        label = "app_back_press"
    )
    val shift = UiDefaults.ShadowOffset * pressFraction
    // Если вызывающий не передал подпись, озвучиваем стандартное «Назад»,
    // чтобы кнопка не была «немой» для TalkBack.
    val resolvedDescription = contentDescription ?: stringResource(R.string.action_back)

    Box(
        modifier = modifier
            .size(44.dp)
            .appPressScale(pressFraction)
            .offset(x = shift, y = shift)
            .appShadow(
                shape = shape,
                offsetX = UiDefaults.ShadowOffset - shift,
                offsetY = UiDefaults.ShadowOffset - shift,
                color = AppColors.Ink
            )
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(backgroundColor, shape)
            .clip(shape)
            .clickable(
                interactionSource = interactionSource,
                indication = null,
                role = Role.Button
            ) { onClick() },
        contentAlignment = Alignment.Center
    ) {
        Icon(
            imageVector = Icons.AutoMirrored.Filled.ArrowBack,
            contentDescription = resolvedDescription,
            tint = AppColors.Ink,
            modifier = Modifier.size(22.dp)
        )
    }
}
