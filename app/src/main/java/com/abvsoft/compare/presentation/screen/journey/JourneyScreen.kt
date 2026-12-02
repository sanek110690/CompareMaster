package com.abvsoft.compare.presentation.screen.journey

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.asPaddingValues
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height

import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.width


import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Lock
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.graphicsLayer

import androidx.compose.ui.res.painterResource
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.layout.onSizeChanged
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.draw.drawBehind
import androidx.compose.runtime.derivedStateOf
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.rememberScrollState
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.Difficulty
import com.abvsoft.compare.domain.model.JourneyProgress
import com.abvsoft.compare.domain.model.LevelConfig
import com.abvsoft.compare.domain.model.LevelResult
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.presentation.component.AnswerFeedbackSheet
import com.abvsoft.compare.presentation.component.ConfettiAnimation
import com.abvsoft.compare.presentation.component.ExitGameDialog
import com.abvsoft.compare.presentation.component.IosBottomSheetOverlay
import com.abvsoft.compare.presentation.component.JourneyResultSheet
import com.abvsoft.compare.presentation.component.LoadingAnimation
import com.abvsoft.compare.presentation.component.ui.AppAnswerButton
import com.abvsoft.compare.presentation.component.ui.AppBackButton
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.AppProgressBar
import com.abvsoft.compare.presentation.component.ui.appShadow

