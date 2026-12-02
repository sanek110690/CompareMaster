package com.abvsoft.compare.presentation.component

import androidx.activity.compose.BackHandler
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppIconButton
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow
import kotlinx.coroutines.launch

/**
 * Онбординг при первом запуске: 5 страниц с пейджингом.
 * Крестик справа сверху закрывает навсегда (флаг в DataStore, решает вызывающий код).
 *
 * Содержание — про квиз: 4 варианта ответа, 8 режимов, колесо с подсказками,
 * достижения и ранги. Иллюстрации собраны из иконок режимов/подсказок, поэтому
 * в каждом издании (classic / animals / famous) онбординг выглядит по-своему.
 */
@Composable
fun OnboardingOverlay(
    onDismiss: () -> Unit
) {
    val pages = onboardingPages()
    val pagerState = rememberPagerState(pageCount = { pages.size })
    val scope = rememberCoroutineScope()
    val isLastPage = pagerState.currentPage == pages.lastIndex

    BackHandler { onDismiss() }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        Column(modifier = Modifier.fillMaxSize()) {

            // Крестик справа сверху
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(top = 12.dp, end = 16.dp),
                horizontalArrangement = Arrangement.End
            ) {
                AppIconButton(
                    iconRes = R.drawable.ic_cross,
                    contentDescription = stringResource(R.string.onboarding_close),
                    onClick = onDismiss
                )
            }

            // Страницы
            HorizontalPager(
                state = pagerState,
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(1f)
            ) { page ->
                OnboardingPage(page = pages[page])
            }

            // Точки-индикатор
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(bottom = 24.dp),
                horizontalArrangement = Arrangement.Center,
                verticalAlignment = Alignment.CenterVertically
            ) {
                pages.forEachIndexed { index, _ ->
                    val selected = pagerState.currentPage == index
                    val width by animateDpAsState(
                        targetValue = if (selected) 22.dp else 8.dp,
                        label = "dotWidth"
                    )
                    Box(
                        modifier = Modifier
                            .padding(horizontal = 4.dp)
                            .size(width = width, height = 8.dp)
                            .background(
                                color = if (selected) AppColors.AccentPink else AppColors.InkFaint,
                                shape = RoundedCornerShape(4.dp)
                            )
                    )
                }
            }

            // Кнопка «Дальше» / «Начать играть»
            val buttonText = stringResource(
                if (isLastPage) R.string.onboarding_start else R.string.onboarding_next
            )
            AppButton(
                text = buttonText,
                onClick = {
                    if (isLastPage) {
                        onDismiss()
                    } else {
                        scope.launch {
                            pagerState.animateScrollToPage(pagerState.currentPage + 1)
                        }
                    }
                },
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 24.dp),
                backgroundColor = AppColors.AccentYellow,
                minHeight = 56.dp
            )

            Spacer(modifier = Modifier.height(24.dp))
        }
    }
}

/** Иллюстрация страницы: собирается из иконок издания и цветов режимов. */
private sealed interface OnboardingArt {
    data object Logo : OnboardingArt
    data object FourOptions : OnboardingArt
    data object Modes : OnboardingArt
    data object Hints : OnboardingArt
    data object Progress : OnboardingArt
}

private data class OnboardingPageData(
    val art: OnboardingArt,
    val titleRes: Int,
    val textRes: Int
)

@Composable
private fun onboardingPages(): List<OnboardingPageData> = listOf(
    // Логотип издания — свой у каждой темы (logo_home во flavor'ах)
    OnboardingPageData(
        art = OnboardingArt.Logo,
        titleRes = R.string.onboarding_title_1,
        textRes = R.string.onboarding_text_1
    ),
    // Механика: вопрос и четыре варианта, один правильный
    OnboardingPageData(
        art = OnboardingArt.FourOptions,
        titleRes = R.string.onboarding_title_2,
        textRes = R.string.onboarding_text_2
    ),
    // Восемь режимов — сетка иконок издания
    OnboardingPageData(
        art = OnboardingArt.Modes,
        titleRes = R.string.onboarding_title_3,
        textRes = R.string.onboarding_text_3
    ),
    // Колесо и подсказки
    OnboardingPageData(
        art = OnboardingArt.Hints,
        titleRes = R.string.onboarding_title_4,
        textRes = R.string.onboarding_text_4
    ),
    // Достижения, ранги, звёзды
    OnboardingPageData(
        art = OnboardingArt.Progress,
        titleRes = R.string.onboarding_title_5,
        textRes = R.string.onboarding_text_5
    )
)

@Composable
private fun OnboardingPage(page: OnboardingPageData) {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(horizontal = 28.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        OnboardingArtwork(page.art)

        Spacer(modifier = Modifier.height(32.dp))

        Text(
            text = stringResource(page.titleRes),
            fontSize = 24.sp,
            lineHeight = 28.sp,
            fontWeight = FontWeight.ExtraBold,
            fontFamily = Nunito,
            color = AppColors.Ink,
            textAlign = TextAlign.Center
        )

        Spacer(modifier = Modifier.height(14.dp))

        Text(
            text = stringResource(page.textRes),
            fontSize = 15.sp,
            lineHeight = 22.sp,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.InkSoft,
            textAlign = TextAlign.Center
        )
    }
}

