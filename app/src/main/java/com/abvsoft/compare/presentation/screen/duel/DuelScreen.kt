package com.abvsoft.compare.presentation.screen.duel

import android.annotation.SuppressLint
import android.app.Activity
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.layout.navigationBars
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.presentation.component.ExitGameDialog
import com.abvsoft.compare.presentation.component.getModeVisuals
import com.abvsoft.compare.presentation.component.ui.AppBackButton
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.screen.game.CountdownScreen
import com.abvsoft.compare.presentation.screen.game.CompareLoadingScreen
import kotlinx.coroutines.delay
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch

/**
 * Экран «Дуэли». Вдвоём — две половины экрана лицом к лицу (верхняя
 * повёрнута на 180°), вопрос один на двоих, у каждого свои кнопки ответа.
 * Против бота — одна полноценная половина игрока и панель соперника сверху.
 * Выход из идущей партии — через диалог подтверждения. Финал — оверлей
 * с победителем, реваншем и меню.
 */
@SuppressLint("ContextCastToActivity")
@Composable
fun DuelScreen(
    onBackPressed: () -> Unit,
    viewModel: DuelViewModel = hiltViewModel()
) {
    val state by viewModel.state.collectAsStateWithLifecycle()
    val activity = LocalContext.current as Activity
    val coroutineScope = rememberCoroutineScope()

    // Выход из идущей партии — только через диалог подтверждения:
    // сюда ведут и системный «назад», и кнопка в разделителе.
    var showExitDialog by remember { mutableStateOf(false) }
    BackHandler(enabled = state is DuelState.Active && !showExitDialog) {
        showExitDialog = true
    }

    // Тикер 100 мс: двигает таймер вопроса для отрисовки.
    var nowMs by remember { mutableLongStateOf(0L) }
    LaunchedEffect(state) {
        if (state is DuelState.Active) {
            while (isActive) {
                nowMs = System.currentTimeMillis()
                delay(100)
            }
        }
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        when (val current = state) {
            is DuelState.Loading -> CompareLoadingScreen()

            is DuelState.Countdown -> CountdownScreen(
                seconds = current.secondsRemaining,
                mode = GameMode.Duel
            )

            is DuelState.Active -> {
                if (current.player2IsBot) {
                    BotDuelArea(
                        active = current,
                        nowMs = nowMs,
                        onAnswer = viewModel::onAnswer,
                        onExitRequested = { showExitDialog = true }
                    )
                } else {
                    DuelArena(
                        active = current,
                        nowMs = nowMs,
                        onAnswer = viewModel::onAnswer,
                        onExitRequested = { showExitDialog = true }
                    )
                }
            }

            is DuelState.Finished -> DuelFinishedOverlay(
                finished = current,
                onRematch = {
                    coroutineScope.launch {
                        if (viewModel.getInterstitialManager().canShow()) {
                            viewModel.getInterstitialManager().show(
                                activity = activity,
                                onDismissed = { viewModel.rematch() },
                                placement = "duel_rematch"
                            )
                        } else {
                            viewModel.rematch()
                        }
                    }
                },
                onMenu = {
                    coroutineScope.launch {
                        if (viewModel.getInterstitialManager().canShow()) {
                            viewModel.getInterstitialManager().show(
                                activity = activity,
                                onDismissed = onBackPressed,
                                placement = "duel_menu"
                            )
                        } else {
                            onBackPressed()
                        }
                    }
                }
            )
        }

        // Диалог подтверждения выхода из идущей партии.
        ExitGameDialog(
            visible = showExitDialog,
            onDismissRequest = { showExitDialog = false },
            onConfirmExit = {
                showExitDialog = false
                coroutineScope.launch {
                    if (viewModel.getInterstitialManager().canShow()) {
                        viewModel.getInterstitialManager().show(
                            activity = activity,
                            onDismissed = onBackPressed,
                            placement = "duel_exit"
                        )
                    } else {
                        onBackPressed()
                    }
                }
            },
            onContinue = { showExitDialog = false },
            playClickSound = { viewModel.playClickSound() }
        )
    }
}

/** Прогресс таймера текущего вопроса: 1 → 0 за QUESTION_TIMEOUT_MILLIS. */
private fun questionProgress(active: DuelState.Active, nowMs: Long): Float {
    val elapsed = (nowMs - active.questionStartMillis)
        .coerceIn(0L, DuelViewModel.QUESTION_TIMEOUT_MILLIS)
    return 1f - elapsed.toFloat() / DuelViewModel.QUESTION_TIMEOUT_MILLIS
}

