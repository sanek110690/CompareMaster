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
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.Lock
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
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

@Composable
fun AdsConsentDialog(
    visible: Boolean,
    showPrivacyPolicy: Boolean,
    onConsent: (Boolean) -> Unit,
    onOpenPrivacyPolicy: () -> Unit
) {
    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = {
            // Consent обязателен:
            // пользователь должен выбрать Allow или Decline.
        },
        dismissOnClickOutside = false,
        dismissOnBackPress = false
    ,
        useDialog = true) {
        // Текст согласия длинный: прокрутку даёт сама шторка
        // (contentScrollable = true по умолчанию). Свой verticalScroll
        // здесь нельзя — вложенный скролл получает бесконечную высоту
        // и роняет измерение (IllegalStateException).
        AppCard(
            modifier = Modifier.fillMaxWidth(),
            contentPadding = PaddingValues(16.dp)
        ) {
            Column(
                modifier = Modifier.fillMaxWidth(),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                // Штамп «приватность»
                val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(AppColors.AccentCyan, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        imageVector = Icons.Outlined.Lock,
                        contentDescription = null,
                        tint = AppColors.Ink,
                        modifier = Modifier.size(28.dp)
                    )
                }

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.ads_consent_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(12.dp))

                Text(
                    text = stringResource(R.string.ads_consent_message),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(24.dp))

                AppButton(
                    text = stringResource(R.string.ads_consent_allow),
                    onClick = { onConsent(true) },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentCyan,
                    minHeight = 52.dp
                )

                Spacer(modifier = Modifier.height(10.dp))

                AppButton(
                    text = stringResource(R.string.ads_consent_decline),
                    onClick = { onConsent(false) },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.PaperDark,
                    minHeight = 52.dp
                )

                if (showPrivacyPolicy) {
                    Spacer(modifier = Modifier.height(4.dp))

                    TextButton(
                        onClick = onOpenPrivacyPolicy,
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(44.dp)
                    ) {
                        Text(
                            text = stringResource(R.string.ads_consent_privacy_policy),
                            fontSize = 14.sp,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.InkSoft
                        )
                    }
                }
            }
        }
    }
}
