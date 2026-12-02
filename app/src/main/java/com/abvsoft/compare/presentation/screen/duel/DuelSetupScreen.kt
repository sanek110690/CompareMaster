package com.abvsoft.compare.presentation.screen.duel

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
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.presentation.component.ui.AppBackButton
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.screen.menu.MainMenuViewModel

/**
 * Настройка «Дуэли»: вариант матча (вдвоём за одним экраном или против
 * бота), имена игроков и сложность бота. Сложность вопросов — общая
 * из настроек приложения. Пустые имена заменяются дефолтными в ViewModel.
 */
@Composable
fun DuelSetupScreen(
    onStart: (player1: String, player2: String, botDifficulty: Int) -> Unit,
    onBackPressed: () -> Unit,
    viewModel: MainMenuViewModel = hiltViewModel()
) {
    val defaultName1 = stringResource(R.string.duel_player_default_1)
    val defaultName2 = stringResource(R.string.duel_player_default_2)

    var variant by remember { mutableStateOf(DuelVariant.HOTSEAT) }
    var name1 by remember { mutableStateOf(defaultName1) }
    var name2 by remember { mutableStateOf(defaultName2) }
    var botDifficulty by remember {
        mutableIntStateOf(DuelBot.MEDIUM.difficultyValue)
    }

    val player1Accent = AppColors.AccentCyan
    val player2Accent = AppColors.AccentOrange

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 20.dp)
        ) {
            // Шапка
            Row(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(top = 16.dp, bottom = 20.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                AppBackButton(onClick = {
                    viewModel.playClickSound()
                    onBackPressed()
                })
                Spacer(modifier = Modifier.width(12.dp))
                Text(
                    text = stringResource(R.string.mode_duel),
                    style = MaterialTheme.typography.headlineMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
            }

            // Вариант матча
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                VariantCard(
                    title = stringResource(R.string.duel_variant_hotseat),
                    subtitle = stringResource(R.string.duel_variant_hotseat_desc),
                    accent = player1Accent,
                    selected = variant == DuelVariant.HOTSEAT,
                    onClick = {
                        viewModel.playClickSound()
                        variant = DuelVariant.HOTSEAT
                    },
                    modifier = Modifier.weight(1f)
                )
                VariantCard(
                    title = stringResource(R.string.duel_variant_bot),
                    subtitle = stringResource(R.string.duel_variant_bot_desc),
                    accent = player2Accent,
                    selected = variant == DuelVariant.BOT,
                    onClick = {
                        viewModel.playClickSound()
                        variant = DuelVariant.BOT
                    },
                    modifier = Modifier.weight(1f)
                )
            }

            Spacer(modifier = Modifier.height(16.dp))

            if (variant == DuelVariant.HOTSEAT) {
                // Вдвоём: имена обоих игроков.
                DuelNameField(
                    label = stringResource(R.string.duel_player_default_1),
                    name = name1,
                    accent = player1Accent,
                    onNameChange = { if (it.length <= MAX_NAME_LENGTH) name1 = it }
                )
                Spacer(modifier = Modifier.height(12.dp))
                DuelNameField(
                    label = stringResource(R.string.duel_player_default_2),
                    name = name2,
                    accent = player2Accent,
                    onNameChange = { if (it.length <= MAX_NAME_LENGTH) name2 = it }
                )
            } else {
                // Против бота: своё имя + выбор соперника.
                DuelNameField(
                    label = stringResource(R.string.duel_your_name),
                    name = name1,
                    accent = player1Accent,
                    onNameChange = { if (it.length <= MAX_NAME_LENGTH) name1 = it }
                )

                Spacer(modifier = Modifier.height(14.dp))

                Text(
                    text = stringResource(R.string.duel_bot_title),
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
                Spacer(modifier = Modifier.height(8.dp))

                DuelBot.entries.forEach { bot ->
                    BotCard(
                        bot = bot,
                        selected = botDifficulty == bot.difficultyValue,
                        onClick = {
                            viewModel.playClickSound()
                            botDifficulty = bot.difficultyValue
                        }
                    )
                    Spacer(modifier = Modifier.height(8.dp))
                }
            }

            Spacer(modifier = Modifier.weight(1f))

            // Правила
            AppCard(
                modifier = Modifier.fillMaxWidth(),
                contentPadding = PaddingValues(16.dp)
            ) {
                Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                    Text(
                        text = stringResource(R.string.duel_rules_title),
                        style = MaterialTheme.typography.titleSmall,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Ink
                    )
                    DuelRuleLine(stringResource(R.string.duel_rule_first))
                    DuelRuleLine(stringResource(R.string.duel_rule_wrong))
                    DuelRuleLine(stringResource(R.string.duel_rule_time))
                    DuelRuleLine(
                        stringResource(R.string.duel_rule_target, GameMode.DUEL_TARGET_SCORE)
                    )
                }
            }

            Spacer(modifier = Modifier.height(16.dp))

            // Старт
            AppButton(
                text = stringResource(R.string.duel_start),
                onClick = {
                    viewModel.playClickSound()
                    val botValue = if (variant == DuelVariant.BOT) botDifficulty else 0
                    onStart(name1.trim(), name2.trim(), botValue)
                },
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.ModeDuel,
                minHeight = 54.dp
            )

            Spacer(modifier = Modifier.height(16.dp))
        }
    }
}

