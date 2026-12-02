package com.abvsoft.compare.presentation.screen.game

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.core.theme.*

@Composable
fun CompareGameScreen(
    onGameComplete: () -> Unit,
    onBackPressed: () -> Unit
) {
    data class Entity(val name: String, val attribute: String, val value: String)
    data class Round(val left: Entity, val right: Entity, val question: String)

    val rounds = remember {
        listOf(
            Round(Entity("Слон", "Вес", "6000 кг"), Entity("Жираф", "Вес", "800 кг"), "Кто тяжелее?"),
            Round(Entity("Гепард", "Скорость", "112 км/ч"), Entity("Лев", "Скорость", "80 км/ч"), "Кто быстрее?"),
            Round(Entity("Кит", "Длина", "30 м"), Entity("Акула", "Длина", "12 м"), "Кто длиннее?"),
            Round(Entity("Черепаха", "Возраст", "150 лет"), Entity("Попугай", "Возраст", "50 лет"), "Кто живёт дольше?"),
            Round(Entity("Страус", "Рост", "2.7 м"), Entity("Пингвин", "Рост", "1.1 м"), "Кто выше?"),
        )
    }

    var currentRound by remember { mutableIntStateOf(0) }
    var score by remember { mutableIntStateOf(0) }
    var selected by remember { mutableIntStateOf(-1) }
    var showResult by remember { mutableStateOf(false) }

    val round = rounds[currentRound]

    val leftAlpha by animateFloatAsState(
        targetValue = if (selected == -1 || selected == 0) 1f else 0.4f,
        animationSpec = tween(300)
    )
    val rightAlpha by animateFloatAsState(
        targetValue = if (selected == -1 || selected == 1) 1f else 0.4f,
        animationSpec = tween(300)
    )

    LaunchedEffect(currentRound) {
        selected = -1; showResult = false
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppBg)
    ) {
        Column(
            modifier = Modifier.fillMaxSize().padding(20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            // Верхняя строка
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    text = "← Назад",
                    style = MaterialTheme.typography.labelLarge,
                    color = AppAccent,
                    modifier = Modifier.clickable(onClick = onBackPressed)
                )
                Box(
                    modifier = Modifier
                        .background(AppSurface, RoundedCornerShape(8.dp))
                        .padding(horizontal = 12.dp, vertical = 4.dp)
                ) {
                    Text(
                        text = "$score",
                        style = MaterialTheme.typography.labelLarge,
                        color = AppAccentDark
                    )
                }
            }

            Spacer(Modifier.height(16.dp))

            // Вопрос — плашка
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .background(AppAccent, RoundedCornerShape(8.dp))
                    .padding(vertical = 12.dp)
            ) {
                Text(
                    text = round.question,
                    style = MaterialTheme.typography.headlineMedium.copy(
                        color = CardBg, textAlign = TextAlign.Center
                    ),
                    modifier = Modifier.fillMaxWidth()
                )
            }

            Spacer(Modifier.height(20.dp))

            // Две карточки
            Row(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                CompareCard(
                    name = round.left.name,
                    attribute = round.left.attribute,
                    value = round.left.value,
                    alpha = leftAlpha,
                    isWinner = showResult && selected == 0,
                    onClick = { if (selected == -1) { selected = 0; score++; showResult = true } },
                    modifier = Modifier.weight(1f)
                )

                // vs
                Box(
                    modifier = Modifier
                        .width(40.dp)
                        .fillMaxHeight(),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = "VS",
                        style = MaterialTheme.typography.labelLarge.copy(
                            color = AppInkMuted, fontSize = 18.sp
                        )
                    )
                }

                CompareCard(
                    name = round.right.name,
                    attribute = round.right.attribute,
                    value = round.right.value,
                    alpha = rightAlpha,
                    isWinner = showResult && selected == 1,
                    onClick = { if (selected == -1) { selected = 1; score++; showResult = true } },
                    modifier = Modifier.weight(1f)
                )
            }

            Spacer(Modifier.height(12.dp))

            // Прогресс
            Text(
                text = "Раунд ${currentRound + 1} / ${rounds.size}",
                style = MaterialTheme.typography.bodySmall,
                color = AppInkMuted
            )

            Spacer(Modifier.height(12.dp))

            // Кнопка далее
            if (showResult) {
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(52.dp)
                        .shadow(4.dp, RoundedCornerShape(8.dp))
                        .background(AppAccent, RoundedCornerShape(8.dp))
                        .clickable {
                            if (currentRound + 1 >= rounds.size) onGameComplete()
                            else currentRound++
                        }
                        .padding(12.dp),
                    contentAlignment = Alignment.Center
                ) {
                    Text(
                        text = if (currentRound + 1 >= rounds.size) "Закончить" else "Далее",
                        style = MaterialTheme.typography.labelLarge.copy(
                            color = CardBg, fontSize = 18.sp, letterSpacing = 2.sp
                        )
                    )
                }
            }
        }
    }
}

@Composable
private fun CompareCard(
    name: String,
    attribute: String,
    value: String,
    alpha: Float,
    isWinner: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val borderColor by animateColorAsState(
        targetValue = if (isWinner) AppCorrect else AppDivider,
        animationSpec = tween(300)
    )

    Box(
        modifier = modifier
            .fillMaxHeight()
            .alpha(alpha)
            .shadow(4.dp, RoundedCornerShape(12.dp))
            .background(CardBg, RoundedCornerShape(12.dp))
            .border(2.dp, borderColor, RoundedCornerShape(12.dp))
            .clickable(enabled = !isWinner && alpha > 0.5f, onClick = onClick)
            .padding(16.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxSize(),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Spacer(Modifier.weight(0.2f))

            // Имя
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .background(AppSurface, RoundedCornerShape(6.dp))
                    .padding(vertical = 8.dp),
                contentAlignment = Alignment.Center
            ) {
                Text(
                    text = name.uppercase(),
                    style = MaterialTheme.typography.titleLarge.copy(
                        fontSize = 16.sp, letterSpacing = 2.sp
                    )
                )
            }

            Spacer(Modifier.weight(0.2f))

            Text(
                text = attribute,
                style = MaterialTheme.typography.bodySmall,
                color = AppInkMuted
            )
            Spacer(Modifier.height(4.dp))
            Text(
                text = value,
                style = MaterialTheme.typography.titleMedium.copy(fontSize = 24.sp)
            )

            Spacer(Modifier.weight(0.2f))

            // Кнопка выбора
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(40.dp)
                    .background(
                        if (isWinner) AppCorrect else AppSurface,
                        RoundedCornerShape(8.dp)
                    )
                    .padding(8.dp),
                contentAlignment = Alignment.Center
            ) {
                Text(
                    text = if (isWinner) "✓ Верно!" else "Выбрать",
                    style = MaterialTheme.typography.labelLarge.copy(
                        color = if (isWinner) CardBg else AppAccent,
                        fontSize = 13.sp
                    )
                )
            }
        }
    }
}