@Composable
fun JourneyScreen(
    onBackPressed: () -> Unit,
    viewModel: JourneyViewModel = hiltViewModel()
) {
    val state by viewModel.state.collectAsStateWithLifecycle()
    var showGameDialog by remember { mutableStateOf(false) }
    var currentLevel by remember { mutableIntStateOf(1) }
    var currentQuestions by remember { mutableStateOf(emptyList<Question>()) }
    var currentRequiredCorrect by remember { mutableIntStateOf(6) }
    var showLockedDialog by remember { mutableStateOf(false) }
    var lockedLevelNumber by remember { mutableIntStateOf(1) }
    var showLevelInfoDialog by remember { mutableStateOf(false) }
    var levelForInfo by remember { mutableStateOf<LevelConfig?>(null) }
    var levelInfoStars by remember { mutableIntStateOf(0) }

    var lastResult by remember { mutableStateOf<LevelResult?>(null) }
    var showResultSheet by remember { mutableStateOf(false) }

    var showConfetti by remember { mutableStateOf(false) }

    Box(modifier = Modifier.fillMaxSize()) {
        when (val currentState = state) {
            is JourneyState.Loading -> {
                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .background(AppColors.Paper),
                    contentAlignment = Alignment.Center
                ) {
                    LoadingAnimation()
                }
            }

            is JourneyState.Content -> {
                LaunchedEffect(currentState.newLevelUnlocked) {
                    if (currentState.newLevelUnlocked) {
                        showConfetti = true
                    }
                }
                JourneyMapScreen(
                    progress = currentState.progress,
                    levels = currentState.levels,
                    onCompletedLevelClick = { levelNumber, stars ->
                        levelForInfo = currentState.levels.find { it.levelNumber == levelNumber }
                        levelInfoStars = stars
                        showLevelInfoDialog = true
                    },
                    onLockedLevelClick = { levelNumber ->
                        lockedLevelNumber = levelNumber
                        showLockedDialog = true
                    },
                    onBackPressed = onBackPressed,
                    playClickSound = { viewModel.playClickSound() }
                )
            }

            is JourneyState.LevelReady -> {
                LaunchedEffect(currentState) {
                    currentLevel = currentState.levelConfig.levelNumber
                    currentQuestions = currentState.questions
                    currentRequiredCorrect = currentState.levelConfig.requiredCorrect
                    showGameDialog = true
                }
            }
        }

        // Игровой экран как overlay поверх карты уровней
        if (showGameDialog) {
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .background(AppColors.Paper)
            ) {
                JourneyGameContent(
                    levelNumber = currentLevel,
                    questions = currentQuestions,
                    requiredCorrect = currentRequiredCorrect,
                    onComplete = { stars, correctAnswers, totalQuestions ->
                        // Игру НЕ закрываем — она остаётся под шитом
                        val result = LevelResult(
                            levelNumber = currentLevel,
                            stars = stars,
                            correctAnswers = correctAnswers,
                            totalQuestions = totalQuestions,
                            score = 0,
                            timeSpent = 0
                        )

                        if (stars > 0) {
                            viewModel.playWin()
                        }

                        lastResult = result
                        showResultSheet = true
                        viewModel.onEvent(JourneyEvent.CompleteLevel(result))
                    },
                    playClickSound = { viewModel.playClickSound() },
                    onAnswer = { isCorrect ->
                        viewModel.onAnswer(isCorrect)
                    },
                    onExit = {
                        showGameDialog = false
                        viewModel.onEvent(JourneyEvent.ResetToContent)
                    }
                )
            }
        }

        // Шит с результатом уровня — поверх игры
        lastResult?.let { result ->
            JourneyResultSheet(
                levelNumber = result.levelNumber,
                stars = result.stars,
                correctAnswers = result.correctAnswers,
                totalQuestions = result.totalQuestions,
                requiredCorrect = currentRequiredCorrect,
                visible = showResultSheet,
                onPlayAgain = {
                    showResultSheet = false
                    lastResult = null
                    // Игра остаётся открытой, просто перезапускаем уровень
                    viewModel.restartLevel(result.levelNumber)
                },
                onBackToMap = {
                    showResultSheet = false
                    lastResult = null
                    // Закрываем игру и возвращаемся на карту
                    showGameDialog = false
                    viewModel.onEvent(JourneyEvent.ResetToContent)
                },
                playClickSound = { viewModel.playClickSound() }
            )

            if (showConfetti) {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center
                ) {
                    ConfettiAnimation(
                        onAnimationEnd = {
                            showConfetti = false
                        }
                    )
                }
            }
        }

        // Диалог уровня — прогресс и возможность пройти заново
        levelForInfo?.let { level ->
            ReplayLevelSheet(
                levelNumber = level.levelNumber,
                stars = levelInfoStars,
                questionsCount = level.questionsCount,
                requiredCorrect = level.requiredCorrect,
                visible = showLevelInfoDialog,
                onPlay = {
                    viewModel.playClickSound()
                    showLevelInfoDialog = false
                    currentLevel = level.levelNumber
                    viewModel.onEvent(JourneyEvent.StartLevel(level.levelNumber))
                },
                onDismiss = {
                    viewModel.playClickSound()
                    showLevelInfoDialog = false
                }
            )
        }

        // Диалог заблокированного уровня
        IosBottomSheetOverlay(
            visible = showLockedDialog,
            onDismissRequest = { showLockedDialog = false },
            useDialog = true
        ) {
            LockedLevelSheet(
                levelNumber = lockedLevelNumber,
                onClose = {
                    viewModel.playClickSound()
                    showLockedDialog = false
                }
            )
        }

        // Шит с новыми достижениями Journey
        val contentState = state as? JourneyState.Content
        val newAchievements = contentState?.newAchievements ?: emptyList()

        IosBottomSheetOverlay(
            visible = newAchievements.isNotEmpty(),
            onDismissRequest = {
                viewModel.playClickSound()
                viewModel.onEvent(JourneyEvent.DismissAchievements)
            },
            useDialog = true
        ) {
            JourneyAchievementsSheet(
                achievements = newAchievements,
                onContinue = {
                    viewModel.playClickSound()
                    viewModel.onEvent(JourneyEvent.DismissAchievements)
                }
            )
        }
    }
}

