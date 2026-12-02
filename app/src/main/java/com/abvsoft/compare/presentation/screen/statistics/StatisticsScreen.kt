package com.abvsoft.compare.presentation.screen.statistics

import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.colorResource
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.JourneyStatistics
import com.abvsoft.compare.domain.model.ModeStatistics
import com.abvsoft.compare.domain.model.OverallStatistics
import com.abvsoft.compare.domain.model.RankProgress
import com.abvsoft.compare.domain.model.RecentGame
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.domain.model.iconResId
import com.abvsoft.compare.domain.model.titleResId
import com.abvsoft.compare.presentation.component.EditionBadge
import com.abvsoft.compare.presentation.component.LoadingAnimation
import com.abvsoft.compare.presentation.component.ui.AppBadge
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.AppProgressBar
import com.abvsoft.compare.presentation.component.ui.appShadow
import com.abvsoft.compare.presentation.component.getModeVisuals
import java.text.NumberFormat
import java.util.Locale

/**
 * Статистика — корневой таб. Ранг, общие показатели, Journey,
 * разбивка по режимам и последние игры — карточки на бумаге.
 */
@Composable
fun StatisticsScreen(
    viewModel: StatisticsViewModel = hiltViewModel()
) {
    val state by viewModel.state.collectAsStateWithLifecycle()

    // Перезагружаем статистику при каждом появлении экрана (возврат из игры, переключение таба).
    val lifecycleOwner = LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_RESUME) {
                viewModel.loadStatistics()
            }
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        when (val currentState = state) {
            is StatisticsState.Loading -> {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center
                ) {
                    LoadingAnimation()
                }
            }

            is StatisticsState.Content -> {
                StatisticsContent(currentState)
            }

            is StatisticsState.Error -> {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = stringResource(R.string.statistics_error),
                        style = MaterialTheme.typography.titleMedium,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.Bold,
                        color = AppColors.Wrong
                    )
                }
            }
        }
    }
}

@Composable
private fun StatisticsContent(state: StatisticsState.Content) {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(horizontal = 20.dp)
    ) {
        Text(
            text = stringResource(R.string.statistics_title),
            style = MaterialTheme.typography.headlineLarge,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            color = AppColors.Ink,
            modifier = Modifier.padding(top = 24.dp, bottom = 8.dp)
        )

        // Пилюля издания с анимацией парения — как на главной.
        EditionBadge(
            text = stringResource(R.string.edition_badge),
            modifier = Modifier.align(Alignment.CenterHorizontally).padding(bottom = 16.dp)
        )

        LazyColumn(
            modifier = Modifier.weight(1f),
            verticalArrangement = Arrangement.spacedBy(12.dp),
            contentPadding = PaddingValues(bottom = 24.dp)
        ) {
            item {
                RankCard(rankProgress = state.rankProgress)
            }

            state.overall?.let { overall ->
                item {
                    StatsGrid(overall = overall)
                }
            }

            state.journeyStats?.let { journey ->
                if (journey.levelsCompleted > 0) {
                    item {
                        JourneyStatsCard(stats = journey)
                    }
                }
            }

            if (state.eventStats.isNotEmpty()) {
                item {
                    SectionTitle(stringResource(R.string.statistics_events))
                }
                items(SeasonalEvent.entries.filter { it.id in state.eventStats }) { event ->
                    val data = state.eventStats[event.id] ?: return@items
                    EventStatCard(event = event, data = data)
                }
            }

            if (state.modeStats.isNotEmpty()) {
                item {
                    SectionTitle(stringResource(R.string.statistics_by_mode))
                }
                items(state.modeStats) { modeStat ->
                    ModeStatCard(modeStat = modeStat)
                }
            }

            if (state.recentGames.isNotEmpty()) {
                item {
                    SectionTitle(stringResource(R.string.recent_games))
                }
                items(state.recentGames) { game ->
                    RecentGameCard(recentGame = game)
                }
            }
        }
    }
}

