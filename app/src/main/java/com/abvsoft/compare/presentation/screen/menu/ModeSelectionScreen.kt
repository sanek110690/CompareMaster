package com.abvsoft.compare.presentation.screen.menu

import android.Manifest
import android.annotation.SuppressLint
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowLeft
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowRight
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.util.lerp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppAccent
import com.abvsoft.compare.core.theme.AppAccentLight
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.AppDivider
import com.abvsoft.compare.core.theme.AppGold
import com.abvsoft.compare.core.theme.AppInk
import com.abvsoft.compare.core.theme.AppInkMuted
import com.abvsoft.compare.core.theme.AppSurface
import com.abvsoft.compare.core.theme.CardBg
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.presentation.component.getModeVisuals
import kotlinx.coroutines.launch
import kotlin.math.absoluteValue

/**
 * Выбор режима — горизонтальная карусель карточек.
 *
 * Свайпом листаются режимы; в центре крупная карточка с иконкой, названием,
 * описанием и кнопкой запуска. Соседние карточки видны краями и слегка
 * уменьшены — это подсказывает, что список прокручивается.
 *
 * Сложность — в пилюле справа сверху: тап открывает диалог, менять настройки
 * целиком не обязательно.
 */
@SuppressLint("InlinedApi")
@Composable
fun ModeSelectionScreen(
    onGameModeSelected: (String) -> Unit,
    onJourneyClick: () -> Unit,
    onDuelClick: () -> Unit,
    onSettingsClick: () -> Unit,
    onBackPressed: () -> Unit,
    viewModel: MainMenuViewModel = hiltViewModel()
) {
    // Первый запуск: просим разрешение на уведомления (Android 13+).
    val askForNotifications by viewModel.askForNotifications.collectAsStateWithLifecycle()
    val selectedDifficulty by viewModel.selectedDifficulty.collectAsStateWithLifecycle()
    var pendingDifficulty by remember { mutableStateOf(selectedDifficulty) }
    var showDifficultyDialog by remember { mutableStateOf(false) }

    val notificationPermissionLauncher = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.RequestPermission()
    ) { granted ->
        viewModel.onNotificationPermissionResult(granted)
    }

    LaunchedEffect(askForNotifications) {
        if (askForNotifications) {
            notificationPermissionLauncher.launch(Manifest.permission.POST_NOTIFICATIONS)
        }
    }

    // Порядок карусели: от простого к сложному, затем «особые» режимы.
    val modes = remember {
        listOf(
            GameMode.Classic,
            GameMode.TimeAttack,
            GameMode.Survival,
            GameMode.Perfect,
            GameMode.AllIn,
            GameMode.Journey,
            GameMode.Duel
        )
    }

    val pagerState = rememberPagerState(pageCount = { modes.size })
    val scope = rememberCoroutineScope()

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(
                brush = Brush.verticalGradient(
                    listOf(Color(0xFFFAF6EC), Color(0xFFF3EAD7), Color(0xFFEDE1C6))
                )
            )
    ) {
        Column(modifier = Modifier.fillMaxSize()) {

            // ── Верхняя панель ───────────────────────────────────────────
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(start = 20.dp, end = 20.dp, top = 20.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                CircleIconButton(
                    icon = {
                        Icon(
                            imageVector = Icons.AutoMirrored.Filled.KeyboardArrowLeft,
                            contentDescription = stringResource(R.string.action_back),
                            tint = AppInk,
                            modifier = Modifier.size(24.dp)
                        )
                    },
                    onClick = {
                        viewModel.playClickSound()
                        onBackPressed()
                    }
                )

                Spacer(modifier = Modifier.width(12.dp))

                Text(
                    text = stringResource(R.string.select_mode_title),
                    style = MaterialTheme.typography.headlineMedium.copy(
                        fontSize = 20.sp,
                        fontWeight = FontWeight.Bold
                    ),
                    color = AppInk,
                    maxLines = 1,
                    modifier = Modifier.weight(1f)
                )

                DifficultyPill(
                    selectedDifficulty = selectedDifficulty,
                    onClick = {
                        viewModel.playClickSound()
                        pendingDifficulty = selectedDifficulty
                        showDifficultyDialog = true
                    }
                )
            }

            Spacer(modifier = Modifier.height(8.dp))

            // ── Карусель режимов ─────────────────────────────────────────
            Box(modifier = Modifier.weight(1f)) {
                HorizontalPager(
                    state = pagerState,
                    contentPadding = PaddingValues(horizontal = 46.dp),
                    pageSpacing = 14.dp,
                    modifier = Modifier.fillMaxSize()
                ) { page ->
                    val mode = modes[page]
                    // Насколько карточка далека от центра: 0 — в фокусе, 1 — соседняя.
                    val distance = ((pagerState.currentPage - page) +
                        pagerState.currentPageOffsetFraction).absoluteValue
                        .coerceIn(0f, 1f)
                    val scale = lerp(0.86f, 1f, 1f - distance)
                    val alpha = lerp(0.45f, 1f, 1f - distance)

                    ModeCard(
                        mode = mode,
                        onPlay = {
                            viewModel.playClickSound()
                            when (mode) {
                                GameMode.Journey -> onJourneyClick()
                                GameMode.Duel -> onDuelClick()
                                else -> onGameModeSelected(mode.id)
                            }
                        },
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(vertical = 20.dp)
                            .graphicsLayer {
                                scaleX = scale
                                scaleY = scale
                                this.alpha = alpha
                            }
                    )
                }

                // Стрелки листания: гаснут на первой и последней карточке.
                PagerArrow(
                    icon = Icons.AutoMirrored.Filled.KeyboardArrowLeft,
                    enabled = pagerState.currentPage > 0,
                    onClick = {
                        viewModel.playClickSound()
                        scope.launch {
                            pagerState.animateScrollToPage(pagerState.currentPage - 1)
                        }
                    },
                    modifier = Modifier
                        .align(Alignment.CenterStart)
                        .padding(start = 1.dp)
                )

                PagerArrow(
                    icon = Icons.AutoMirrored.Filled.KeyboardArrowRight,
                    enabled = pagerState.currentPage < modes.lastIndex,
                    onClick = {
                        viewModel.playClickSound()
                        scope.launch {
                            pagerState.animateScrollToPage(pagerState.currentPage + 1)
                        }
                    },
                    modifier = Modifier
                        .align(Alignment.CenterEnd)
                        .padding(end = 1.dp)
                )
            }

            // ── Индикатор + подсказка ────────────────────────────────────
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(bottom = 24.dp),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                Row(
                    horizontalArrangement = Arrangement.spacedBy(6.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    repeat(modes.size) { index ->
                        val active = index == pagerState.currentPage
                        Box(
                            modifier = Modifier
                                .height(7.dp)
                                .width(if (active) 20.dp else 7.dp)
                                .clip(CircleShape)
                                .background(if (active) AppAccent else AppDivider)
                        )
                    }
                }

                Spacer(modifier = Modifier.height(10.dp))

                Text(
                    text = stringResource(R.string.mode_carousel_hint),
                    style = MaterialTheme.typography.bodySmall.copy(fontSize = 12.sp),
                    color = AppInkMuted
                )
            }
        }

        // ── Диалог сложности ─────────────────────────────────────────────
        if (showDifficultyDialog) {
            AlertDialog(
                onDismissRequest = { showDifficultyDialog = false },
                containerColor = CardBg,
                shape = RoundedCornerShape(24.dp),
                title = {
                    Text(
                        text = stringResource(R.string.difficulty_label),
                        style = MaterialTheme.typography.titleLarge.copy(
                            fontSize = 20.sp,
                            fontWeight = FontWeight.Bold
                        ),
                        color = AppInk
                    )
                },
                text = {
                    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            listOf(
                                1 to R.string.difficulty_easy,
                                2 to R.string.difficulty_medium,
                                3 to R.string.difficulty_hard,
                                4 to R.string.difficulty_expert
                            ).forEach { (value, labelRes) ->
                                DifficultyChip(
                                    label = stringResource(labelRes),
                                    selected = pendingDifficulty == value,
                                    accent = difficultyColor(value),
                                    onClick = {
                                        viewModel.playClickSound()
                                        pendingDifficulty = value
                                    },
                                    modifier = Modifier.weight(1f)
                                )
                            }
                        }

                        DifficultyChip(
                            label = stringResource(R.string.difficulty_mix),
                            selected = pendingDifficulty == 0,
                            accent = AppAccentLight,
                            onClick = {
                                viewModel.playClickSound()
                                pendingDifficulty = 0
                            },
                            modifier = Modifier.fillMaxWidth()
                        )

                        Spacer(modifier = Modifier.height(4.dp))

                        Text(
                            text = stringResource(R.string.mode_difficulty_hint),
                            style = MaterialTheme.typography.bodySmall,
                            color = AppInkMuted,
                            modifier = Modifier.clickable {
                                showDifficultyDialog = false
                                viewModel.playClickSound()
                                onSettingsClick()
                            }
                        )
                    }
                },
                confirmButton = {
                    Box(
                        modifier = Modifier
                            .fillMaxWidth()
                            .height(48.dp)
                            .clip(RoundedCornerShape(14.dp))
                            .background(AppAccent)
                            .clickable {
                                viewModel.playClickSound()
                                viewModel.setSelectedDifficulty(pendingDifficulty)
                                showDifficultyDialog = false
                            },
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = stringResource(R.string.difficulty_choose),
                            style = MaterialTheme.typography.labelLarge.copy(
                                fontSize = 15.sp,
                                fontWeight = FontWeight.Bold
                            ),
                            color = Color.White
                        )
                    }
                }
            )
        }
    }
}

