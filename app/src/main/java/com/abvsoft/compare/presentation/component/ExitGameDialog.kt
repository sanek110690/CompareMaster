package com.abvsoft.compare.presentation.component

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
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
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * Диалог подтверждения выхода из игры.
 * Используется в GameScreen и JourneyGameContent.
 *
 * @param visible показывать ли диалог
 * @param onDismissRequest закрытие (клик мимо)
 * @param onConfirmExit подтверждение выхода (нажата "Выйти")
 * @param onContinue продолжение игры (нажата "Продолжить")
 * @param playClickSound звук клика
 */
@Composable
fun ExitGameDialog(
    visible: Boolean,
    onDismissRequest: () -> Unit,
    onConfirmExit: () -> Unit,
    onContinue: () -> Unit,
    playClickSound: () -> Unit
) {
    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = {
            onDismissRequest()
        }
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
                // Штамп «выход»
                val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(AppColors.Wrong, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        painter = painterResource(R.drawable.ic_exit),
                        contentDescription = null,
                        tint = AppColors.Ink,
                        modifier = Modifier.size(30.dp)
                    )
                }

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.exit_game_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.exit_game_message),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(20.dp))

                AppButton(
                    text = stringResource(R.string.exit),
                    onClick = {
                        playClickSound()
                        onConfirmExit()
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.Wrong,
                    iconRes = R.drawable.ic_exit,
                    minHeight = 50.dp
                )

                Spacer(modifier = Modifier.height(12.dp))

                AppButton(
                    text = stringResource(R.string.continue_game),
                    onClick = {
                        playClickSound()
                        onContinue()
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.PaperDark,
                    minHeight = 50.dp
                )
            }
        }
    }
}
