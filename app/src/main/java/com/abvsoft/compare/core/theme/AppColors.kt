package com.abvsoft.compare.core.theme

import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.colorResource
import com.abvsoft.compare.R

/**
 * Цвета приложения: тёплая бумага, чернильные обводки и кислотные акценты.
 * Все значения читаются из res/values/colors.xml — хардкода в UI нет.
 */
object AppColors {

    // Поверхности
    val Paper: Color
        @Composable get() = colorResource(R.color.paper)
    val PaperDark: Color
        @Composable get() = colorResource(R.color.paper_dark)
    val Card: Color
        @Composable get() = colorResource(R.color.card)

    // Чернила: обводки, тени, текст
    val Ink: Color
        @Composable get() = colorResource(R.color.ink)
    val InkSoft: Color
        @Composable get() = colorResource(R.color.ink_soft)
    val InkFaint: Color
        @Composable get() = colorResource(R.color.ink_faint)

    // Кислотные акценты
    val AccentYellow: Color
        @Composable get() = colorResource(R.color.accent_yellow)
    val AccentPink: Color
        @Composable get() = colorResource(R.color.accent_pink)
    val AccentCyan: Color
        @Composable get() = colorResource(R.color.accent_cyan)
    val AccentPurple: Color
        @Composable get() = colorResource(R.color.accent_purple)
    val AccentOrange: Color
        @Composable get() = colorResource(R.color.accent_orange)

    // Игровая семантика
    val Correct: Color
        @Composable get() = colorResource(R.color.correct)
    val Wrong: Color
        @Composable get() = colorResource(R.color.wrong)
    val Gold: Color
        @Composable get() = colorResource(R.color.gold)

    // Сложность
    val DifficultyEasy: Color
        @Composable get() = colorResource(R.color.difficulty_easy)
    val DifficultyMedium: Color
        @Composable get() = colorResource(R.color.difficulty_medium)
    val DifficultyHard: Color
        @Composable get() = colorResource(R.color.difficulty_hard)
    val DifficultyExpert: Color
        @Composable get() = colorResource(R.color.difficulty_expert)

    // Режимы
    val ModeClassic: Color
        @Composable get() = colorResource(R.color.mode_classic)
    val ModeTime: Color
        @Composable get() = colorResource(R.color.mode_time)
    val ModeSurvival: Color
        @Composable get() = colorResource(R.color.mode_survival)
    val ModePerfect: Color
        @Composable get() = colorResource(R.color.mode_perfect)
    val ModeJourney: Color
        @Composable get() = colorResource(R.color.mode_journey)
    val ModeAllIn: Color
        @Composable get() = colorResource(R.color.mode_all_in)
    val ModeDuel: Color
        @Composable get() = colorResource(R.color.mode_duel)
}