/** Цвет сложности по значению (0 = Микс). */
@Composable
private fun difficultyColor(value: Int): Color = when (value) {
    1 -> AppColors.DifficultyEasy
    2 -> AppColors.DifficultyMedium
    3 -> AppColors.DifficultyHard
    4 -> AppColors.DifficultyExpert
    else -> AppAccentLight
}

/** Круглая кнопка со иконкой — «назад» и прочие одиночные действия. */
@Composable
private fun CircleIconButton(
    icon: @Composable () -> Unit,
    onClick: () -> Unit
) {
    Box(
        modifier = Modifier
            .size(46.dp)
            .shadow(6.dp, CircleShape, ambientColor = Color(0x14000000), spotColor = Color(0x22000000))
            .background(CardBg, CircleShape)
            .border(1.dp, AppDivider, CircleShape)
            .clip(CircleShape)
            .clickable(onClick = onClick),
        contentAlignment = Alignment.Center
    ) {
        icon()
    }
}

/**
 * Стрелка листания карусели. На краях списка гаснет и перестаёт нажиматься —
 * так видно, что дальше карточек нет.
 */
@Composable
private fun PagerArrow(
    icon: ImageVector,
    enabled: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val alpha by animateFloatAsState(
        targetValue = if (enabled) 1f else 0.22f,
        animationSpec = tween(180),
        label = "arrowAlpha"
    )

    Box(
        modifier = modifier
            .size(48.dp)
            .graphicsLayer { this.alpha = alpha }
            .clickable(enabled = enabled, onClick = onClick),
        contentAlignment = Alignment.Center
    ) {
        Box(
            modifier = Modifier
                .size(38.dp)
                .shadow(5.dp, CircleShape, ambientColor = Color(0x18000000), spotColor = Color(0x26000000))
                .background(CardBg, CircleShape)
                .border(1.dp, AppDivider, CircleShape)
                .clip(CircleShape),
            contentAlignment = Alignment.Center
        ) {
            Icon(
                imageVector = icon,
                contentDescription = null,
                tint = AppInk,
                modifier = Modifier.size(22.dp)
            )
        }
    }
}