@Composable
private fun OnboardingArtwork(art: OnboardingArt) {
    Box(
        modifier = Modifier
            .fillMaxWidth()
            .height(200.dp),
        contentAlignment = Alignment.Center
    ) {
        when (art) {
            // Знак издания без фона — как на главном экране, с акцентным
            // слоем (у animals это лапка-«точка» внизу знака)
            OnboardingArt.Logo -> BrandLogo(size = 170.dp)

            OnboardingArt.FourOptions -> FourOptionsArt()
            OnboardingArt.Modes -> ModeGridArt()
            OnboardingArt.Hints -> HintsArt()
            OnboardingArt.Progress -> ProgressArt()
        }
    }
}

/** Четыре варианта ответа: один подсвечен как правильный. */
@Composable
private fun FourOptionsArt() {
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            OptionChip(label = "A", correct = true)
            OptionChip(label = "B")
        }
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            OptionChip(label = "C")
            OptionChip(label = "D")
        }
    }
}

@Composable
private fun OptionChip(label: String, correct: Boolean = false) {
    val shape = RoundedCornerShape(14.dp)
    Box(
        modifier = Modifier
            .size(width = 104.dp, height = 48.dp)
            .appShadow(shape, 3.dp, 3.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(if (correct) AppColors.Correct else AppColors.Card, shape),
        contentAlignment = Alignment.Center
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            if (correct) {
                Icon(
                    painter = painterResource(R.drawable.ic_check),
                    contentDescription = null,
                    tint = AppColors.Ink,
                    modifier = Modifier.size(16.dp)
                )
                Spacer(modifier = Modifier.width(6.dp))
            }
            Text(
                text = label,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                fontSize = 18.sp,
                color = AppColors.Ink
            )
        }
    }
}

/** Восемь режимов: сетка стикеров в цветах режимов. */
@Composable
private fun ModeGridArt() {
    val modes = listOf(
        R.drawable.ic_mode_classic to AppColors.ModeClassic,
        R.drawable.ic_mode_time to AppColors.ModeTime,
        R.drawable.ic_mode_all_in to AppColors.ModeAllIn,
        R.drawable.ic_mode_journey to AppColors.ModeJourney,
        R.drawable.ic_mode_perfect to AppColors.ModePerfect,
        R.drawable.ic_mode_survival to AppColors.ModeSurvival,
        R.drawable.ic_daily_flame to AppColors.AccentOrange,
        R.drawable.ic_mode_duel to AppColors.ModeDuel
    )
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        modes.chunked(4).forEach { row ->
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                row.forEach { (iconRes, color) ->
                    Sticker(iconRes = iconRes, backgroundColor = color, size = 46.dp, iconSize = 26.dp)
                }
            }
        }
    }
}

/** Колесо с зарядами подсказок: 50/50, заморозка, звонок другу, скип. */
@Composable
private fun HintsArt() {
    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
        Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
            Sticker(
                iconRes = null,
                label = "50/50",
                backgroundColor = AppColors.AccentYellow,
                size = 72.dp
            )
            Sticker(
                iconRes = R.drawable.ic_freeze,
                backgroundColor = AppColors.AccentCyan,
                size = 72.dp,
                iconSize = 34.dp
            )
        }
        Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
            Sticker(
                iconRes = R.drawable.ic_phone,
                backgroundColor = AppColors.AccentPink,
                size = 72.dp,
                iconSize = 34.dp
            )
            Sticker(
                iconRes = R.drawable.ic_skip,
                backgroundColor = AppColors.AccentPurple,
                size = 72.dp,
                iconSize = 34.dp
            )
        }
    }
}

/** Достижения и звёзды Путешествия. */
@Composable
private fun ProgressArt() {
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Sticker(
            iconRes = R.drawable.ic_achievements,
            backgroundColor = AppColors.Gold,
            size = 104.dp,
            iconSize = 56.dp
        )
        Spacer(modifier = Modifier.height(14.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            repeat(3) {
                Icon(
                    painter = painterResource(R.drawable.ic_star_filled),
                    contentDescription = null,
                    tint = AppColors.Gold,
                    modifier = Modifier.size(30.dp)
                )
            }
        }
    }
}

/** Стикер нео-брутализма: обводка, офсет-тень, цветная заливка. */
@Composable
private fun Sticker(
    iconRes: Int?,
    backgroundColor: Color,
    size: Dp,
    iconSize: Dp = 24.dp,
    label: String? = null
) {
    val shape = RoundedCornerShape(size / 5)
    Box(
        modifier = Modifier
            .size(size)
            .appShadow(shape, 4.dp, 4.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(backgroundColor, shape),
        contentAlignment = Alignment.Center
    ) {
        when {
            label != null -> Text(
                text = label,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                fontSize = 15.sp,
                color = AppColors.Ink
            )

            iconRes != null -> Icon(
                painter = painterResource(iconRes),
                contentDescription = null,
                tint = AppColors.Ink,
                modifier = Modifier.size(iconSize)
            )
        }
    }
}