/**
 * Арена «вдвоём»: нижняя половина (player1) + разделитель + верхняя
 * (player2, повёрнута на 180° — сидит напротив).
 */
@Composable
private fun DuelArena(
    active: DuelState.Active,
    nowMs: Long,
    onAnswer: (Int, Int) -> Unit,
    onExitRequested: () -> Unit
) {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(WindowInsets.statusBars.asPaddingValues())
            .padding(WindowInsets.navigationBars.asPaddingValues())
    ) {
        DuelHalf(
            playerName = active.player2Name,
            accent = Player2Accent,
            playerIndex = 1,
            score = active.player2Score,
            question = active.question,
            questionNumber = active.questionNumber,
            progress = questionProgress(active, nowMs),
            answeredWrong = active.player2AnsweredWrong,
            roundResult = active.roundResult,
            enabled = active.roundResult == null,
            answerButtonHeight = 44.dp,
            onAnswer = { optionIndex -> onAnswer(1, optionIndex) },
            modifier = Modifier
                .weight(1f)
                .padding(horizontal = 12.dp)
                .rotate(180f)
        )

        DuelDivider(onExitRequested = onExitRequested)

        DuelHalf(
            playerName = active.player1Name,
            accent = Player1Accent,
            playerIndex = 0,
            score = active.player1Score,
            question = active.question,
            questionNumber = active.questionNumber,
            progress = questionProgress(active, nowMs),
            answeredWrong = active.player1AnsweredWrong,
            roundResult = active.roundResult,
            enabled = active.roundResult == null,
            answerButtonHeight = 44.dp,
            onAnswer = { optionIndex -> onAnswer(0, optionIndex) },
            modifier = Modifier
                .weight(1f)
                .padding(start = 12.dp, end = 12.dp, bottom = 12.dp)
        )
    }
}

/**
 * Арена «против бота»: панель бота сверху + полноценная половина игрока
 * снизу (поворот не нужен — телефон в руках одного человека).
 */
@Composable
private fun BotDuelArea(
    active: DuelState.Active,
    nowMs: Long,
    onAnswer: (Int, Int) -> Unit,
    onExitRequested: () -> Unit
) {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(WindowInsets.statusBars.asPaddingValues())
            .padding(WindowInsets.navigationBars.asPaddingValues())
    ) {
        BotPanel(
            active = active,
            progress = questionProgress(active, nowMs),
            onExitRequested = onExitRequested,
            modifier = Modifier.padding(horizontal = 12.dp, vertical = 6.dp)
        )

        DuelHalf(
            playerName = active.player1Name,
            accent = Player1Accent,
            playerIndex = 0,
            score = active.player1Score,
            question = active.question,
            questionNumber = active.questionNumber,
            progress = questionProgress(active, nowMs),
            answeredWrong = active.player1AnsweredWrong,
            roundResult = active.roundResult,
            enabled = active.roundResult == null,
            answerButtonHeight = 52.dp,
            onAnswer = { optionIndex -> onAnswer(0, optionIndex) },
            modifier = Modifier
                .weight(1f)
                .padding(start = 12.dp, end = 12.dp, bottom = 12.dp)
        )
    }
}

/**
 * Панель бота: значок, имя, счёт и статус («думает…» / «промахнулся»),
 * полоса таймера вопроса сверху.
 */