/** Пилюля текущей сложности: точка цвета + название. */
@Composable
private fun DifficultyPill(
    selectedDifficulty: Int,
    onClick: () -> Unit
) {
    val nameRes = when (selectedDifficulty) {
        1 -> R.string.difficulty_easy
        2 -> R.string.difficulty_medium
        3 -> R.string.difficulty_hard
        4 -> R.string.difficulty_expert
        else -> R.string.difficulty_mix
    }
    val dotColor = difficultyColor(selectedDifficulty)

    Row(
        modifier = Modifier
            .clip(RoundedCornerShape(50))
            .background(CardBg)
            .border(1.dp, AppDivider, RoundedCornerShape(50))
            .clickable(onClick = onClick)
            .padding(horizontal = 12.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Box(
            modifier = Modifier
                .size(8.dp)
                .background(dotColor, CircleShape)
        )
        Spacer(modifier = Modifier.width(6.dp))
        Text(
            text = stringResource(nameRes),
            style = MaterialTheme.typography.bodySmall.copy(
                fontSize = 12.sp,
                fontWeight = FontWeight.Bold
            ),
            color = AppInk,
            maxLines = 1
        )
    }
}

/**
 * Карточка режима: цветной значок, название, описание и кнопка запуска.
 * Занимает всю высоту страницы карусели — кнопка всегда прижата к низу.
 */
@Composable
private fun ModeCard(
    mode: GameMode,
    onPlay: () -> Unit,
    modifier: Modifier = Modifier
) {
    val visuals = getModeVisuals(mode.id)
    val shape = RoundedCornerShape(28.dp)

    Column(
        modifier = modifier
            .shadow(
                elevation = 12.dp,
                shape = shape,
                ambientColor = Color(0x16000000),
                spotColor = Color(0x2A000000)
            )
            .background(CardBg, shape)
            .border(1.dp, AppDivider, shape)
            .padding(horizontal = 22.dp, vertical = 26.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        // Значок: мягкое цветное гало вокруг плотного круга цвета режима.
        Box(
            modifier = Modifier
                .size(120.dp)
                .background(visuals.color.copy(alpha = 0.12f), CircleShape),
            contentAlignment = Alignment.Center
        ) {
            Box(
                modifier = Modifier
                    .size(84.dp)
                    .background(visuals.color, CircleShape),
                contentAlignment = Alignment.Center
            ) {
                Icon(
                    painter = painterResource(visuals.iconResId),
                    contentDescription = stringResource(mode.nameResId),
                    // Иконки ic_mode_* белые с альфами — tint затирает RGB.
                    tint = Color.White,
                    modifier = Modifier.size(44.dp)
                )
            }
        }

        Spacer(modifier = Modifier.height(20.dp))

        Text(
            text = stringResource(mode.nameResId),
            style = MaterialTheme.typography.headlineMedium.copy(
                fontSize = 24.sp,
                fontWeight = FontWeight.Bold,
                letterSpacing = 0.5.sp
            ),
            color = AppInk,
            textAlign = TextAlign.Center,
            maxLines = 2
        )

        Spacer(modifier = Modifier.height(8.dp))

        // Золотая черта — мотив «книги рекордов».
        Box(
            modifier = Modifier
                .width(36.dp)
                .height(3.dp)
                .background(AppGold, RoundedCornerShape(2.dp))
        )

        Spacer(modifier = Modifier.height(14.dp))

        Text(
            // Описание может быть параметризовано (%1$d): у режимов
            // с аргументом подставляется константа механики из GameMode.
            text = mode.descriptionArg?.let {
                stringResource(mode.descriptionResId, it)
            } ?: stringResource(mode.descriptionResId),
            style = MaterialTheme.typography.bodyLarge.copy(
                fontSize = 15.sp,
                lineHeight = 21.sp
            ),
            color = AppInkMuted,
            textAlign = TextAlign.Center,
            maxLines = 4,
            overflow = TextOverflow.Ellipsis
        )

        Spacer(modifier = Modifier.weight(1f))

        // Кнопка запуска: градиент синего, белый текст, стрелка.
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .height(56.dp)
                .shadow(8.dp, RoundedCornerShape(18.dp), ambientColor = Color(0x22000000), spotColor = Color(0x33000000))
                .clip(RoundedCornerShape(18.dp))
                .background(
                    brush = Brush.verticalGradient(listOf(AppAccentLight, AppAccent)),
                    shape = RoundedCornerShape(18.dp)
                )
                .clickable(onClick = onPlay)
                .padding(horizontal = 20.dp),
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically
        ) {
            Text(
                text = stringResource(
                    when (mode) {
                        GameMode.Journey -> R.string.mode_card_open
                        GameMode.Duel -> R.string.mode_card_setup
                        else -> R.string.play_button
                    }
                ),
                style = MaterialTheme.typography.labelLarge.copy(
                    fontSize = 16.sp,
                    fontWeight = FontWeight.Bold,
                    letterSpacing = 2.sp
                ),
                color = Color.White
            )
            Spacer(modifier = Modifier.width(6.dp))
            Icon(
                imageVector = Icons.AutoMirrored.Filled.KeyboardArrowRight,
                contentDescription = null,
                tint = Color.White,
                modifier = Modifier.size(20.dp)
            )
        }
    }
}

/** Чип сложности в диалоге: выбранный подсвечен цветом сложности. */
@Composable
private fun DifficultyChip(
    label: String,
    selected: Boolean,
    accent: Color,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    Box(
        modifier = modifier
            .clip(RoundedCornerShape(12.dp))
            .background(if (selected) accent.copy(alpha = 0.16f) else AppSurface)
            .border(
                width = if (selected) 1.5.dp else 1.dp,
                color = if (selected) accent else AppDivider,
                shape = RoundedCornerShape(12.dp)
            )
            .clickable(onClick = onClick)
            .padding(horizontal = 4.dp, vertical = 10.dp),
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = label,
            fontSize = 12.sp,
            lineHeight = 14.sp,
            fontWeight = if (selected) FontWeight.Bold else FontWeight.Medium,
            color = if (selected) AppInk else AppInkMuted,
            maxLines = 1,
            textAlign = TextAlign.Center
        )
    }
}
