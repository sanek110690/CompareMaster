package com.abvsoft.compare.presentation.screen.game

import androidx.annotation.DrawableRes
import android.content.Intent
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.asPaddingValues
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.data.local.database.entity.AnswerHistoryEntity
import com.abvsoft.compare.domain.model.Achievement
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.Rank
import com.abvsoft.compare.domain.model.iconResId
import com.abvsoft.compare.domain.model.titleResId
import com.abvsoft.compare.presentation.component.CelebrationAnimation
import com.abvsoft.compare.presentation.component.ConfettiAnimation
import com.abvsoft.compare.presentation.component.IosBottomSheetOverlay
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow
import com.abvsoft.compare.presentation.component.getModeVisuals

@Composable
fun ResultsScreen(
    score: Int,
    correctAnswers: Int,
    totalQuestions: Int,
    modeNameResId: Int,
    modeId: String,
    newAchievements: List<Achievement> = emptyList(),
    newRank: Rank? = null,
    canDoubleScore: Boolean = false,
    canSecondAttempt: Boolean = false,
    onDoubleScore: () -> Unit,
    onSecondAttempt: () -> Unit = {},
    onPlayAgain: () -> Unit,
    onMenu: () -> Unit,
    playClickSound: () -> Unit
) {
    // Испытание дня и сезонные ивенты: повтора нет, но есть одна
    // бонусная попытка за рекламу.
    val challengeMode = GameMode.fromId(modeId)
    val isChallenge = modeId == GameMode.Daily.id || challengeMode.eventId != null

    val percent = if (totalQuestions > 0) {
        (correctAnswers.toFloat() / totalQuestions * 100).toInt()
    } else 0
    val isPerfect = percent == 100
    val isGreat = percent in 70..99

    var showConfetti by remember { mutableStateOf(isPerfect) }
    var showCelebration by remember { mutableStateOf(isGreat) }
    var showRankUp by remember {
        mutableStateOf(newRank != null)
    }

    var showAchievements by remember {
        mutableStateOf(
            newRank == null && newAchievements.isNotEmpty()
        )
    }

    var rankShown by remember { mutableStateOf(false) }

    // Реагируем на изменения newRank / newAchievements после ×2.
    // remember выше не пересчитывается при обновлении state, поэтому
    // Rank up или достижения, появившиеся после ×2, надо показать вручную.
    LaunchedEffect(newRank, newAchievements) {
        if (newRank != null && !rankShown) {
            rankShown = true
            showRankUp = true
            showAchievements = false
        } else if (newAchievements.isNotEmpty() && !showRankUp && !showAchievements) {
            showAchievements = true
        }
    }
    val modeVisuals = getModeVisuals(modeId)

    // Цвет иконки результата: золото на идеале, циан на «здорово», иначе розовый
    val resultAccent = when {
        isPerfect -> AppColors.Gold
        isGreat -> AppColors.AccentCyan
        else -> AppColors.AccentPink
    }

    // Строки
    val titleText = when {
        isPerfect -> stringResource(R.string.perfect_title)
        isGreat -> stringResource(R.string.great_title)
        else -> stringResource(R.string.game_over_title)
    }
    val scoreLabel = stringResource(R.string.score_label)
    val correctLabel = stringResource(R.string.correct_label)
    val wrongLabel = stringResource(R.string.wrong_label)
    val accuracyLabel = stringResource(R.string.accuracy_label)

    // Шеринг результата
    val context = LocalContext.current
    val shareText = stringResource(
        R.string.share_result_text,
        stringResource(R.string.app_name),
        score,
        correctAnswers,
        totalQuestions,
        percent,
        stringResource(modeNameResId)
    )
    val shareChooserTitle = stringResource(R.string.share_result_chooser)
    val onShare = {
        val sendIntent = Intent(Intent.ACTION_SEND).apply {
            type = "text/plain"
            putExtra(Intent.EXTRA_TEXT, shareText)
        }
        context.startActivity(Intent.createChooser(sendIntent, shareChooserTitle))
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        // Основной контент
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(WindowInsets.statusBars.asPaddingValues())
                .padding(horizontal = 20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Spacer(modifier = Modifier.height(40.dp))

            // Иконка результата — стикер с офсет-тенью
            Box(modifier = Modifier.padding(bottom = 16.dp)) {
                ResultIconBox(iconRes = modeVisuals.iconResId, accent = resultAccent)
            }

            // Заголовок
            Text(
                text = titleText,
                style = MaterialTheme.typography.headlineLarge,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(12.dp))

            // Бейдж режима
            val badgeShape = RoundedCornerShape(20.dp)
            Row(
                modifier = Modifier
                    .appShadow(badgeShape, 2.dp, 2.dp, AppColors.Ink)
                    .border(UiDefaults.BorderWidth, AppColors.Ink, badgeShape)
                    .background(modeVisuals.color, badgeShape)
                    .padding(horizontal = 12.dp, vertical = 6.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Icon(
                    painter = painterResource(modeVisuals.iconResId),
                    contentDescription = null,
                    tint = AppColors.Ink,
                    modifier = Modifier.size(16.dp)
                )
                Spacer(modifier = Modifier.width(6.dp))
                Text(
                    text = stringResource(modeNameResId),
                    fontSize = 12.sp,
                    fontWeight = FontWeight.ExtraBold,
                    fontFamily = Nunito,
                    color = AppColors.Ink
                )
            }

            Spacer(modifier = Modifier.height(28.dp))

            ScoreCard(
                score = score,
                correctAnswers = correctAnswers,
                totalQuestions = totalQuestions,
                percent = percent,
                scoreLabel = scoreLabel,
                correctLabel = correctLabel,
                wrongLabel = wrongLabel,
                accuracyLabel = accuracyLabel
            )

            Spacer(modifier = Modifier.height(16.dp))

            AppButton(
                text = stringResource(R.string.share_result_button),
                onClick = { playClickSound(); onShare() },
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.AccentCyan,
                iconRes = R.drawable.ic_share,
                minHeight = 48.dp
            )

            Spacer(modifier = Modifier.weight(1f))

            if (canDoubleScore && score > 0) {
                AppButton(
                    text = stringResource(R.string.double_score_with_ad),
                    onClick = {
                        playClickSound()
                        onDoubleScore()
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentPink,
                    iconRes = R.drawable.ic_ad_reward,
                    minHeight = 50.dp
                )

                Spacer(Modifier.height(12.dp))
            }

            // Испытание дня и сезонные ивенты — попытка одна, повтор —
            // за просмотр рекламы (пока бонусная не израсходована).
            if (isChallenge && canSecondAttempt) {
                AppButton(
                    text = stringResource(R.string.second_attempt_button),
                    onClick = { playClickSound(); onSecondAttempt() },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentPink,
                    iconRes = R.drawable.ic_ad_reward,
                    minHeight = 50.dp
                )

                Spacer(Modifier.height(12.dp))
            }

            // У дня/ивента обычной кнопки «Заново» нет — только «В меню».
            if (!isChallenge) {
                AppButton(
                    text = stringResource(R.string.play_again),
                    onClick = { playClickSound(); onPlayAgain() },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentYellow,
                    iconRes = R.drawable.ic_refresh,
                    minHeight = 50.dp
                )

                Spacer(Modifier.height(12.dp))
            }

            AppButton(
                text = stringResource(R.string.back_to_menu),
                onClick = { playClickSound(); onMenu() },
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.PaperDark,
                iconRes = R.drawable.ic_home,
                minHeight = 50.dp
            )

            Spacer(modifier = Modifier.height(28.dp))
        }

        // Анимации — поверх контента, но не участвуют в layout Column
        if (showConfetti) {
            Box(
                modifier = Modifier.fillMaxSize(),
                contentAlignment = Alignment.Center
            ) {
                ConfettiAnimation(
                    modifier = Modifier.fillMaxSize(),
                    onAnimationEnd = { showConfetti = false }
                )
            }
        }

        if (showCelebration) {
            Box(
                modifier = Modifier.fillMaxSize(),
                contentAlignment = Alignment.Center
            ) {
                CelebrationAnimation(
                    modifier = Modifier.fillMaxWidth(),
                    onAnimationEnd = { showCelebration = false }
                )
            }
        }

        if (showRankUp && newRank != null) {
            val infiniteTransition = rememberInfiniteTransition(
                label = "rank_up_animation"
            )

            val iconOffset by infiniteTransition.animateFloat(
                initialValue = 0f,
                targetValue = -6f,
                animationSpec = infiniteRepeatable(
                    animation = tween(
                        durationMillis = 1200,
                        easing = FastOutSlowInEasing
                    ),
                    repeatMode = RepeatMode.Reverse
                ),
                label = "rank_up_icon_offset"
            )

            IosBottomSheetOverlay(
                visible = true,
                onDismissRequest = {
                    playClickSound()
                    showRankUp = false

                    if (newAchievements.isNotEmpty()) {
                        showAchievements = true
                    }
                }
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
                        Image(
                            painter = painterResource(newRank.iconResId()),
                            contentDescription = stringResource(
                                newRank.titleResId()
                            ),
                            modifier = Modifier
                                .size(120.dp)
                                .offset(y = iconOffset.dp)
                        )

                        Spacer(modifier = Modifier.height(12.dp))

                        Text(
                            text = stringResource(R.string.rank_up_title),
                            style = MaterialTheme.typography.headlineSmall,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.Ink,
                            textAlign = TextAlign.Center
                        )

                        Spacer(modifier = Modifier.height(6.dp))

                        Text(
                            text = stringResource(newRank.titleResId()).uppercase(),
                            style = MaterialTheme.typography.headlineMedium,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.AccentPurple,
                            textAlign = TextAlign.Center
                        )

                        Spacer(modifier = Modifier.height(8.dp))

                        Text(
                            text = stringResource(
                                R.string.rank_up_description,
                                stringResource(newRank.titleResId())
                            ),
                            style = MaterialTheme.typography.bodyMedium,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.Bold,
                            color = AppColors.InkSoft,
                            textAlign = TextAlign.Center
                        )

                        Spacer(modifier = Modifier.height(20.dp))

                        AppButton(
                            text = stringResource(R.string.continue_button),
                            onClick = {
                                playClickSound()

                                showRankUp = false

                                if (newAchievements.isNotEmpty()) {
                                    showAchievements = true
                                }
                            },
                            modifier = Modifier.fillMaxWidth(),
                            backgroundColor = AppColors.AccentPurple,
                            minHeight = 50.dp
                        )
                    }
                }
            }
        }

        // Диалог с достижениями — самый верхний слой
        IosBottomSheetOverlay(
            visible = showAchievements,
            onDismissRequest = {
                playClickSound()
                showAchievements = false
            },
            useDialog = true
        ) {
            AppCard(
                modifier = Modifier.fillMaxWidth(),
                contentPadding = PaddingValues(20.dp)
            ) {
                Column(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    // Штамп «новое достижение»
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
                            painter = painterResource(R.drawable.ic_achievements),
                            contentDescription = null,
                            tint = AppColors.Ink,
                            modifier = Modifier.size(30.dp)
                        )
                    }

                    Spacer(modifier = Modifier.height(10.dp))

                    Text(
                        text = stringResource(R.string.new_achievements_title),
                        style = MaterialTheme.typography.headlineSmall,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Ink,
                        textAlign = TextAlign.Center
                    )

                    Spacer(modifier = Modifier.height(16.dp))

                    newAchievements.forEach { achievement ->
                        Row(
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(vertical = 8.dp),
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            AchievementRowIcon(iconRes = achievement.iconResId)

                            Spacer(modifier = Modifier.width(12.dp))

                            Column {
                                Text(
                                    text = stringResource(achievement.titleResId),
                                    style = MaterialTheme.typography.titleSmall,
                                    fontFamily = Nunito,
                                    fontWeight = FontWeight.ExtraBold,
                                    color = AppColors.Ink
                                )
                                Text(
                                    text = stringResource(achievement.descriptionResId),
                                    style = MaterialTheme.typography.bodySmall,
                                    fontFamily = Nunito,
                                    fontWeight = FontWeight.Bold,
                                    color = AppColors.InkSoft
                                )
                            }
                        }
                    }

                    Spacer(modifier = Modifier.height(20.dp))

                    AppButton(
                        text = stringResource(R.string.continue_button),
                        onClick = {
                            playClickSound()
                            showAchievements = false
                        },
                        modifier = Modifier.fillMaxWidth(),
                        backgroundColor = AppColors.Gold,
                        minHeight = 50.dp
                    )
                }
            }
        }
    }
}

