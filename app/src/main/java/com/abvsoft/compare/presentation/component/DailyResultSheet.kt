package com.abvsoft.compare.presentation.component

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard

/**
 * «Итог дня»: результат последнего завершённого Испытания дня —
 * серия, очки и верные ответы. Открывается тапом по пройденной карточке
 * на экране режимов.
 */
@Composable
fun DailyResultSheet(
    visible: Boolean,
    streak: Int,
    score: Int,
    correct: Int,
    total: Int,
    onDismiss: () -> Unit
) {
    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = onDismiss
    ,
        useDialog = true) {
        AppCard(
            modifier = Modifier.fillMaxWidth(),
            contentPadding = PaddingValues(20.dp)
        ) {
            Column(
                modifier = Modifier.fillMaxWidth(),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                // Серия дней: огонёк + число.
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(
                        painter = painterResource(R.drawable.ic_daily_flame),
                        contentDescription = stringResource(R.string.daily_sheet_streak),
                        tint = AppColors.AccentOrange,
                        modifier = Modifier.size(44.dp)
                    )
                    Spacer(modifier = Modifier.width(10.dp))
                    Text(
                        text = streak.toString(),
                        style = MaterialTheme.typography.displaySmall,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Ink
                    )
                }

                Spacer(modifier = Modifier.height(8.dp))

                Text(
                    text = stringResource(R.string.daily_sheet_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    modifier = Modifier.padding(bottom = 16.dp)
                )

                // Результат: очки и верные ответы рядом.
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    Column(
                        modifier = Modifier.weight(1f),
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Text(
                            text = score.toString(),
                            style = MaterialTheme.typography.headlineMedium,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.AccentPurple
                        )
                        Text(
                            text = stringResource(R.string.daily_sheet_score),
                            style = MaterialTheme.typography.bodySmall,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.Bold,
                            color = AppColors.InkSoft
                        )
                    }

                    Column(
                        modifier = Modifier.weight(1f),
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Text(
                            text = stringResource(
                                R.string.daily_sheet_correct_value,
                                correct,
                                total
                            ),
                            style = MaterialTheme.typography.headlineMedium,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.Correct
                        )
                        Text(
                            text = stringResource(R.string.daily_sheet_correct),
                            style = MaterialTheme.typography.bodySmall,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.Bold,
                            color = AppColors.InkSoft
                        )
                    }
                }

                Spacer(modifier = Modifier.height(16.dp))

                Text(
                    text = stringResource(R.string.daily_sheet_tomorrow),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft
                )

                Spacer(modifier = Modifier.height(24.dp))

                AppButton(
                    text = stringResource(R.string.continue_button),
                    onClick = onDismiss,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentYellow
                )
            }
        }
    }
}