@Composable
private fun BotPanel(
    active: DuelState.Active,
    progress: Float,
    onExitRequested: () -> Unit,
    modifier: Modifier = Modifier
) {
    val flashColor = when (active.roundResult) {
        is RoundResult.PlayerPoint ->
            if (active.roundResult.playerIndex == 1) AppColors.Correct else AppColors.Wrong
        is RoundResult.NoPoint -> AppColors.Wrong
        null -> Color.Transparent
    }

    AppCard(
        modifier = modifier.fillMaxWidth(),
        contentPadding = PaddingValues(12.dp)
    ) {
        Column {
            LinearProgressIndicator(
                progress = { progress.coerceIn(0f, 1f) },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(4.dp)
                    .clip(RoundedCornerShape(2.dp)),
                color = Player2Accent,
                trackColor = Player2Accent.copy(alpha = 0.15f)
            )

            Spacer(modifier = Modifier.height(10.dp))

            Row(modifier = Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                Row(
                    verticalAlignment = Alignment.CenterVertically,
                    modifier = Modifier.weight(1f)
                ) {
                    // Выход из партии.
                    AppBackButton(onClick = onExitRequested)
                    Spacer(modifier = Modifier.width(6.dp))

                    // Значок бота — круг цвета дуэли с иконкой режима.
                    val visuals = getModeVisuals(GameMode.Duel.id)
                    Box(
                        modifier = Modifier
                            .size(38.dp)
                            .clip(CircleShape)
                            .background(visuals.background),
                        contentAlignment = Alignment.Center
                    ) {
                        Icon(
                            painter = painterResource(visuals.iconResId),
                            contentDescription = null,
                            tint = Color.White,
                            modifier = Modifier.size(20.dp)
                        )
                    }
                    Spacer(modifier = Modifier.width(10.dp))

                    Column {
                        Row(verticalAlignment = Alignment.CenterVertically) {
                            Text(
                                text = active.player2Name,
                                style = MaterialTheme.typography.titleSmall,
                                fontFamily = Nunito,
                                fontWeight = FontWeight.ExtraBold,
                                color = AppColors.Ink,
                                maxLines = 1
                            )
                            Spacer(modifier = Modifier.width(8.dp))
                            Text(
                                text = stringResource(R.string.duel_vs),
                                style = MaterialTheme.typography.labelSmall,
                                fontFamily = Nunito,
                                fontWeight = FontWeight.ExtraBold,
                                color = AppColors.InkFaint
                            )
                        }
                        // Статус бота: думает / промахнулся; исход раунда
                        // показывает флеш-полоса снизу панели.
                        val statusText = when {
                            active.roundResult != null -> ""
                            active.player2AnsweredWrong -> stringResource(R.string.duel_bot_wrong)
                            else -> stringResource(R.string.duel_bot_thinking)
                        }
                        if (statusText.isNotEmpty()) {
                            Text(
                                text = statusText,
                                style = MaterialTheme.typography.labelSmall,
                                fontFamily = Nunito,
                                fontWeight = FontWeight.Bold,
                                color = if (active.player2AnsweredWrong) {
                                    AppColors.Wrong
                                } else {
                                    AppColors.InkFaint
                                }
                            )
                        }
                    }
                }

                Spacer(modifier = Modifier.width(8.dp))

                Text(
                    text = active.player2Score.toString(),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
            }

            // Рамка-флеш исхода раунда (бот взял очко / никому).
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(3.dp)
                    .clip(RoundedCornerShape(2.dp))
                    .background(flashColor)
            )
        }
    }
}

/**
 * Половина арены для одного игрока: имя + счёт, вопрос, четыре кнопки
 * ответа. Верхний игрок получает [modifier] с поворотом — весь контент,
 * включая кнопки и таймер, читается с его стороны.
 */
@Composable
private fun DuelHalf(
    playerName: String,
    accent: Color,
    playerIndex: Int,
    score: Int,
    question: Question,
    questionNumber: Int,
    progress: Float,
    answeredWrong: Boolean,
    roundResult: RoundResult?,
    enabled: Boolean,
    answerButtonHeight: Dp,
    onAnswer: (Int) -> Unit,
    modifier: Modifier = Modifier
) {
    // Вспышка исхода: этот игрок взял очко — зелёная рамка, иначе красная.
    val flashColor = when (roundResult) {
        is RoundResult.PlayerPoint ->
            if (roundResult.playerIndex == playerIndex) AppColors.Correct else AppColors.Wrong
        is RoundResult.NoPoint -> AppColors.Wrong
        null -> Color.Transparent
    }

    // Промахнувшийся игрок выбыл из розыгрыша: кнопки погашены до исхода.
    val canTap = enabled && !answeredWrong

    val halfShape = RoundedCornerShape(UiDefaults.CornerRadius)

    Box(
        modifier = modifier
            .fillMaxSize()
            .clip(halfShape)
            .background(AppColors.Card)
            .border(
                width = if (roundResult != null) 2.dp else UiDefaults.BorderWidth,
                color = if (roundResult != null) flashColor else AppColors.Ink,
                shape = halfShape
            )
            .padding(12.dp)
    ) {
        Column(modifier = Modifier.fillMaxSize()) {
            // Таймер вопроса
            LinearProgressIndicator(
                progress = { progress.coerceIn(0f, 1f) },
                modifier = Modifier
                    .fillMaxWidth()
                    .height(4.dp)
                    .clip(RoundedCornerShape(2.dp)),
                color = accent,
                trackColor = accent.copy(alpha = 0.15f)
            )

            Spacer(modifier = Modifier.height(8.dp))

            // Имя + счёт
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(
                    text = playerName,
                    style = MaterialTheme.typography.titleMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = accent,
                    modifier = Modifier.weight(1f),
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
                Spacer(modifier = Modifier.width(8.dp))
                Text(
                    text = score.toString(),
                    style = MaterialTheme.typography.titleLarge,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
            }

            // Вопрос
            Column(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
                verticalArrangement = Arrangement.Center,
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                Text(
                    text = stringResource(R.string.duel_round, questionNumber),
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkFaint
                )
                Spacer(modifier = Modifier.height(8.dp))
                Text(
                    text = question.text,
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center,
                    maxLines = 4,
                    overflow = TextOverflow.Ellipsis
                )
            }

            // Кнопки ответа: четыре варианта, полный ряд
            Column(
                modifier = Modifier.fillMaxWidth(),
                verticalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                question.options.forEachIndexed { index, option ->
                    DuelAnswerButton(
                        text = option,
                        height = answerButtonHeight,
                        enabled = canTap,
                        onClick = { onAnswer(index) },
                        modifier = Modifier.fillMaxWidth()
                    )
                }
            }
        }
    }
}

/** Кнопка варианта ответа одного игрока: активна или погашена (промах/конец раунда). */
@Composable
private fun DuelAnswerButton(
    text: String,
    height: Dp,
    enabled: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)

    Box(
        modifier = modifier
            .height(height)
            .alpha(if (enabled) 1f else 0.45f)
            .clip(shape)
            .background(AppColors.PaperDark)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .clickable(enabled = enabled) { onClick() },
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = text,
            style = MaterialTheme.typography.labelLarge,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.Ink,
            textAlign = TextAlign.Center,
            maxLines = 2,
            overflow = TextOverflow.Ellipsis,
            modifier = Modifier.padding(horizontal = 10.dp)
        )
    }
}