@Composable
private fun SectionTitle(text: String) {
    Text(
        text = text.uppercase(),
        style = MaterialTheme.typography.labelLarge,
        fontFamily = Nunito,
        fontWeight = FontWeight.ExtraBold,
        letterSpacing = 0.5.sp,
        color = AppColors.InkSoft,
        modifier = Modifier.padding(top = 8.dp)
    )
}

// ─────────────────────────────────────────────────────────
// Ранг — «герой-карточка» на чернилах
// ─────────────────────────────────────────────────────────

@Composable
private fun RankCard(
    rankProgress: RankProgress,
    modifier: Modifier = Modifier
) {
    val rank = rankProgress.rank
    val numberFormat = NumberFormat.getIntegerInstance(Locale.getDefault())

    val rankTitle = stringResource(rank.titleResId())
    val currentScore = numberFormat.format(rankProgress.currentScore)
    val nextScore = rankProgress.scoreForNextRank?.let { numberFormat.format(it) }
    val pointsToNextRank = rankProgress.scoreForNextRank
        ?.let { numberFormat.format(it - rankProgress.currentScore) }
    val nextRankTitle = rankProgress.nextRank?.let { stringResource(it.titleResId()) }

    AppCard(
        modifier = modifier.fillMaxWidth(),
        backgroundColor = AppColors.Ink,
        borderColor = AppColors.Ink,
        contentPadding = PaddingValues(16.dp)
    ) {
        Column {
            Row(verticalAlignment = Alignment.CenterVertically) {
                RankIconBox(rankTitle = rankTitle, rankIconRes = rank.iconResId())

                Spacer(modifier = Modifier.width(14.dp))

                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = rankTitle.uppercase(),
                        style = MaterialTheme.typography.titleLarge,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Paper
                    )
                    Text(
                        text = if (nextScore != null) "$currentScore / $nextScore" else currentScore,
                        style = MaterialTheme.typography.titleMedium,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.AccentYellow,
                        modifier = Modifier.padding(top = 2.dp)
                    )
                }
            }

            Spacer(modifier = Modifier.height(14.dp))

            AppProgressBar(
                progress = rankProgress.progress,
                fillColor = AppColors.AccentYellow,
                trackColor = AppColors.PaperDark,
                borderColor = AppColors.Ink,
                height = 12.dp
            )

            Spacer(modifier = Modifier.height(8.dp))

            Text(
                text = if (nextRankTitle != null && pointsToNextRank != null) {
                    stringResource(R.string.rank_progress_to_next, nextRankTitle, pointsToNextRank)
                } else {
                    stringResource(R.string.rank_max_reached)
                },
                style = MaterialTheme.typography.labelMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = AppColors.Paper.copy(alpha = 0.7f)
            )
        }
    }
}

@Composable
private fun RankIconBox(
    rankTitle: String,
    rankIconRes: Int
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    Box(
        modifier = Modifier
            .size(52.dp)
            .appShadow(shape, 3.dp, 3.dp, AppColors.AccentYellow)
            .border(UiDefaults.BorderWidth, AppColors.AccentYellow, shape)
            .background(AppColors.AccentYellow, shape),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(id = rankIconRes),
            contentDescription = rankTitle,
            tint = AppColors.Ink,
            modifier = Modifier.size(30.dp)
        )
    }
}

// ─────────────────────────────────────────────────────────
// Общая статистика
// ─────────────────────────────────────────────────────────

@Composable
private fun StatsGrid(overall: OverallStatistics) {
    Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            StatCard(
                value = "${overall.totalGames}",
                label = stringResource(R.string.games_played),
                iconRes = R.drawable.ic_stats_games,
                iconColor = AppColors.AccentCyan,
                modifier = Modifier.weight(1f)
            )
            StatCard(
                value = "${overall.totalCorrectAnswers}/${overall.totalQuestions}",
                label = stringResource(R.string.correct_answers),
                iconRes = R.drawable.ic_stats_correct,
                iconColor = AppColors.Correct,
                modifier = Modifier.weight(1f)
            )
        }

        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            StatCard(
                value = String.format(Locale.US, "%.1f%%", overall.averagePercentage),
                label = stringResource(R.string.accuracy),
                iconRes = R.drawable.ic_stats_accuracy,
                iconColor = AppColors.AccentPink,
                modifier = Modifier.weight(1f)
            )
            StatCard(
                value = "${overall.bestScore}",
                label = stringResource(R.string.best_score),
                iconRes = R.drawable.ic_stats_best_score,
                iconColor = AppColors.Gold,
                modifier = Modifier.weight(1f)
            )
        }

        overall.bestScoreModeId?.let { modeId ->
            val mode = GameMode.fromId(modeId)
            StatCardWide(
                value = stringResource(mode.nameResId),
                label = stringResource(R.string.best_mode),
                iconRes = getModeVisuals(modeId).iconResId,
                iconColor = getModeVisuals(modeId).color
            )
        }
    }
}

