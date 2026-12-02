package com.abvsoft.compare.presentation.component

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.domain.score.ScoreCalculator
import java.util.Locale

/**
 * Combo-метр: показывает текущую серию правильных ответов и множитель очков.
 *
 * Появляется со второй серии, «разогревается» по мере роста серии
 * (полоса нагрева) и подпрыгивает при каждом новом ответе.
 * Множитель берётся из [ScoreCalculator.streakMultiplier], поэтому цифра на
 * экране всегда совпадает с тем, что реально начисляется.
 */
@Composable
fun ComboMeter(
    streak: Int,
    modifier: Modifier = Modifier
) {
    val visible = streak >= 2
    if (!visible) return

    val multiplier = ScoreCalculator.streakMultiplier(streak)
    val heat = ((streak - 1) / 9f).coerceIn(0f, 1f)

    val animatedHeat by animateFloatAsState(
        targetValue = heat,
        animationSpec = tween(350),
        label = "combo_heat"
    )

    // Подпрыгивание при каждом новом ответе серии.
    val pop = remember { Animatable(1f) }
    LaunchedEffect(streak) {
        pop.snapTo(1.12f)
        pop.animateTo(
            targetValue = 1f,
            animationSpec = spring(
                dampingRatio = Spring.DampingRatioMediumBouncy,
                stiffness = Spring.StiffnessMediumLow
            )
        )
    }

    AnimatedVisibility(
        visible = visible,
        enter = fadeIn(tween(180)) +
                expandVertically(tween(220)) +
                scaleIn(initialScale = 0.85f, animationSpec = tween(220)),
        exit = fadeOut(tween(150)) + shrinkVertically(tween(180))
    ) {
        val shape = RoundedCornerShape(12.dp)

        Row(
            modifier = modifier
                .scale(pop.value)
                .background(AppColors.AccentOrange, shape)
                .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
                .padding(horizontal = 10.dp, vertical = 6.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Start
        ) {
            Icon(
                painter = painterResource(R.drawable.ic_combo_flame),
                contentDescription = null,
                tint = AppColors.Ink,
                modifier = Modifier.size(16.dp)
            )

            Spacer(modifier = Modifier.width(6.dp))

            Text(
                text = String.format(Locale.US, "×%.1f", multiplier),
                fontSize = 13.sp,
                fontWeight = FontWeight.ExtraBold,
                fontFamily = Nunito,
                color = AppColors.Ink
            )

            Spacer(modifier = Modifier.width(8.dp))

            Text(
                text = stringResource(R.string.combo_streak, streak),
                fontSize = 11.sp,
                fontWeight = FontWeight.ExtraBold,
                fontFamily = Nunito,
                color = AppColors.Ink.copy(alpha = 0.75f)
            )

            Spacer(modifier = Modifier.width(10.dp))

            Box(
                modifier = Modifier
                    .width(44.dp)
                    .height(6.dp)
                    .clip(RoundedCornerShape(3.dp))
                    .background(AppColors.Card)
            ) {
                Box(
                    modifier = Modifier
                        .fillMaxWidth(0.12f + 0.88f * animatedHeat)
                        .fillMaxHeight()
                        .clip(RoundedCornerShape(3.dp))
                        .background(AppColors.Wrong)
                )
            }
        }
    }
}