/** Вариант матча: «вдвоём» или «против бота» — две карточки-переключателя. */
@Composable
private fun VariantCard(
    title: String,
    subtitle: String,
    accent: Color,
    selected: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val borderColor = if (selected) accent else AppColors.PaperDark

    Box(
        modifier = modifier
            .clip(RoundedCornerShape(UiDefaults.CornerRadius))
            .border(UiDefaults.BorderWidth, borderColor, RoundedCornerShape(UiDefaults.CornerRadius))
    ) {
        AppCard(
            modifier = Modifier.fillMaxWidth(),
            onClick = onClick,
            contentPadding = PaddingValues(12.dp)
        ) {
            Column {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(
                        modifier = Modifier
                            .size(12.dp)
                            .clip(CircleShape)
                            .background(if (selected) accent else AppColors.PaperDark)
                    )
                    Spacer(modifier = Modifier.width(8.dp))
                    Text(
                        text = title,
                        style = MaterialTheme.typography.titleSmall,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.Ink,
                        maxLines = 1
                    )
                }
                Text(
                    text = subtitle,
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    modifier = Modifier.padding(top = 4.dp),
                    maxLines = 2
                )
            }
        }
    }
}

/** Поле имени игрока: цветная точка варианта + ограничение длины. */
@Composable
private fun DuelNameField(
    label: String,
    name: String,
    accent: Color,
    onNameChange: (String) -> Unit
) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        Box(
            modifier = Modifier
                .size(14.dp)
                .clip(CircleShape)
                .background(accent)
        )
        Spacer(modifier = Modifier.width(12.dp))
        OutlinedTextField(
            value = name,
            onValueChange = onNameChange,
            modifier = Modifier.weight(1f),
            singleLine = true,
            label = { Text(label) },
            textStyle = MaterialTheme.typography.bodyLarge.copy(
                fontWeight = FontWeight.Bold,
                fontFamily = Nunito,
                color = AppColors.Ink
            ),
            shape = RoundedCornerShape(UiDefaults.CornerRadius),
            colors = OutlinedTextFieldDefaults.colors(
                focusedBorderColor = accent,
                unfocusedBorderColor = AppColors.PaperDark,
                cursorColor = accent
            )
        )
    }
}

/** Карточка бота: имя, характер и точка выбранного уровня. */
@Composable
private fun BotCard(
    bot: DuelBot,
    selected: Boolean,
    onClick: () -> Unit
) {
    val accent = AppColors.AccentOrange

    AppCard(
        modifier = Modifier.fillMaxWidth(),
        onClick = onClick,
        contentPadding = PaddingValues(
            horizontal = 14.dp, vertical = 10.dp
        )
    ) {
        Row(modifier = Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            Box(
                modifier = Modifier
                    .size(18.dp)
                    .clip(CircleShape)
                    .border(
                        UiDefaults.BorderWidth,
                        AppColors.Ink,
                        CircleShape
                    )
                    .background(if (selected) accent else AppColors.Card)
            )
            Spacer(modifier = Modifier.width(12.dp))
            Column(modifier = Modifier.weight(1f)) {
                Text(
                    text = stringResource(bot.nameResId),
                    style = MaterialTheme.typography.titleSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
                Text(
                    text = stringResource(bot.descriptionResId),
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    maxLines = 1
                )
            }
        }
    }
}

/** Строка правил с буллетом. */
@Composable
private fun DuelRuleLine(text: String) {
    Text(
        text = "• $text",
        fontSize = 14.sp,
        lineHeight = 20.sp,
        fontFamily = Nunito,
        fontWeight = FontWeight.Bold,
        color = AppColors.InkSoft,
        textAlign = TextAlign.Start
    )
}

private const val MAX_NAME_LENGTH = 16

private enum class DuelVariant { HOTSEAT, BOT }
