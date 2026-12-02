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
import androidx.compose.material3.TextButton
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
 * Диалог оценки приложения в стиле iOS bottom sheet.
 */
@Composable
fun RatingDialog(
    visible: Boolean,
    onRate: () -> Unit,
    onRemind: () -> Unit,
    onNeverShow: () -> Unit
) {
    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = onRemind,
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
                // Штамп «оценка» — звезда
                val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(AppColors.Gold, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        painter = painterResource(R.drawable.ic_star_filled),
                        contentDescription = null,
                        tint = AppColors.Ink,
                        modifier = Modifier.size(30.dp)
                    )
                }

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.rating_dialog_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(12.dp))

                Text(
                    text = stringResource(R.string.rating_dialog_message),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(24.dp))

                // Кнопка "Оценить"
                AppButton(
                    text = stringResource(R.string.rating_dialog_rate),
                    onClick = onRate,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.Correct,
                    minHeight = 50.dp
                )

                Spacer(modifier = Modifier.height(12.dp))

                // Кнопка "Напомнить позже"
                AppButton(
                    text = stringResource(R.string.rating_dialog_remind),
                    onClick = onRemind,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.PaperDark,
                    minHeight = 50.dp
                )

                Spacer(modifier = Modifier.height(4.dp))

                // Кнопка "Больше не показывать"
                TextButton(
                    onClick = onNeverShow,
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(44.dp)
                ) {
                    Text(
                        text = stringResource(R.string.rating_dialog_never),
                        fontFamily = Nunito,
                        fontWeight = FontWeight.Bold,
                        color = AppColors.InkSoft
                    )
                }
            }
        }
    }
}
