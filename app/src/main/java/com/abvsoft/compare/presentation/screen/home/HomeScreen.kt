package com.abvsoft.compare.presentation.screen.home

import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.*

/**
 * HomeScreen — кэжуал-стиль как в казуалках:
 * тёплый фон, круглые кнопки-события по бокам с таймерами/бейджами,
 * большая кнопка ИГРАТЬ по центру.
 */
@Composable
fun HomeScreen(
    onPlayClick: () -> Unit,
    onDailyClick: () -> Unit,
    onWheelClick: () -> Unit,
    onHolidayClick: () -> Unit,
    onHalloweenClick: () -> Unit,
    onSpaceWeekClick: () -> Unit,
    onValentinesClick: () -> Unit,
    onWomensDayClick: () -> Unit,
    onVictoryDayClick: () -> Unit,
    onSettingsClick: () -> Unit,
    onStatisticsClick: () -> Unit,
    onAchievementsClick: () -> Unit,
    onSecondAttemptClick: (String) -> Unit
) {
    Box(modifier = Modifier.fillMaxSize()) {
        // Фон: тёплая бумага, мягкое свечение и контурные фигуры.
        HomeBackground()

        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 24.dp, vertical = 16.dp)
        ) {
            Spacer(Modifier.weight(0.25f))

            // ── Название игры ────────────────────────
            Text(
                text = "COMPARE",
                style = MaterialTheme.typography.headlineLarge.copy(fontSize = 36.sp),
                color = AppInk,
                modifier = Modifier.align(Alignment.CenterHorizontally)
            )
            Text(
                text = "MASTER",
                style = MaterialTheme.typography.headlineLarge.copy(
                    fontSize = 36.sp,
                    color = AppAccent
                ),
                modifier = Modifier.align(Alignment.CenterHorizontally)
            )

            Spacer(Modifier.weight(0.25f))

            // ── Боковые кнопки + PLAY по центру ──────
            Row(
                modifier = Modifier.fillMaxWidth(),
                verticalAlignment = Alignment.CenterVertically
            ) {
                // ── ЛЕВАЯ колонка: колесо, день, события ──
                Column(
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(14.dp)
                ) {
                    SideButton(
                        emoji = "🎡",
                        label = stringResource(R.string.home_tab_wheel),
                        badge = null,
                        onClick = onWheelClick
                    )
                    SideButton(
                        emoji = "⭐",
                        label = stringResource(R.string.home_tab_daily),
                        badge = null,
                        onClick = onDailyClick
                    )
                    SideButton(
                        emoji = "🎄",
                        label = stringResource(R.string.home_tab_events),
                        badge = "!",
                        onClick = onHolidayClick
                    )
                }

                Spacer(Modifier.weight(1f))

                // ── ЦЕНТР: иконка игры + кнопка ИГРАТЬ ──
                Column(
                    horizontalAlignment = Alignment.CenterHorizontally
                ) {
                    // Знак игры: монограмма VS в цветах палитры.
                    // Заменится растровым лого, когда появится.
                    Box(
                        modifier = Modifier
                            .size(96.dp)
                            .shadow(8.dp, RoundedCornerShape(24.dp))
                            .background(
                                brush = Brush.verticalGradient(
                                    listOf(AppAccentLight, AppAccent)
                                ),
                                shape = RoundedCornerShape(24.dp)
                            )
                            .border(2.dp, AppGold, RoundedCornerShape(24.dp)),
                        contentAlignment = Alignment.Center
                    ) {
                        Text(
                            text = "VS",
                            color = AppGold,
                            fontSize = 38.sp,
                            fontWeight = FontWeight.Black,
                            letterSpacing = 2.sp
                        )
                    }

                    Spacer(Modifier.height(20.dp))

                    // Кнопка ИГРАТЬ
                    Box(
                        modifier = Modifier
                            .size(130.dp)
                            .shadow(
                                elevation = 10.dp,
                                shape = CircleShape,
                                ambientColor = Color(0x66000000),
                                spotColor = Color(0x99B8860B)
                            )
                            .background(
                                brush = Brush.verticalGradient(
                                    listOf(AppGoldLight, AppGold)
                                ),
                                shape = CircleShape
                            )
                            .border(4.dp, Color.White, CircleShape)
                            .clickable(onClick = onPlayClick),
                        contentAlignment = Alignment.Center
                    ) {
                        Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            Text(text = "🎮", fontSize = 32.sp)
                            Spacer(Modifier.height(4.dp))
                            Text(
                                text = stringResource(R.string.play_button),
                                style = MaterialTheme.typography.labelLarge.copy(
                                    fontSize = 18.sp,
                                    color = AppInk
                                )
                            )
                        }
                    }
                }

                Spacer(Modifier.weight(1f))

                // ── ПРАВАЯ колонка: настройки, стат, ачивки ──
                Column(
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.spacedBy(14.dp)
                ) {
                    SideButton(
                        emoji = "⚙️",
                        label = stringResource(R.string.settings_button),
                        badge = null,
                        onClick = onSettingsClick
                    )
                    SideButton(
                        emoji = "📊",
                        label = stringResource(R.string.statistics_button),
                        badge = null,
                        onClick = onStatisticsClick
                    )
                    SideButton(
                        emoji = "🏆",
                        label = stringResource(R.string.achievements_button),
                        badge = null,
                        onClick = onAchievementsClick
                    )
                }
            }

            Spacer(Modifier.weight(0.3f))
        }
    }
}

