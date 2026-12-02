package com.abvsoft.compare.presentation.screen.wheel

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.LocalTextStyle
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.Wheel
import com.abvsoft.compare.domain.model.WheelReward
import com.abvsoft.compare.presentation.component.CelebrationAnimation
import com.abvsoft.compare.presentation.component.LoadingAnimation
import com.abvsoft.compare.presentation.component.ui.AppBackButton
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.AppProgressBar
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow

/** Длительность вращения колеса, мс. */
private const val SPIN_DURATION_MILLIS = 3000

/** Полных оборотов колеса до остановки на выигрышном секторе. */
private const val SPIN_FULL_TURNS = 4

/** Угол одного сектора (8 секторов). */
private const val SECTOR_DEGREES = 45f

/**
 * Колесо фортуны: одна прокрутка в день. Приз выбирает [WheelViewModel]
 * до анимации — колесо лишь показывает выпавший сектор.
 */
@Composable
fun WheelScreen(
    onBackPressed: () -> Unit,
    viewModel: WheelViewModel = hiltViewModel()
) {
    val state by viewModel.state.collectAsState()

    // Угол колеса: крутится один раз за сессию — при появлении приза.
    val rotation = remember { Animatable(0f) }
    var showPrizeCard by remember { mutableStateOf(false) }

    LaunchedEffect(state.reward) {
        val targetIndex = state.sectorIndex
        if (state.reward == null || targetIndex < 0) return@LaunchedEffect

        // Сектор i занимает [i*S, (i+1)*S): его центр должен оказаться
        // под стрелкой сверху (270° в координатах Canvas).
        val targetMod = (270f - SECTOR_DEGREES * (targetIndex + 0.5f)).mod(360f)
        val currentMod = rotation.value.mod(360f)
        val delta = (targetMod - currentMod).mod(360f)

        rotation.animateTo(
            rotation.value + 360f * SPIN_FULL_TURNS + delta,
            tween(durationMillis = SPIN_DURATION_MILLIS, easing = FastOutSlowInEasing)
        )

        showPrizeCard = true
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(WindowInsets.statusBars.asPaddingValues())
                .padding(horizontal = 24.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Spacer(modifier = Modifier.height(16.dp))

            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically
            ) {
                AppBackButton(
                    onClick = {
                        viewModel.playClickSound()
                        onBackPressed()
                    }
                )

                Spacer(modifier = Modifier.width(12.dp))

                Text(
                    text = stringResource(R.string.wheel_title),
                    style = MaterialTheme.typography.titleLarge,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
            }

            Spacer(modifier = Modifier.height(24.dp))

            Text(
                text = stringResource(R.string.wheel_subtitle),
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = AppColors.InkSoft,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(24.dp))

            WheelView(rotation = rotation.value)

            Spacer(modifier = Modifier.height(24.dp))

            ActiveBuffs(
                doubleScoreMinutesLeft = state.doubleScoreMinutesLeft,
                freeFifty = state.freeFifty,
                freeFreeze = state.freeFreeze,
                freeFriend = state.freeFriend,
                freeSkip = state.freeSkip
            )

            Spacer(modifier = Modifier.height(16.dp))

            DailyQuestCard(
                games = state.questGames,
                target = state.questTarget,
                completed = state.questCompleted,
                claimed = state.questClaimed,
                extraSpins = state.extraSpins,
                onClaim = {
                    viewModel.playClickSound()
                    viewModel.claimQuest()
                }
            )

            Spacer(modifier = Modifier.weight(1f))

            AppButton(
                text = if (state.canSpin) {
                    stringResource(R.string.wheel_spin_button)
                } else {
                    stringResource(R.string.wheel_come_back_tomorrow)
                },
                onClick = {
                    viewModel.playClickSound()
                    viewModel.spin()
                },
                enabled = state.canSpin,
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.AccentYellow,
                minHeight = 52.dp
            )

            Spacer(modifier = Modifier.height(32.dp))
        }

        if (state.isLoading) {
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .background(AppColors.Ink.copy(alpha = 0.45f)),
                contentAlignment = Alignment.Center
            ) {
                LoadingAnimation()
            }
        }

        if (showPrizeCard && state.reward != null) {
            PrizeCard(
                reward = state.reward,
                onClaim = onBackPressed
            )
        }
    }
}