/** Шторка «уровень заблокирован». */
@Composable
private fun LockedLevelSheet(
    levelNumber: Int,
    onClose: () -> Unit
) {
    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(16.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            // Штамп «закрыто»
            val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
            Box(
                modifier = Modifier
                    .size(56.dp)
                    .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                    .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                    .background(AppColors.PaperDark, stampShape),
                contentAlignment = Alignment.Center
            ) {
                Icon(
                    imageVector = Icons.Default.Lock,
                    contentDescription = null,
                    tint = AppColors.Ink,
                    modifier = Modifier.size(28.dp)
                )
            }

            Spacer(modifier = Modifier.height(10.dp))

            Text(
                text = stringResource(R.string.level_locked_title),
                style = MaterialTheme.typography.headlineSmall,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(10.dp))

            Text(
                text = stringResource(R.string.level_locked_message, levelNumber - 1),
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = AppColors.InkSoft,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(20.dp))

            AppButton(
                text = stringResource(R.string.close),
                onClick = onClose,
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.PaperDark,
                minHeight = 50.dp
            )
        }
    }
}

/** Шторка информации об уровне — для нового или пройденного уровня. */
@Composable
private fun ReplayLevelSheet(
    levelNumber: Int,
    stars: Int,
    questionsCount: Int,
    requiredCorrect: Int,
    visible: Boolean,
    onPlay: () -> Unit,
    onDismiss: () -> Unit
) {
    val isCompleted = stars > 0

    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = onDismiss,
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
                if (isCompleted) {
                    // Звёзды — только для пройденного уровня
                    Row(
                        horizontalArrangement = Arrangement.spacedBy(6.dp)
                    ) {
                        repeat(3) { index ->
                            Icon(
                                painter = painterResource(
                                    if (index < stars) R.drawable.ic_star_filled
                                    else R.drawable.ic_star_empty
                                ),
                                contentDescription = null,
                                tint = if (index < stars) AppColors.Gold
                                else AppColors.InkFaint.copy(alpha = 0.5f),
                                modifier = Modifier.size(32.dp)
                            )
                        }
                    }

                    Spacer(modifier = Modifier.height(12.dp))
                }

                Text(
                    text = stringResource(R.string.journey_level, levelNumber),
                    style = MaterialTheme.typography.titleLarge,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(8.dp))

                if (isCompleted) {
                    Text(
                        text = stringResource(R.string.level_replay_title),
                        style = MaterialTheme.typography.headlineSmall,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Ink,
                        textAlign = TextAlign.Center
                    )

                    Spacer(modifier = Modifier.height(8.dp))
                }

                Text(
                    text = stringResource(R.string.journey_level_info, questionsCount, requiredCorrect),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(24.dp))

                AppButton(
                    text = stringResource(
                        if (isCompleted) R.string.level_replay_button
                        else R.string.level_info_play
                    ),
                    onClick = onPlay,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = if (isCompleted) AppColors.AccentYellow else AppColors.AccentPink,
                    minHeight = 50.dp
                )
            }
        }
    }
}

/** Шторка «новые достижения Путешествия». */
@Composable
private fun JourneyAchievementsSheet(
    achievements: List<com.abvsoft.compare.domain.model.Achievement>,
    onContinue: () -> Unit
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

            achievements.forEach { achievement ->
                Row(
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(vertical = 8.dp),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    val iconShape = RoundedCornerShape(10.dp)
                    Box(
                        modifier = Modifier
                            .size(44.dp)
                            .appShadow(iconShape, 2.dp, 2.dp, AppColors.Ink)
                            .border(UiDefaults.BorderWidth, AppColors.Ink, iconShape)
                            .background(AppColors.PaperDark, iconShape),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            painter = painterResource(achievement.iconResId),
                            contentDescription = null,
                            tint = AppColors.Gold,
                            modifier = Modifier.size(24.dp)
                        )
                    }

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
                onClick = onContinue,
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.Gold,
                minHeight = 50.dp
            )
        }
    }
}

