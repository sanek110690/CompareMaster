package com.abvsoft.compare.presentation.screen.achievements

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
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
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.semantics.Role
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.Achievement
import com.abvsoft.compare.presentation.component.IosBottomSheetOverlay
import com.abvsoft.compare.presentation.component.LoadingAnimation
import com.abvsoft.compare.presentation.component.ui.AppBadge
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.AppProgressBar
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * Достижения — корневой таб. Счётчик сверху и сетка карточек 2×N;
 * тап по карточке открывает шторку с деталями.
 */
@Composable
fun AchievementsScreen(
    onOpenCollection: () -> Unit = {},
    viewModel: AchievementsViewModel = hiltViewModel()
) {
    val state by viewModel.state.collectAsStateWithLifecycle()
    var selectedAchievement by remember { mutableStateOf<Achievement?>(null) }

    // Перезагружаем достижения при каждом появлении экрана.
    val lifecycleOwner = LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_RESUME) {
                viewModel.loadAchievements()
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
            is AchievementsState.Loading -> {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center
                ) {
                    LoadingAnimation()
                }
            }

            is AchievementsState.Content -> {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(horizontal = 20.dp)
                ) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Text(
                            text = stringResource(R.string.achievements_title),
                            style = MaterialTheme.typography.headlineLarge,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.Ink,
                            modifier = Modifier
                                .padding(top = 24.dp)
                                .weight(1f)
                        )

                        // Вход в «Коллекцию карточек» (витрина ивентов).
                        CollectionEntryButton(
                            onClick = {
                                viewModel.playClickSound()
                                onOpenCollection()
                            },
                            modifier = Modifier.padding(top = 24.dp)
                        )
                    }

                    Spacer(modifier = Modifier.height(16.dp))

                    CounterCard(
                        unlockedCount = currentState.unlockedCount,
                        totalCount = currentState.totalCount
                    )

                    LazyColumn(
                        modifier = Modifier.weight(1f),
                        contentPadding = PaddingValues(top = 16.dp, bottom = 24.dp)
                    ) {
                        items(currentState.achievements.chunked(2)) { rowAchievements ->
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .padding(bottom = 12.dp),
                                horizontalArrangement = Arrangement.spacedBy(12.dp)
                            ) {
                                rowAchievements.forEach { achievement ->
                                    AchievementCard(
                                        achievement = achievement,
                                        modifier = Modifier.weight(1f),
                                        onClick = {
                                            viewModel.playClickSound()
                                            selectedAchievement = achievement
                                        }
                                    )
                                }
                                if (rowAchievements.size == 1) {
                                    Spacer(modifier = Modifier.weight(1f))
                                }
                            }
                        }
                    }
                }
            }
        }

        // Шторка с деталями достижения.
        IosBottomSheetOverlay(
            visible = selectedAchievement != null,
            onDismissRequest = { selectedAchievement = null }
        ,
        useDialog = true) {
            selectedAchievement?.let { achievement ->
                AchievementDetail(
                    achievement = achievement,
                    onClose = {
                        viewModel.playClickSound()
                        selectedAchievement = null
                    }
                )
            }
        }
    }
}

@Composable
private fun CounterCard(
    unlockedCount: Int,
    totalCount: Int
) {
    AppCard(
        modifier = Modifier.fillMaxWidth(),
        backgroundColor = AppColors.AccentYellow,
        contentPadding = PaddingValues(16.dp)
    ) {
        Row(
            modifier = Modifier.fillMaxWidth(),
            verticalAlignment = Alignment.CenterVertically
        ) {
            Icon(
                painter = painterResource(R.drawable.ic_achievements_header),
                contentDescription = null,
                tint = AppColors.Ink,
                modifier = Modifier.size(32.dp)
            )

            Spacer(modifier = Modifier.width(12.dp))

            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = "$unlockedCount / $totalCount",
                    style = MaterialTheme.typography.titleLarge,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
                Text(
                    text = stringResource(R.string.achievements_unlocked_count),
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.Ink.copy(alpha = 0.7f)
                )
            }

            AppProgressBar(
                progress = if (totalCount > 0) unlockedCount.toFloat() / totalCount else 0f,
                modifier = Modifier.width(80.dp),
                fillColor = AppColors.Ink,
                trackColor = AppColors.Card,
                height = 10.dp
            )
        }
    }
}

