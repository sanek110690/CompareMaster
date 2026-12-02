package com.abvsoft.compare.presentation.component

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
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
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * Жанры музыки: названия по порядку, как в JSON и DB.
 */
val ALL_GENRES = listOf(
    "rock", "metal", "pop", "hiphop", "electronic", "jazz"
)

/**
 * Человеческое название жанра по id (возвращает id ресурса строки).
 */
fun genreLabelRes(genreId: String): Int = when (genreId) {
    "rock" -> R.string.genre_rock
    "metal" -> R.string.genre_metal
    "pop" -> R.string.genre_pop
    "hiphop" -> R.string.genre_hiphop
    "electronic" -> R.string.genre_electronic
    "jazz" -> R.string.genre_jazz
    else -> R.string.genres_all
}

/**
 * Селектор жанров: «Все стили» + 6 жанров в 2 ряда по 3,
 * множественный выбор (таб — переключает).
 *
 * Храним список выбранных genreId (пустой = все).
 * «Все стили» — кнопка-сброс.
 */
@Composable
fun GenreSelector(
    selectedGenres: List<String>,
    onGenresChanged: (List<String>) -> Unit,
    modifier: Modifier = Modifier
) {
    val isAll = selectedGenres.isEmpty()

    Column(
        modifier = modifier.fillMaxWidth(),
        verticalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        // «Все стили» — сброс
        GenreChip(
            label = stringResource(R.string.genres_all),
            isSelected = isAll,
            onClick = { onGenresChanged(emptyList()) },
            modifier = Modifier.fillMaxWidth()
        )

        // Два ряда по 3 жанра
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            ALL_GENRES.take(3).forEach { genreId ->
                GenreChip(
                    label = stringResource(genreLabelRes(genreId)),
                    isSelected = genreId in selectedGenres,
                    onClick = {
                        val updated = if (genreId in selectedGenres) {
                            selectedGenres - genreId
                        } else {
                            selectedGenres + genreId
                        }
                        onGenresChanged(if (updated.isEmpty()) emptyList() else updated)
                    },
                    modifier = Modifier.weight(1f)
                )
            }
        }
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            ALL_GENRES.drop(3).forEach { genreId ->
                GenreChip(
                    label = stringResource(genreLabelRes(genreId)),
                    isSelected = genreId in selectedGenres,
                    onClick = {
                        val updated = if (genreId in selectedGenres) {
                            selectedGenres - genreId
                        } else {
                            selectedGenres + genreId
                        }
                        onGenresChanged(if (updated.isEmpty()) emptyList() else updated)
                    },
                    modifier = Modifier.weight(1f)
                )
            }
        }
    }
}

@Composable
private fun GenreChip(
    label: String,
    isSelected: Boolean,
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
                color = if (isSelected) AppColors.AccentYellow else AppColors.Card,
                shape = shape
            )
            .clickable(
                interactionSource = interactionSource,
                indication = null
            ) { onClick() }
            .padding(horizontal = 6.dp, vertical = 10.dp),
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