@Composable
fun JourneyMapScreen(
    progress: JourneyProgress,
    levels: List<LevelConfig>,
    onCompletedLevelClick: (Int, Int) -> Unit,
    onLockedLevelClick: (Int) -> Unit,
    onBackPressed: () -> Unit,
    playClickSound: () -> Unit
) {
    val scrollState = rememberScrollState()

    val density = LocalDensity.current
    val ctx = LocalContext.current
    val bgBitmap: android.graphics.Bitmap = remember {
        android.graphics.BitmapFactory.decodeResource(ctx.resources, R.drawable.journey_background)
    }
    val bgHeightPx = with(density) { bgBitmap.height.toFloat() }
    val bgWidthPx = with(density) { bgBitmap.width.toFloat() }
    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(WindowInsets.statusBars.asPaddingValues())
        ) {
            // Header
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(horizontal = 20.dp)
                    .padding(bottom = 20.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                AppBackButton(
                    onClick = {
                        playClickSound()
                        onBackPressed()
                    }
                )

                Spacer(modifier = Modifier.width(12.dp))

                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = stringResource(R.string.mode_journey),
                        style = MaterialTheme.typography.headlineMedium,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Ink
                    )
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(4.dp)
                    ) {
                        Icon(
                            painter = painterResource(R.drawable.ic_star_filled),
                            contentDescription = null,
                            tint = AppColors.Gold,
                            modifier = Modifier.size(12.dp)
                        )
                        Text(
                            text = stringResource(
                                R.string.journey_stars_collected,
                                progress.totalStars
                            ),
                            style = MaterialTheme.typography.labelSmall,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.InkSoft
                        )
                    }
                }
            }

            // Серпантин: Box с offset-позиционированием + drawBehind
            val density = LocalDensity.current
            var contentWidthPx by remember { mutableStateOf(0f) }
            val nodeRadiusPx = with(density) { NODE_RADIUS.toPx() }
            val halfNode = with(density) { 40.dp.toPx() }
            val rowGapPx = with(density) { 72.dp.toPx() }
            val hpPx = with(density) { NODE_H_PADDING.toPx() }
            val roadWidthPx = with(density) { 16.dp.toPx() }
            val roadOutlinePx = with(density) { 3.dp.toPx() }
            val topPadPx = with(density) { TOP_PADDING.toPx() }
            val roadInk = AppColors.Ink
            val roadYellow = AppColors.AccentYellow

            // Позиции: second = центр кружка для path, first = offset Column чтобы кружок совпал с центром
            val nodePositions by remember {
                derivedStateOf {
                    if (contentWidthPx == 0f) return@derivedStateOf emptyMap<Int, Pair<Offset, Offset>>()
                    val result = mutableMapOf<Int, Pair<Offset, Offset>>()
                    levels.sortedBy { it.levelNumber }.forEachIndexed { index, level ->
                        val isLeft = index % 2 == 0
                        val cx = if (isLeft) hpPx + halfNode
                                else contentWidthPx - hpPx - halfNode
                        val cy = rowGapPx * index + nodeRadiusPx + topPadPx
                        val colOffset = Offset(cx - halfNode, cy - nodeRadiusPx)
                        result[level.levelNumber] = colOffset to Offset(cx, cy)
                    }
                    result.toMap()
                }
            }

            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .weight(1f)
                    .verticalScroll(scrollState)
                    .height(
                        with(density) { (rowGapPx * (levels.size - 1) + nodeRadiusPx * 2 + topPadPx + 40.dp.toPx()).toDp() }
                    )
                    .padding(bottom = 40.dp)
                    .onSizeChanged { contentWidthPx = it.width.toFloat() }
                    .drawBehind {
                        if (nodePositions.size < 2) return@drawBehind

                        val centers = levels.sortedBy { it.levelNumber }
                            .mapNotNull { nodePositions[it.levelNumber]?.second }

                        // Фон: картинки стыкуются сверху вниз
                        val bgH = bgHeightPx
                        if (bgH > 0f) {
                            val imgBmp = bgBitmap.asImageBitmap()
                            val scale = size.width / bgWidthPx
                            var yy = 0
                            val imgW = size.width.toInt()
                            val imgH = (bgH * scale).toInt()
                            while (yy < size.height + imgH) {
                                drawImage(
                                    image = imgBmp,
                                    dstOffset = IntOffset(0, yy),
                                    dstSize = IntSize(imgW, imgH)
                                )
                                yy += imgH
                            }
                        }

                        val roadPath = buildSmoothPath(centers)
                        val join = androidx.compose.ui.graphics.StrokeJoin.Round

                        // Контур дороги (чёрный, шире дороги)
                        drawPath(
                            path = roadPath,
                            color = roadInk,
                            style = Stroke(
                                width = roadWidthPx + roadOutlinePx * 2f,
                                cap = StrokeCap.Round, join = join
                            )
                        )
                        // Заливка дороги (жёлтый акцент)
                        drawPath(
                            path = roadPath,
                            color = roadYellow,
                            style = Stroke(
                                width = roadWidthPx,
                                cap = StrokeCap.Round, join = join
                            )
                        )
                    }
            ) {
                levels.sortedBy { it.levelNumber }.forEachIndexed { index, level ->
                    val (colOffset, _) = nodePositions[level.levelNumber] ?: return@forEachIndexed

                    PathLevelNode(
                        level = level,
                        isUnlocked = level.levelNumber <= progress.maxUnlockedLevel,
                        stars = progress.getStars(level.levelNumber),
                        modifier = Modifier
                            .offset(
                                x = with(density) { colOffset.x.toDp() },
                                y = with(density) { colOffset.y.toDp() }
                            )
                            .width(80.dp),
                        onClick = {
                            playClickSound()
                            val stars = progress.getStars(level.levelNumber)
                            if (level.levelNumber <= progress.maxUnlockedLevel) {
                                onCompletedLevelClick(level.levelNumber, stars)
                            } else {
                                onLockedLevelClick(level.levelNumber)
                            }
                        }
                    )
                }
            }
        }
    }
}

