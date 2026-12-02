package com.abvsoft.compare.presentation.component.ui

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito

/**
 * Мелкий бейдж-стикер: цветная плашка с чернильной обводкой
 * и микро-тенью. Текст печатается как задан (строки уже в верхнем регистре).
 */
@Composable
fun AppBadge(
    text: String,
    modifier: Modifier = Modifier,
    backgroundColor: Color = AppColors.AccentPink,
    textColor: Color = AppColors.Ink
) {
    val shape = RoundedCornerShape(8.dp)
    Box(
        modifier = modifier
            .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(backgroundColor, shape)
            .padding(horizontal = 10.dp, vertical = 4.dp)
    ) {
        Text(
            text = text,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            fontSize = 11.sp,
            lineHeight = 13.sp,
            letterSpacing = 0.5.sp,
            color = textColor
        )
    }
}