/**
 * Фон главного экрана: тёплый бумажный градиент, медленно пульсирующее
 * золотое свечение за центральной кнопкой и контурные фигуры по краям —
 * тот же приём, что в Quiz Master (DecorShapes), но в палитре «книги рекордов».
 */
@Composable
private fun HomeBackground() {
    val transition = rememberInfiniteTransition(label = "homeBg")
    val glow by transition.animateFloat(
        initialValue = 0.10f,
        targetValue = 0.24f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 4200, easing = FastOutSlowInEasing),
            repeatMode = RepeatMode.Reverse
        ),
        label = "glow"
    )

    Box(modifier = Modifier.fillMaxSize()) {
        // Бумага: тёплый градиент сверху вниз.
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(
                    Brush.verticalGradient(
                        listOf(Color(0xFFFAF6EC), Color(0xFFF6EEDC), Color(0xFFEFE3C9))
                    )
                )
        )

        // Золотое свечение за кнопкой ИГРАТЬ — «прожектор» на книгу.
        Box(
            modifier = Modifier
                .size(380.dp)
                .align(Alignment.Center)
                .offset(y = 40.dp)
                .graphicsLayer { alpha = glow }
                .background(
                    Brush.radialGradient(
                        listOf(AppGold, AppGold.copy(alpha = 0f))
                    ),
                    CircleShape
                )
        )

        // ── Контурные фигуры ────────────────────────────────────────────
        // Скруглённый квадрат сверху справа.
        Box(
            modifier = Modifier
                .size(170.dp)
                .align(Alignment.TopEnd)
                .offset(x = 70.dp, y = (-60).dp)
                .rotate(-14f)
                .border(2.dp, AppInk.copy(alpha = 0.07f), RoundedCornerShape(34.dp))
        )

        // Кольцо сверху слева.
        Box(
            modifier = Modifier
                .size(110.dp)
                .align(Alignment.TopStart)
                .offset(x = (-38).dp, y = 40.dp)
                .border(2.dp, AppGold.copy(alpha = 0.22f), CircleShape)
        )

        // Золотой круг снизу слева.
        Box(
            modifier = Modifier
                .size(96.dp)
                .align(Alignment.BottomStart)
                .offset(x = (-28).dp, y = (-24).dp)
                .background(AppGold.copy(alpha = 0.14f), CircleShape)
        )

        // Синее кольцо снизу справа.
        Box(
            modifier = Modifier
                .size(190.dp)
                .align(Alignment.BottomEnd)
                .offset(x = 56.dp, y = 52.dp)
                .border(2.dp, AppAccent.copy(alpha = 0.10f), CircleShape)
        )

        // Сиреневая плашка слева — тонкий цветовой акцент.
        Box(
            modifier = Modifier
                .size(84.dp)
                .align(Alignment.CenterStart)
                .offset(x = (-40).dp, y = (-90).dp)
                .rotate(16f)
                .background(AppAccentLight.copy(alpha = 0.10f), RoundedCornerShape(22.dp))
        )
    }
}

/**
 * Круглая кэжуал-кнопка: белый круг с эмодзи, подпись снизу,
 * опциональный бейдж (восклицательный знак / таймер).
 */
@Composable
private fun SideButton(
    emoji: String,
    label: String,
    badge: String?,
    onClick: () -> Unit
) {
    Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Box {
            Box(
                modifier = Modifier
                    .size(54.dp)
                    .shadow(
                        elevation = 6.dp,
                        shape = CircleShape,
                        ambientColor = Color(0x33000000),
                        spotColor = Color(0x40000000)
                    )
                    .background(CardBg, CircleShape)
                    .border(2.dp, AppGold, CircleShape)
                    .clickable(onClick = onClick),
                contentAlignment = Alignment.Center
            ) {
                Text(text = emoji, fontSize = 26.sp)
            }
            // Бейдж
            if (badge != null) {
                Box(
                    modifier = Modifier
                        .align(Alignment.TopEnd)
                        .size(18.dp)
                        .background(Color(0xFFE53935), CircleShape),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = badge,
                        color = Color.White,
                        fontSize = 11.sp,
                        fontWeight = FontWeight.Bold
                    )
                }
            }
        }
        Spacer(Modifier.height(2.dp))
        Text(
            text = label,
            fontSize = 10.sp,
            color = AppInk,
            textAlign = TextAlign.Center,
            fontWeight = FontWeight.Medium
        )
    }
}