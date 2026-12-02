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
 * Шторка «подсказка 50/50 за рекламу»: игрок тапнул чип — предлагаем
 * посмотреть rewarded. В отличие от SkipWithAdSheet закрывается кликом
 * мимо и Назад: партия (таймер) продолжается, подсказка необязательна.
 */
@Composable
fun HintWithAdSheet(
    visible: Boolean,
    onDismiss: () -> Unit,
    onWatchAd: () -> Unit
) {
    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = onDismiss,
        dismissOnClickOutside = true,
        dismissOnBackPress = true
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
                // Штамп-иконка
                val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(AppColors.AccentYellow, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        painter = painterResource(R.drawable.ic_ad_reward),
                        contentDescription = null,
                        tint = AppColors.Ink,
                        modifier = Modifier.size(30.dp)
                    )
                }

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.hint_ad_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.hint_ad_description),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(20.dp))

                AppButton(
                    text = stringResource(R.string.watch_ad_for_hint),
                    onClick = onWatchAd,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentYellow,
                    iconRes = R.drawable.ic_play,
                    minHeight = 50.dp
                )

                Spacer(modifier = Modifier.height(12.dp))

                AppButton(
                    text = stringResource(R.string.cancel_button),
                    onClick = onDismiss,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.PaperDark,
                    minHeight = 50.dp
                )
            }
        }
    }
}
