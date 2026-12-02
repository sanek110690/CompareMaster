package com.abvsoft.compare.presentation.component

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * Шторка с результатом прохождения уровня Journey.
 *
 * @param levelNumber номер уровня
 * @param stars полученные звёзды (0..3)
 * @param correctAnswers сколько правильных
 * @param totalQuestions всего вопросов
 * @param requiredCorrect минимум для прохождения
 * @param visible показывать ли
 * @param onPlayAgain переиграть уровень
 * @param onBackToMap вернуться к карте
 * @param playClickSound звук клика
 */
@Composable
fun JourneyResultSheet(
    levelNumber: Int,
    stars: Int,
    correctAnswers: Int,
    totalQuestions: Int,
    requiredCorrect: Int,
    visible: Boolean,
    onPlayAgain: () -> Unit,
    onBackToMap: () -> Unit,
    playClickSound: () -> Unit
) {
    val isPassed = stars > 0
    val resultColor = if (isPassed) AppColors.Correct else AppColors.Wrong

    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = { /* нельзя закрыть мимо */ },
        dismissOnClickOutside = false,
        dismissOnBackPress = false
    ,
        useDialog = true) {
        AppCard(
            modifier = Modifier.fillMaxWidth(),
            contentPadding = PaddingValues(16.dp)
        ) {
            Column(
                modifier = Modifier.fillMaxWidth(),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                // Штамп результата
                val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(resultColor, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        painter = painterResource(
                            if (isPassed) R.drawable.ic_achievement_perfect_score
                            else R.drawable.ic_cross
                        ),
                        contentDescription = null,
                        tint = AppColors.Ink,
                        modifier = Modifier.size(32.dp)
                    )
                }

                Spacer(modifier = Modifier.height(10.dp))

                // Заголовок
                Text(
                    text = if (isPassed) {
                        stringResource(R.string.journey_level_passed)
                    } else {
                        stringResource(R.string.journey_level_failed)
                    },
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(4.dp))

                // Номер уровня
                Text(
                    text = stringResource(R.string.journey_level, levelNumber),
                    fontSize = 14.sp,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(16.dp))

                // Звёзды
                Row(
                    horizontalArrangement = Arrangement.Center,
                    verticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier.fillMaxWidth()
                ) {
                    repeat(3) { index ->
                        Icon(
                            painter = painterResource(
                                if (index < stars) R.drawable.ic_star_filled
                                else R.drawable.ic_star_empty
                            ),
                            contentDescription = null,
                            tint = if (index < stars) {
                                AppColors.Gold
                            } else {
                                AppColors.InkFaint.copy(alpha = 0.5f)
                            },
                            modifier = Modifier
                                .size(40.dp)
                                .padding(horizontal = 4.dp)
                        )
                    }
                }

                Spacer(modifier = Modifier.height(16.dp))

                // Статистика
                Text(
                    text = stringResource(
                        R.string.journey_result_stats,
                        correctAnswers,
                        totalQuestions,
                        requiredCorrect
                    ),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(20.dp))

                // Кнопка "Играть снова"
                AppButton(
                    text = stringResource(R.string.play_again),
                    onClick = {
                        playClickSound()
                        onPlayAgain()
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentYellow,
                    iconRes = R.drawable.ic_refresh,
                    minHeight = 50.dp
                )

                Spacer(modifier = Modifier.height(12.dp))

                // Кнопка "К карте"
                AppButton(
                    text = stringResource(R.string.journey_back_to_map),
                    onClick = {
                        playClickSound()
                        onBackToMap()
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.PaperDark,
                    iconRes = R.drawable.ic_mode_journey,
                    minHeight = 50.dp
                )
            }
        }
    }
}