@Composable
private fun StatCard(
    value: String,
    label: String,
    @DrawableRes iconRes: Int,
    iconColor: Color,
    modifier: Modifier = Modifier
) {
    AppCard(
        modifier = modifier,
        contentPadding = PaddingValues(12.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(),
            verticalArrangement = Arrangement.Center,
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Row(
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.Center
            ) {
                Icon(
                    painter = painterResource(iconRes),
                    contentDescription = null,
                    tint = iconColor,
                    modifier = Modifier.size(20.dp)
                )
                Spacer(modifier = Modifier.width(6.dp))
                Text(
                    text = value,
                    style = MaterialTheme.typography.titleMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    maxLines = 1,
                    textAlign = TextAlign.Center
                )
            }

            Spacer(modifier = Modifier.height(4.dp))

            Text(
                text = label,
                style = MaterialTheme.typography.labelSmall,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = AppColors.InkSoft,
                maxLines = 1,
                textAlign = TextAlign.Center
            )
        }
    }
}

@Composable
private fun StatCardWide(
    value: String,
    label: String,
    @DrawableRes iconRes: Int,
    iconColor: Color,
    modifier: Modifier = Modifier
) {
    AppCard(
        modifier = modifier.fillMaxWidth(),
        contentPadding = PaddingValues(horizontal = 16.dp, vertical = 12.dp)
    ) {
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.Center
        ) {
            Icon(
                painter = painterResource(iconRes),
                contentDescription = null,
                tint = iconColor,
                modifier = Modifier.size(24.dp)
            )

            Spacer(modifier = Modifier.width(12.dp))

            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                Text(
                    text = label,
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )
                Text(
                    text = value,
                    style = MaterialTheme.typography.titleMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )
            }
        }
    }
}

// ─────────────────────────────────────────────────────────
// По режимам
// ─────────────────────────────────────────────────────────

@Composable
private fun ModeStatCard(
    modeStat: ModeStatistics
) {
    val visuals = getModeVisuals(modeStat.modeId)
    val mode = GameMode.fromId(modeStat.modeId)

    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(14.dp)
    ) {
        Row(modifier = Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            ModeIconBox(iconRes = visuals.iconResId, color = visuals.color)

            Spacer(modifier = Modifier.width(12.dp))

            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = stringResource(mode.nameResId),
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
                Text(
                    text = "${modeStat.gamesPlayed} ${stringResource(R.string.games_played).lowercase()}",
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft
                )
                Spacer(modifier = Modifier.height(6.dp))
                AppProgressBar(
                    progress = (modeStat.averagePercentage / 100).toFloat(),
                    fillColor = visuals.color,
                    height = 8.dp
                )
            }

            Text(
                text = String.format(Locale.US, "%.1f%%", modeStat.averagePercentage),
                style = MaterialTheme.typography.titleMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink,
                modifier = Modifier.padding(start = 12.dp)
            )
        }
    }
}

/** Квадрат-стикер с иконкой режима: кислотная заливка + чернильная обводка. */
@Composable
private fun ModeIconBox(
    @DrawableRes iconRes: Int,
    color: Color,
    size: Dp = 40.dp,
    iconSize: Dp = 22.dp
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    Box(
        modifier = Modifier
            .size(size)
            .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(color, shape),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = AppColors.Ink,
            modifier = Modifier.size(iconSize)
        )
    }
}