/** Стикер-иконка результата на экране итогов. */
@Composable
private fun ResultIconBox(
    @DrawableRes iconRes: Int,
    accent: Color
) {
    val shape = RoundedCornerShape(24.dp)
    Box(
        modifier = Modifier
            .size(88.dp)
            .appShadow(shape, 5.dp, 5.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(accent, shape),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = AppColors.Ink,
            modifier = Modifier.size(44.dp)
        )
    }
}

/** Маленький стикер-иконка достижения в шторке. */
@Composable
private fun AchievementRowIcon(@DrawableRes iconRes: Int) {
    val shape = RoundedCornerShape(10.dp)
    Box(
        modifier = Modifier
            .size(44.dp)
            .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(AppColors.PaperDark, shape),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = AppColors.Gold,
            modifier = Modifier.size(24.dp)
        )
    }
}

/**
 * Карточка со счётом: очки крупно и три колонки — верно / неверно / точность.
 */
@Composable
private fun ScoreCard(
    score: Int,
    correctAnswers: Int,
    totalQuestions: Int,
    percent: Int,
    scoreLabel: String,
    correctLabel: String,
    wrongLabel: String,
    accuracyLabel: String
) {
    val accuracyColor = when {
        percent >= 80 -> AppColors.Correct
        percent >= 50 -> AppColors.AccentOrange
        else -> AppColors.Wrong
    }

    AppCard(
        modifier = Modifier.fillMaxWidth(),
        shadowOffset = UiDefaults.ShadowOffset,
        contentPadding = PaddingValues(24.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text(
                text = scoreLabel,
                fontSize = 14.sp,
                fontWeight = FontWeight.ExtraBold,
                fontFamily = Nunito,
                color = AppColors.InkSoft,
                letterSpacing = 1.sp
            )

            Spacer(modifier = Modifier.height(4.dp))

            Text(
                text = "$score",
                fontSize = 56.sp,
                fontWeight = FontWeight.ExtraBold,
                fontFamily = Nunito,
                color = AppColors.Ink,
                lineHeight = 60.sp
            )

            Spacer(modifier = Modifier.height(20.dp))

            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceEvenly
            ) {
                StatColumn(
                    iconRes = R.drawable.ic_check,
                    value = "$correctAnswers",
                    label = correctLabel,
                    valueColor = AppColors.Correct
                )

                StatColumn(
                    iconRes = R.drawable.ic_cross,
                    value = "${totalQuestions - correctAnswers}",
                    label = wrongLabel,
                    valueColor = AppColors.Wrong
                )

                StatColumn(
                    iconRes = R.drawable.ic_target,
                    value = "$percent%",
                    label = accuracyLabel,
                    valueColor = accuracyColor
                )
            }
        }
    }
}

@Composable
private fun StatColumn(
    @DrawableRes iconRes: Int,
    value: String,
    label: String,
    valueColor: Color
) {
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = valueColor,
            modifier = Modifier.size(24.dp)
        )
        Spacer(modifier = Modifier.height(4.dp))
        Text(
            text = value,
            fontSize = 20.sp,
            fontWeight = FontWeight.ExtraBold,
            fontFamily = Nunito,
            color = AppColors.Ink
        )
        Spacer(modifier = Modifier.height(2.dp))
        Text(
            text = label,
            fontSize = 12.sp,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.InkSoft
        )
    }
}