/** Разделитель половин: кнопка выхода (через диалог) + бейдж VS по центру. */
@Composable
private fun DuelDivider(onExitRequested: () -> Unit) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(horizontal = 12.dp, vertical = 6.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        AppBackButton(onClick = onExitRequested)
        Spacer(modifier = Modifier.weight(1f))
        Box(
            modifier = Modifier
                .clip(CircleShape)
                .background(AppColors.PaperDark)
                .border(UiDefaults.BorderWidth, AppColors.Ink, CircleShape)
                .padding(horizontal = 14.dp, vertical = 6.dp)
        ) {
            Text(
                text = stringResource(R.string.duel_vs),
                style = MaterialTheme.typography.titleSmall,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink
            )
        }
        Spacer(modifier = Modifier.weight(1f))
        // Правая заглушка под ширину кнопки «назад» — VS строго по центру.
        Spacer(modifier = Modifier.width(40.dp))
    }
}

/** Финал матча: победитель, счёт, реванш и меню. */
@Composable
private fun DuelFinishedOverlay(
    finished: DuelState.Finished,
    onRematch: () -> Unit,
    onMenu: () -> Unit
) {
    val winnerAccent = if (finished.winnerIndex == 0) Player1Accent else Player2Accent
    val winnerName =
        if (finished.winnerIndex == 0) finished.player1Name else finished.player2Name

    Box(
        modifier = Modifier
            .fillMaxSize()
            .padding(WindowInsets.statusBars.asPaddingValues())
            .padding(WindowInsets.navigationBars.asPaddingValues())
            .padding(24.dp),
        contentAlignment = Alignment.Center
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(UiDefaults.CornerRadius))
                .background(AppColors.Card)
                .border(UiDefaults.BorderWidth, AppColors.Ink, RoundedCornerShape(UiDefaults.CornerRadius))
                .padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text(
                text = stringResource(R.string.duel_wins, winnerName),
                style = MaterialTheme.typography.headlineSmall,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = winnerAccent,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(16.dp))

            Text(
                text = stringResource(
                    R.string.duel_match_score,
                    finished.player1Score,
                    finished.player2Score
                ),
                style = MaterialTheme.typography.titleLarge,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink
            )

            Spacer(modifier = Modifier.height(24.dp))

            AppButton(
                text = stringResource(R.string.duel_rematch),
                onClick = onRematch,
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.ModeDuel,
                minHeight = 52.dp
            )

            Spacer(modifier = Modifier.height(12.dp))

            AppButton(
                text = stringResource(R.string.duel_menu),
                onClick = onMenu,
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.Card,
                minHeight = 52.dp
            )
        }
    }
}

/**
 * Акценты игроков: нижний — циан, верхний/бот — оранжевый.
 * Геттеры @Composable: цвета читаются из ресурсов.
 */
private val Player1Accent: Color
    @Composable get() = AppColors.AccentCyan
private val Player2Accent: Color
    @Composable get() = AppColors.AccentOrange