// ─────────────────────────────────────────────────────────
// Последние игры
// ─────────────────────────────────────────────────────────

@Composable
private fun RecentGameCard(
    recentGame: RecentGame
) {
    val visuals = getModeVisuals(recentGame.modeId)
    val mode = GameMode.fromId(recentGame.modeId)

    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(14.dp)
    ) {
        Row(modifier = Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            ModeIconBox(iconRes = visuals.iconResId, color = visuals.color)

            Spacer(modifier = Modifier.width(12.dp))

            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = stringResource(mode.nameResId),
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
                Text(
                    text = "${recentGame.date} · ${
                        stringResource(R.string.correct_out_of, recentGame.correct, recentGame.total)
                    }",
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft
                )
            }

            Spacer(modifier = Modifier.width(8.dp))

            AppBadge(
                text = "${recentGame.score}",
                backgroundColor = AppColors.AccentYellow
            )
        }
    }
}

// ─────────────────────────────────────────────────────────
// Journey
// ─────────────────────────────────────────────────────────

@Composable
private fun JourneyStatsCard(
    stats: JourneyStatistics
) {
    val visuals = getModeVisuals(GameMode.Journey.id)

    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(16.dp)
    ) {
        Column(modifier = Modifier.fillMaxWidth()) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                ModeIconBox(iconRes = visuals.iconResId, color = visuals.color)
                Spacer(modifier = Modifier.width(12.dp))
                Text(
                    text = stringResource(R.string.mode_journey),
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
            }

            Spacer(modifier = Modifier.height(14.dp))

            JourneyStatRow(
                label = stringResource(R.string.journey_levels_completed),
                value = "${stats.levelsCompleted} / ${stats.totalLevels}",
                valueColor = AppColors.AccentPurple
            )

            Spacer(modifier = Modifier.height(8.dp))

            JourneyStatRow(
                label = stringResource(R.string.journey_stars),
                value = "${stats.starsEarned} / ${stats.totalStars}",
                valueColor = AppColors.Gold
            )

            Spacer(modifier = Modifier.height(12.dp))

            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.SpaceBetween
            ) {
                Text(
                    text = stringResource(R.string.journey_best_result),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft
                )
                Row(horizontalArrangement = Arrangement.spacedBy(2.dp)) {
                    repeat(3) { index ->
                        Icon(
                            painter = painterResource(
                                if (index < stats.bestStars) {
                                    R.drawable.ic_star_filled
                                } else {
                                    R.drawable.ic_star_empty
                                }
                            ),
                            contentDescription = null,
                            tint = if (index < stats.bestStars) {
                                AppColors.Gold
                            } else {
                                AppColors.InkFaint.copy(alpha = 0.4f)
                            },
                            modifier = Modifier.size(20.dp)
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun JourneyStatRow(
    label: String,
    value: String,
    valueColor: Color
) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.SpaceBetween
    ) {
        Text(
            text = label,
            style = MaterialTheme.typography.bodyMedium,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.InkSoft
        )
        Text(
            text = value,
            style = MaterialTheme.typography.titleMedium,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            color = valueColor
        )
    }
}

// ─────────────────────────────────────────────────────────
// Сезонные ивенты
// ─────────────────────────────────────────────────────────

@Composable
private fun EventStatCard(
    event: SeasonalEvent,
    data: EventChallengeData
) {
    val accentColor = colorResource(event.cardAccentColorRes)
    val daysCompleted = data.lastDay.coerceIn(0, event.maxDay)
    val progress = if (event.maxDay > 0) daysCompleted.toFloat() / event.maxDay else 0f

    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(14.dp)
    ) {
        Row(modifier = Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            ModeIconBox(iconRes = event.iconResId, color = accentColor)

            Spacer(modifier = Modifier.width(12.dp))

            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = stringResource(event.cardTitleResId),
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
                Text(
                    text = stringResource(R.string.event_stat_progress, daysCompleted, event.maxDay),
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft
                )
                Spacer(modifier = Modifier.height(6.dp))
                AppProgressBar(
                    progress = progress,
                    fillColor = accentColor,
                    height = 8.dp
                )
            }
        }
    }
}
