package com.abvsoft.compare.presentation.component.ui

import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.selection.toggleable
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.core.theme.AppColors

/**
 * Фирменный переключатель: капсула с чернильной обводкой,
 * квадратный «кубик» с микро-тенью едет между краями.
 */
@Composable
fun AppSwitch(
    checked: Boolean,
    onCheckedChange: (Boolean) -> Unit,
    modifier: Modifier = Modifier
) {
    val trackWidth = 54.dp
    val trackHeight = 30.dp
    val thumbSize = 20.dp
    val edgePadding = 3.dp

    val shape = RoundedCornerShape(50)
    val thumbShape = RoundedCornerShape(6.dp)
    val interactionSource = remember { MutableInteractionSource() }

    val thumbOffset by animateDpAsState(
        targetValue = if (checked) {
            // правый край: ширина трека − кубик − отступы − обе обводки
            trackWidth - thumbSize - edgePadding * 2 - UiDefaults.BorderWidth * 2
        } else {
            0.dp
        },
        animationSpec = tween(durationMillis = 140),
        label = "app_switch_offset"
    )

    Box(
        modifier = modifier
            .size(width = trackWidth, height = trackHeight)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(
                color = if (checked) AppColors.AccentYellow else AppColors.PaperDark,
                shape = shape
            )
            .toggleable(
                value = checked,
                interactionSource = interactionSource,
                indication = null,
                role = Role.Switch,
                onValueChange = onCheckedChange
            )
            .padding(edgePadding),
        contentAlignment = Alignment.CenterStart
    ) {
        Box(
            modifier = Modifier
                .size(thumbSize)
                .offset(x = thumbOffset)
                .appShadow(thumbShape, 2.dp, 2.dp, AppColors.Ink)
                .border(UiDefaults.BorderWidth, AppColors.Ink, thumbShape)
                .background(AppColors.Card, thumbShape)
        )
    }
}