/** Radius of a path node on the snake map. */
private val NODE_RADIUS = 24.dp

/** Horizontal padding for nodes from edge. */
private val NODE_H_PADDING = 20.dp

/** Gap between two columns of nodes. */
private val COLUMN_GAP = 40.dp

/** Gap between rows of nodes. */
private val ROW_GAP = 40.dp

/** Top padding so the first level doesn't sit flush against the background top. */
private val TOP_PADDING = 24.dp

@Composable
fun PathLevelNode(
    level: LevelConfig,
    isUnlocked: Boolean,
    stars: Int,
    modifier: Modifier = Modifier,
    onClick: () -> Unit
) {
    val difficultyColor = when (level.difficulty) {
        Difficulty.EASY -> AppColors.DifficultyEasy
        Difficulty.MEDIUM -> AppColors.DifficultyMedium
        Difficulty.HARD -> AppColors.DifficultyHard
        Difficulty.EXPERT -> AppColors.DifficultyExpert
    }

    val circleColor = when {
        !isUnlocked -> AppColors.InkFaint
        stars > 0 -> difficultyColor // completed = difficulty color
        else -> AppColors.AccentPink // current (unlocked not completed)
    }

    val borderColor = if (isUnlocked) AppColors.Ink else AppColors.InkFaint
    val textColor = if (isUnlocked) AppColors.Ink else AppColors.InkFaint

    // Пульсация для текущего (непройденного) уровня — scale 1.0 ↔ 1.12
    val isCurrent = isUnlocked && stars == 0
    val pulseScale = remember { Animatable(1f) }
    LaunchedEffect(isCurrent) {
        if (isCurrent) {
            while (true) {
                pulseScale.animateTo(1.12f, animationSpec = tween(800, easing = FastOutSlowInEasing))
                pulseScale.animateTo(1f, animationSpec = tween(800, easing = FastOutSlowInEasing))
            }
        } else {
            pulseScale.snapTo(1f)
        }
    }

    Column(
        modifier = modifier,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        // Circle
        val shape = RoundedCornerShape(NODE_RADIUS)
        Box(
            modifier = Modifier
                .padding(4.dp) // запас для пульсации: scale 1.12 → 53.76dp при 48dp
                .size(NODE_RADIUS * 2)
                .graphicsLayer {
                    scaleX = pulseScale.value
                    scaleY = pulseScale.value
                }
                .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
                .border(UiDefaults.BorderWidth, borderColor, shape)
                .background(circleColor, shape)
                .clickable(
                    interactionSource = remember { MutableInteractionSource() },
                    indication = null
                ) { onClick() },
            contentAlignment = Alignment.Center
        ) {
            if (isUnlocked) {
                Text(
                    text = level.levelNumber.toString(),
                    fontSize = 14.sp,
                    fontWeight = FontWeight.ExtraBold,
                    fontFamily = Nunito,
                    color = textColor
                )
            } else {
                Icon(
                    imageVector = Icons.Default.Lock,
                    contentDescription = null,
                    tint = AppColors.Paper,
                    modifier = Modifier.size(18.dp)
                )
            }
        }

        // Stars (or empty space for alignment)
        if (isUnlocked && stars > 0) {
            Spacer(modifier = Modifier.height(6.dp))
            Row(
                horizontalArrangement = Arrangement.spacedBy(2.dp)
            ) {
                repeat(3) { index ->
                    Icon(
                        painter = painterResource(
                            if (index < stars) R.drawable.ic_star_filled
                            else R.drawable.ic_star_empty
                        ),
                        contentDescription = null,
                        tint = if (index < stars) AppColors.Gold
                        else AppColors.InkFaint.copy(alpha = 0.5f),
                        modifier = Modifier.size(12.dp)
                    )
                }
            }
        } else if (isUnlocked) {
            Spacer(modifier = Modifier.height(18.dp))
        }
    }
}