@Composable
private fun AchievementCard(
    achievement: Achievement,
    modifier: Modifier = Modifier,
    onClick: () -> Unit
) {
    AppCard(
        modifier = modifier,
        onClick = onClick,
        backgroundColor = if (achievement.isUnlocked) AppColors.AccentYellow else AppColors.Card,
        contentPadding = PaddingValues(16.dp)
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .heightIn(min = 150.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.SpaceBetween
        ) {
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                AchievementIconBox(
                    achievement = achievement,
                    size = 56.dp,
                    iconSize = 32.dp
                )

                Spacer(modifier = Modifier.height(12.dp))

                Text(
                    text = stringResource(achievement.titleResId),
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = if (achievement.isUnlocked) AppColors.Ink else AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Text(
                    text = stringResource(achievement.descriptionResId),
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    maxLines = 2,
                    textAlign = TextAlign.Center,
                    modifier = Modifier.padding(top = 4.dp)
                )
            }

            if (!achievement.isUnlocked) {
                Column(horizontalAlignment = Alignment.CenterHorizontally) {
                    Spacer(modifier = Modifier.height(8.dp))

                    AppProgressBar(
                        progress = if (achievement.targetProgress > 0) {
                            achievement.progress.toFloat() / achievement.targetProgress
                        } else {
                            0f
                        },
                        fillColor = AppColors.AccentPurple,
                        trackColor = AppColors.PaperDark,
                        height = 8.dp
                    )

                    Text(
                        text = "${achievement.progress}/${achievement.targetProgress}",
                        style = MaterialTheme.typography.labelSmall,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.Bold,
                        color = AppColors.InkSoft,
                        modifier = Modifier.padding(top = 4.dp)
                    )
                }
            }

            if (achievement.isUnlocked) {
                Spacer(modifier = Modifier.height(8.dp))
                Text(
                    text = "✓ ${stringResource(R.string.achievements_unlocked)}",
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )
            }
        }
    }
}

/** Иконка достижения в квадрате-стикере: золото для полученных, приглушение для закрытых. */
@Composable
private fun AchievementIconBox(
    achievement: Achievement,
    size: Dp,
    iconSize: Dp
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    Box(
        modifier = Modifier
            .size(size)
            .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
            .then(
                if (achievement.isUnlocked) {
                    Modifier
                        .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
                        .background(AppColors.Card, shape)
                } else {
                    Modifier
                        .border(1.dp, AppColors.InkFaint.copy(alpha = 0.5f), shape)
                        .background(AppColors.PaperDark, shape)
                }
            ),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(achievement.iconResId),
            contentDescription = null,
            tint = if (achievement.isUnlocked) AppColors.Gold else AppColors.InkFaint,
            modifier = Modifier.size(iconSize)
        )
    }
}

@Composable
private fun AchievementDetail(
    achievement: Achievement,
    onClose: () -> Unit
) {
    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(20.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            AchievementIconBox(
                achievement = achievement,
                size = 96.dp,
                iconSize = 56.dp
            )

            Spacer(modifier = Modifier.height(14.dp))

            Text(
                text = stringResource(achievement.titleResId),
                style = MaterialTheme.typography.titleLarge,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(8.dp))

            Text(
                text = stringResource(achievement.descriptionResId),
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = AppColors.InkSoft,
                textAlign = TextAlign.Center
            )

            if (!achievement.isUnlocked && achievement.progress > 0) {
                Spacer(modifier = Modifier.height(18.dp))

                AppProgressBar(
                    progress = if (achievement.targetProgress > 0) {
                        achievement.progress.toFloat() / achievement.targetProgress
                    } else {
                        0f
                    },
                    fillColor = AppColors.AccentPurple,
                    trackColor = AppColors.PaperDark,
                    height = 10.dp
                )

                Spacer(modifier = Modifier.height(6.dp))

                Text(
                    text = "${achievement.progress} / ${achievement.targetProgress}",
                    style = MaterialTheme.typography.labelMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft
                )
            }

            if (achievement.isUnlocked) {
                Spacer(modifier = Modifier.height(14.dp))
                AppBadge(
                    text = stringResource(R.string.achievement_received),
                    backgroundColor = AppColors.Correct
                )
            }

            Spacer(modifier = Modifier.height(20.dp))

            AppButton(
                text = stringResource(R.string.close),
                onClick = onClose,
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.AccentYellow
            )
        }
    }
}

/**
 * Кнопка-вход в «Коллекцию карточек»: стикер 44 dp с иконкой яйцо-динозавра
 * (символ коллекционирования), кислотный розовый — как акцент витрины.
 */
@Composable
private fun CollectionEntryButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    Box(
        modifier = modifier
            .size(44.dp)
            .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(AppColors.AccentPink, shape)
            .clip(shape)
            .clickable(
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                role = Role.Button
            ) { onClick() },
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(R.drawable.ic_event_valentines),
            contentDescription = stringResource(R.string.collection_button_desc),
            tint = AppColors.Ink,
            modifier = Modifier.size(24.dp)
        )
    }
}
