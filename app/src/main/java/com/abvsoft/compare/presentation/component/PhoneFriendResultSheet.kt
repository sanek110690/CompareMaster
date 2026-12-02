package com.abvsoft.compare.presentation.component

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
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
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringArrayResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow
import com.abvsoft.compare.presentation.screen.game.PhoneFriendAdvice

/**
 * Результат звонка другу: показывает, кто звонил и что посоветовал.
 * Не закрывается кликом мимо — только кнопкой.
 */
@Composable
fun PhoneFriendResultSheet(
    visible: Boolean,
    advice: PhoneFriendAdvice,
    onDismiss: () -> Unit
) {
    // Имя друга — из ресурсов (локализовано). Выбирается один раз на совет
    // (remember по advice), чтобы оба места показа видели одно и то же имя.
    val friendNames = stringArrayResource(R.array.friend_names)
    val friendName = remember(advice) { friendNames.random() }

    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = onDismiss,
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
                // Штамп «друг»
                val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(AppColors.AccentPurple, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        painter = painterResource(R.drawable.ic_phone),
                        contentDescription = null,
                        tint = AppColors.Ink,
                        modifier = Modifier.size(30.dp)
                    )
                }

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.phone_friend_calling_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(8.dp))

                // Имя друга
                Text(
                    text = friendName,
                    style = MaterialTheme.typography.titleMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(16.dp))

                // Пузырь с советом: бумажный фон (Paper) — чёткий контраст.
                val bubbleShape = RoundedCornerShape(16.dp, 16.dp, 16.dp, 4.dp)
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .appShadow(
                            shape = bubbleShape,
                            offsetX = 3.dp,
                            offsetY = 3.dp,
                            color = AppColors.Ink
                        )
                        .border(UiDefaults.BorderWidth, AppColors.Ink, bubbleShape)
                        .background(AppColors.Paper, bubbleShape)
                        .padding(16.dp)
                ) {
                    Column {
                        Text(
                            text = friendName,
                            fontSize = 12.sp,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.Bold,
                            color = AppColors.Ink.copy(alpha = 0.5f)
                        )
                        Spacer(modifier = Modifier.height(4.dp))
                        Text(
                            text = stringResource(
                                R.string.phone_friend_advice_text,
                                "${advice.suggestedLetter})",
                                confidenceText(advice.confidence)
                            ),
                            style = MaterialTheme.typography.bodyLarge,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.Ink
                        )
                    }
                }

                Spacer(modifier = Modifier.height(20.dp))

                AppButton(
                    text = stringResource(R.string.phone_friend_dismiss),
                    onClick = onDismiss,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentPurple,
                    minHeight = 50.dp
                )
            }
        }
    }
}

@Composable
private fun confidenceText(confidence: Float): String {
    return when {
        confidence >= 0.9f -> stringResource(R.string.friend_confidence_sure)
        confidence >= 0.75f -> stringResource(R.string.friend_confidence_likely)
        confidence >= 0.5f -> stringResource(R.string.friend_confidence_maybe)
        else -> stringResource(R.string.friend_confidence_unsure)
    }
}