/**
 * Строит плавный извилистый путь через заданные точки,
 * используя кубические кривые Безье для естественных изгибов как в Duolingo.
 */
private fun buildSmoothPath(points: List<Offset>): Path {
    val path = Path()
    if (points.size < 2) return path

    path.moveTo(points[0].x, points[0].y)

    for (i in 1 until points.size) {
        val prev = points[i - 1]
        val curr = points[i]

        // Более плотные контрольные точки — путь не улетает вбок
        val dx = (curr.x - prev.x) * 0.35f
        val dy = (curr.y - prev.y) * 0.45f

        val c1 = Offset(prev.x + dx, prev.y + dy)
        val c2 = Offset(curr.x - dx, curr.y - dy)

        path.cubicTo(c1.x, c1.y, c2.x, c2.y, curr.x, curr.y)
    }

    return path
}

@Composable
fun JourneyGameContent(
    levelNumber: Int,
    questions: List<Question>,
    requiredCorrect: Int,
    onComplete: (stars: Int, correctAnswers: Int, totalQuestions: Int) -> Unit,
    playClickSound: () -> Unit,
    onAnswer: (isCorrect: Boolean) -> Unit,
    onExit: () -> Unit
) {
    // Кислотные цвета бейджей A–D (читаются до лямбд — @Composable)
    val letterColors = listOf(
        AppColors.AccentYellow,
        AppColors.AccentCyan,
        AppColors.AccentPink,
        AppColors.AccentPurple
    )

    var currentIndex by remember { mutableIntStateOf(0) }
    var correctCount by remember { mutableIntStateOf(0) }
    var showAnswerSheet by remember { mutableStateOf(false) }
    var showExitDialog by remember { mutableStateOf(false) }
    var sheetIsCorrect by remember { mutableStateOf(false) }
    var isComplete by remember { mutableStateOf(false) }

    LaunchedEffect(questions) {
        currentIndex = 0
        correctCount = 0
        showAnswerSheet = false
        showExitDialog = false
        sheetIsCorrect = false
        isComplete = false
    }

    // Всегда есть что показать: либо текущий вопрос, либо последний
    val currentQuestion = questions.getOrNull(currentIndex)
        ?: questions.lastOrNull()

    // Если вопросов нет вообще — завершаем сразу
    if (currentQuestion == null) {
        LaunchedEffect(Unit) {
            onComplete(0, 0, 0)
        }
        return
    }

    // Если прошли все вопросы — считаем звёзды и вызываем onComplete
    if (currentIndex >= questions.size && !isComplete) {
        LaunchedEffect(Unit) {
            isComplete = true
            val stars = when {
                correctCount < requiredCorrect -> 0
                correctCount == questions.size -> 3
                correctCount >= requiredCorrect + 2 -> 2
                else -> 1
            }
            onComplete(stars, correctCount, questions.size)
        }
    }

    // Защита от индекса за пределами — для счётчика и прогресса
    val safeIndex = currentIndex.coerceAtMost(questions.size - 1).coerceAtLeast(0)

    val questionCounterText = stringResource(
        R.string.question_counter,
        safeIndex + 1,
        questions.size
    )

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(WindowInsets.statusBars.asPaddingValues())
                .padding(horizontal = 20.dp)
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically
            ) {
                JourneyCloseButton(
                    onClick = {
                        playClickSound()
                        showExitDialog = true
                    },
                    enabled = !isComplete
                )

                Spacer(modifier = Modifier.width(12.dp))

                Column(modifier = Modifier.weight(1f)) {
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceBetween
                    ) {
                        Text(
                            text = questionCounterText,
                            fontSize = 12.sp,
                            fontWeight = FontWeight.ExtraBold,
                            fontFamily = Nunito,
                            color = AppColors.InkSoft
                        )
                        Text(
                            text = stringResource(R.string.journey_level, levelNumber),
                            fontSize = 12.sp,
                            fontWeight = FontWeight.ExtraBold,
                            fontFamily = Nunito,
                            color = AppColors.AccentPurple
                        )
                    }

                    Spacer(modifier = Modifier.height(6.dp))

                    AppProgressBar(
                        progress = (safeIndex + 1).toFloat() / questions.size,
                        fillColor = AppColors.AccentPurple,
                        height = 10.dp
                    )
                }
            }

            Spacer(modifier = Modifier.height(14.dp))

            // Бейдж уровня
            val badgeShape = RoundedCornerShape(20.dp)
            Row(
                modifier = Modifier
                    .appShadow(badgeShape, 2.dp, 2.dp, AppColors.Ink)
                    .border(UiDefaults.BorderWidth, AppColors.Ink, badgeShape)
                    .background(AppColors.AccentPurple, badgeShape)
                    .padding(horizontal = 12.dp, vertical = 6.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Icon(
                    painter = painterResource(R.drawable.ic_mode_journey),
                    contentDescription = null,
                    tint = AppColors.Ink,
                    modifier = Modifier.size(16.dp)
                )
                Spacer(modifier = Modifier.width(6.dp))
                Text(
                    text = stringResource(R.string.journey_level, levelNumber),
                    fontSize = 12.sp,
                    fontWeight = FontWeight.ExtraBold,
                    fontFamily = Nunito,
                    color = AppColors.Ink
                )
            }

            Spacer(modifier = Modifier.weight(1f))

            // Карточка вопроса
            AppCard(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(280.dp),
                shadowOffset = UiDefaults.ShadowOffset,
                contentPadding = PaddingValues(20.dp)
            ) {
                Box(
                    modifier = Modifier.fillMaxSize(),
                    contentAlignment = Alignment.Center
                ) {
                    Column(
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.Center
                    ) {
                        val numberShape = RoundedCornerShape(10.dp)
                        Box(
                            modifier = Modifier
                                .size(40.dp)
                                .appShadow(numberShape, 2.dp, 2.dp, AppColors.Ink)
                                .border(UiDefaults.BorderWidth, AppColors.Ink, numberShape)
                                .background(AppColors.AccentPurple, numberShape),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = "${safeIndex + 1}",
                                fontSize = 14.sp,
                                fontWeight = FontWeight.ExtraBold,
                                fontFamily = Nunito,
                                color = AppColors.Ink
                            )
                        }

                        Spacer(modifier = Modifier.height(16.dp))

                        Text(
                            text = currentQuestion.text,
                            fontSize = 20.sp,
                            fontWeight = FontWeight.ExtraBold,
                            fontFamily = Nunito,
                            color = AppColors.Ink,
                            textAlign = TextAlign.Center,
                            lineHeight = 28.sp
                        )
                    }
                }
            }

            Spacer(modifier = Modifier.weight(1f))

            // 4 варианта в сетке 2×2 — кнопки вариантов с бейджами A–D.
            val options = currentQuestion.options
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                options.take(2).forEachIndexed { index, option ->
                    AppAnswerButton(
                        text = option,
                        letter = ('A' + index).toString(),
                        accent = letterColors[index % letterColors.size],
                        enabled = !showAnswerSheet && !isComplete,
                        modifier = Modifier
                            .weight(1f)
                            .height(96.dp),
                        onClick = {
                            val isCorrect = index == currentQuestion.correctIndex
                            onAnswer(isCorrect)

                            if (isCorrect) correctCount++
                            sheetIsCorrect = isCorrect
                            showAnswerSheet = true
                        }
                    )
                }
            }

            Spacer(modifier = Modifier.height(12.dp))

            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                options.drop(2).forEachIndexed { index, option ->
                    val optionIndex = index + 2
                    AppAnswerButton(
                        text = option,
                        letter = ('A' + optionIndex).toString(),
                        accent = letterColors[optionIndex % letterColors.size],
                        enabled = !showAnswerSheet && !isComplete,
                        modifier = Modifier
                            .weight(1f)
                            .height(96.dp),
                        onClick = {
                            val isCorrect = optionIndex == currentQuestion.correctIndex
                            onAnswer(isCorrect)

                            if (isCorrect) correctCount++
                            sheetIsCorrect = isCorrect
                            showAnswerSheet = true
                        }
                    )
                }
            }

            Spacer(modifier = Modifier.height(12.dp))
        }

        // Фидбек ответа
        AnswerFeedbackSheet(
            question = currentQuestion,
            isCorrect = sheetIsCorrect,
            visible = showAnswerSheet,
            onDismiss = {
                showAnswerSheet = false
                currentIndex++
            },
            secondChanceAmount = null,
            onSecondChance = null
        )

        // Диалог выхода
        ExitGameDialog(
            visible = showExitDialog,
            onDismissRequest = { showExitDialog = false },
            onConfirmExit = {
                showExitDialog = false
                onExit()
            },
            onContinue = {
                showExitDialog = false
            },
            playClickSound = playClickSound
        )
    }
}

/** Круглая кнопка «закрыть» уровня Путешествия. */
@Composable
private fun JourneyCloseButton(
    onClick: () -> Unit,
    enabled: Boolean = true
) {
    val shape = androidx.compose.foundation.shape.CircleShape
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val pressFraction by animateFloatAsState(
        targetValue = if (pressed && enabled) 1f else 0f,
        animationSpec = tween(durationMillis = 90),
        label = "journey_close_press"
    )
    val shift = UiDefaults.ShadowOffset * pressFraction

    Box(
        modifier = Modifier
            .size(40.dp)
            .offset(x = shift, y = shift)
            .appShadow(
                shape = shape,
                offsetX = UiDefaults.ShadowOffset - shift,
                offsetY = UiDefaults.ShadowOffset - shift,
                color = AppColors.Ink
            )
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(AppColors.Card, shape)
            .clip(shape)
            .clickable(
                interactionSource = interactionSource,
                indication = null,
                enabled = enabled,
                role = Role.Button
            ) { onClick() },
        contentAlignment = Alignment.Center
    ) {
        Icon(
            imageVector = Icons.Default.Close,
            contentDescription = stringResource(R.string.close),
            tint = AppColors.Ink,
            modifier = Modifier.size(18.dp)
        )
    }
}