/** Колесо: секторы Canvas + подписи повёрнутыми Text + стрелка сверху. */
@Composable
private fun WheelView(rotation: Float) {
    // Палитра читается до Canvas: геттеры AppColors — @Composable.
    val sectorColors = Wheel.rewards.map { (reward, _) -> sectorColor(reward) }
    val separatorColor = AppColors.Ink
    val rimColor = AppColors.Ink
    val hubColor = AppColors.Ink
    val arrowColor = AppColors.Gold
    val arrowBorderColor = AppColors.Ink
    val labelColor = AppColors.Ink

    Box(modifier = Modifier.size(300.dp)) {
        Box(
            modifier = Modifier
                .matchParentSize()
                .rotate(rotation)
        ) {
            Canvas(modifier = Modifier.matchParentSize()) {
                val sweep = 360f / Wheel.rewards.size

                Wheel.rewards.indices.forEach { index ->
                    drawArc(
                        color = sectorColors[index],
                        startAngle = index * sweep,
                        sweepAngle = sweep,
                        useCenter = true
                    )
                }

                // Разделители секторов и чернильный обод.
                val stroke = Stroke(width = 3.dp.toPx())
                Wheel.rewards.indices.forEach { index ->
                    drawArc(
                        color = separatorColor,
                        startAngle = index * sweep,
                        sweepAngle = sweep,
                        useCenter = false,
                        style = stroke
                    )
                }
                drawCircle(
                    color = rimColor,
                    radius = size.minDimension / 2f,
                    style = Stroke(width = 5.dp.toPx())
                )

                // Ступица.
                drawCircle(
                    color = hubColor,
                    radius = 44.dp.toPx(),
                    style = Stroke(width = 28.dp.toPx())
                )
            }

            // Подписи: лежат «по радиусу», верх текста смотрит от центра.
            // Поворот ставит TopCenter над серединой сектора index.
            Wheel.rewards.forEachIndexed { index, (reward, _) ->
                Box(
                    modifier = Modifier
                        .matchParentSize()
                        .rotate(index * SECTOR_DEGREES + 90f + SECTOR_DEGREES / 2)
                ) {
                    Text(
                        text = sectorLabel(reward),
                        fontSize = 13.sp,
                        fontWeight = FontWeight.ExtraBold,
                        fontFamily = Nunito,
                        color = labelColor,
                        textAlign = TextAlign.Center,
                        maxLines = 1,
                        modifier = Modifier
                            .align(Alignment.TopCenter)
                            .padding(top = 26.dp)
                    )
                }
            }
        }

        // Стрелка-указатель над верхней точкой колеса.
        Canvas(
            modifier = Modifier
                .align(Alignment.TopCenter)
                .size(width = 36.dp, height = 26.dp)
        ) {
            val pointer = Path().apply {
                moveTo(size.width / 2f, size.height)
                lineTo(0f, 0f)
                lineTo(size.width, 0f)
                close()
            }
            drawPath(pointer, arrowColor)
            drawPath(
                pointer,
                arrowBorderColor,
                style = Stroke(width = 2.dp.toPx())
            )
        }
    }
}

/** Ежедневный квест: сыграй N партий → дополнительное вращение. */
@Composable
private fun DailyQuestCard(
    games: Int,
    target: Int,
    completed: Boolean,
    claimed: Boolean,
    extraSpins: Int,
    onClaim: () -> Unit
) {
    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(horizontal = 14.dp, vertical = 12.dp)
    ) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text(
                text = stringResource(R.string.quest_daily_title),
                style = MaterialTheme.typography.titleMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink
            )

            Spacer(modifier = Modifier.height(2.dp))

            Text(
                text = stringResource(R.string.quest_play_games, target),
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = AppColors.InkSoft
            )

            Spacer(modifier = Modifier.height(8.dp))

            AppProgressBar(
                progress = if (target <= 0) 1f else games.toFloat() / target,
                modifier = Modifier.fillMaxWidth(),
                fillColor = AppColors.AccentCyan
            )

            Spacer(modifier = Modifier.height(4.dp))

            Text(
                text = "$games / $target",
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink
            )

            when {
                claimed -> {
                    Spacer(modifier = Modifier.height(4.dp))
                    Text(
                        text = stringResource(R.string.quest_reward_claimed),
                        style = MaterialTheme.typography.bodyMedium,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Correct
                    )
                    if (extraSpins > 0) {
                        Text(
                            text = stringResource(R.string.quest_extra_spins, extraSpins),
                            style = MaterialTheme.typography.bodyMedium,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.Bold,
                            color = AppColors.AccentPurple
                        )
                    }
                }

                completed -> {
                    Spacer(modifier = Modifier.height(8.dp))
                    AppButton(
                        text = stringResource(R.string.quest_claim_reward),
                        onClick = onClaim,
                        modifier = Modifier.fillMaxWidth(),
                        backgroundColor = AppColors.AccentCyan,
                        minHeight = 44.dp
                    )
                }
            }
        }
    }
}

