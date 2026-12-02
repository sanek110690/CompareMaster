package com.abvsoft.compare.presentation.component

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.data.local.datastore.SettingsDataStore
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * Селектор сложности: 4 сложности в ряд (Лёгкий / Средний / Сложный / Эксперт),
 * под ними «Микс» во всю ширину. «Микс» (0) — вопросы вперемешку и адаптив
 * в Выживании; 1–4 — явный выбор. Две строки нужны, чтобы русские названия
 * помещались на узких экранах (360 dp).
 *
 * Выбранный чип — кислотный (цвет сложности), невыбранный — белый.
 */
@Composable
fun DifficultySelector(
    selectedDifficulty: Int,
    onDifficultySelected: (Int) -> Unit,
    modifier: Modifier = Modifier
) {
    val difficulties = listOf(
        1 to R.string.difficulty_easy,
        2 to R.string.difficulty_medium,
        3 to R.string.difficulty_hard,
        4 to R.string.difficulty_expert
    )

    Column(
        modifier = modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(8.dp)
    ) {
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            difficulties.forEach { (value, labelRes) ->
                DifficultyChip(
                    label = stringResource(labelRes),
                    isSelected = selectedDifficulty == value,
                    selectedColor = when (value) {
                        1 -> AppColors.DifficultyEasy
                        2 -> AppColors.DifficultyMedium
                        3 -> AppColors.DifficultyHard
                        else -> AppColors.DifficultyExpert
                    },
                    onClick = { onDifficultySelected(value) },
                    modifier = Modifier.weight(1f)
                )
            }
        }

        DifficultyChip(
            label = stringResource(R.string.difficulty_mix),
            isSelected = selectedDifficulty == SettingsDataStore.DIFFICULTY_MIX,
            selectedColor = AppColors.AccentCyan,
            onClick = { onDifficultySelected(SettingsDataStore.DIFFICULTY_MIX) },
            modifier = Modifier.fillMaxWidth()
        )
    }
}

@Composable
private fun DifficultyChip(
    label: String,
    isSelected: Boolean,
    selectedColor: Color,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    val interactionSource = remember { MutableInteractionSource() }

    Box(
        modifier = modifier
            .then(
                if (isSelected) {
                    Modifier.appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
                } else {
                    Modifier
                }
            )
            .border(
                width = if (isSelected) UiDefaults.BorderWidth else 1.dp,
                color = if (isSelected) AppColors.Ink else AppColors.InkFaint.copy(alpha = 0.5f),
                shape = shape
            )
            .background(
                color = if (isSelected) selectedColor else AppColors.Card,
                shape = shape
            )
            .clickable(
                interactionSource = interactionSource,
                indication = null
            ) { onClick() }
            .padding(horizontal = 4.dp, vertical = 9.dp),
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = label,
            fontSize = 11.sp,
            lineHeight = 13.sp,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            color = if (isSelected) AppColors.Ink else AppColors.InkSoft,
            maxLines = 1,
            textAlign = TextAlign.Center
        )
    }
}