/** Активные призы: ×2 очки и заряды бесплатных подсказок. */
@Composable
private fun ActiveBuffs(
    doubleScoreMinutesLeft: Int,
    freeFifty: Int,
    freeFreeze: Int,
    freeFriend: Int,
    freeSkip: Int
) {
    if (doubleScoreMinutesLeft <= 0 &&
        freeFifty <= 0 && freeFreeze <= 0 && freeFriend <= 0 && freeSkip <= 0
    ) {
        return
    }

    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        if (doubleScoreMinutesLeft > 0) {
            Text(
                text = stringResource(
                    R.string.wheel_active_double,
                    doubleScoreMinutesLeft
                ),
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Gold
            )
        }

        // Заряды подсказок — по строке на каждый ненулевой.
        val hintRows = listOf(
            stringResource(R.string.wheel_active_fifty) to freeFifty,
            stringResource(R.string.wheel_active_freeze) to freeFreeze,
            stringResource(R.string.wheel_active_friend) to freeFriend,
            stringResource(R.string.wheel_active_skip) to freeSkip
        ).filter { it.second > 0 }

        hintRows.forEachIndexed { index, (label, count) ->
            Text(
                text = stringResource(R.string.wheel_active_hint_count, label, count),
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.AccentPurple,
                modifier = Modifier.padding(top = if (index == 0) 4.dp else 2.dp)
            )
        }
    }
}

/** Шторка приза: конфетти + карточка с описанием и кнопкой «Забрать». */
@Composable
private fun PrizeCard(
    reward: WheelReward?,
    onClaim: () -> Unit
) {
    if (reward == null) return

    // Цвет читаем до лямбд: геттеры AppColors — @Composable.
    val rewardColor = sectorColor(reward)

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Ink.copy(alpha = 0.55f))
            .clickable(enabled = false) {}
    ) {
        CelebrationAnimation(modifier = Modifier.align(Alignment.Center))

        AppCard(
            modifier = Modifier
                .align(Alignment.Center)
                .padding(horizontal = 32.dp),
            shadowOffset = UiDefaults.ShadowOffset,
            contentPadding = PaddingValues(horizontal = 24.dp, vertical = 28.dp)
        ) {
            Column(
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                Text(
                    text = stringResource(R.string.wheel_won_title),
                    style = MaterialTheme.typography.titleLarge,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )

                Spacer(modifier = Modifier.height(16.dp))

                // Стикер-приз: кислотный квадрат с чернильной обводкой
                val stampShape = RoundedCornerShape(20.dp)
                Box(
                    modifier = Modifier
                        .size(96.dp)
                        .appShadow(stampShape, 4.dp, 4.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(rewardColor, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = sectorLabel(reward),
                        // «Заморозка» не влезает в 96dp в 24sp — кегль по длине.
                        fontSize = when (sectorLabel(reward).length) {
                            in 0..4 -> 24.sp
                            in 5..6 -> 20.sp
                            else -> 15.sp
                        },
                        fontWeight = FontWeight.ExtraBold,
                        fontFamily = Nunito,
                        color = AppColors.Ink,
                        textAlign = TextAlign.Center
                    )
                }

                Spacer(modifier = Modifier.height(12.dp))

                Text(
                    text = prizeDescription(reward),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(24.dp))

                AppButton(
                    text = stringResource(R.string.wheel_claim),
                    onClick = onClaim,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.Gold,
                    minHeight = 48.dp
                )
            }
        }
    }
}

/** Цвет сектора по призу (палитра издания подхватывается автоматически).
 *  internal — мини-иконка колеса в баннере меню использует ту же раскраску. */
@Composable
internal fun sectorColor(reward: WheelReward): Color = when (reward) {
    is WheelReward.PointsBonus -> when (reward.amount) {
        50 -> AppColors.Correct
        100 -> AppColors.AccentPurple
        else -> AppColors.Gold
    }

    WheelReward.DoubleScore -> AppColors.AccentCyan
    WheelReward.FreeFifty -> AppColors.AccentOrange
    WheelReward.FreeFreeze -> AppColors.AccentCyan
    WheelReward.FreeFriend -> AppColors.AccentPink
    WheelReward.FreeSkip -> AppColors.AccentPurple
}

/** Короткая подпись сектора (она же заголовок карточки приза). */
@Composable
private fun sectorLabel(reward: WheelReward): String = when (reward) {
    is WheelReward.PointsBonus -> "+${reward.amount}"
    WheelReward.DoubleScore -> "×2"
    WheelReward.FreeFifty -> stringResource(R.string.wheel_prize_fifty)
    WheelReward.FreeFreeze -> stringResource(R.string.wheel_prize_freeze)
    WheelReward.FreeFriend -> stringResource(R.string.wheel_prize_friend)
    WheelReward.FreeSkip -> stringResource(R.string.wheel_prize_skip)
}

/** Описание приза на карточке выигрыша. */
@Composable
private fun prizeDescription(reward: WheelReward): String = when (reward) {
    is WheelReward.PointsBonus ->
        stringResource(R.string.wheel_won_points, reward.amount)

    WheelReward.DoubleScore -> stringResource(R.string.wheel_won_double)
    WheelReward.FreeFifty -> stringResource(R.string.wheel_won_fifty)
    WheelReward.FreeFreeze -> stringResource(R.string.wheel_won_freeze)
    WheelReward.FreeFriend -> stringResource(R.string.wheel_won_friend)
    WheelReward.FreeSkip -> stringResource(R.string.wheel_won_skip)
}
