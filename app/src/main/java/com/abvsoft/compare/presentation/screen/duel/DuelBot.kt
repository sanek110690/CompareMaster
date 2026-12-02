package com.abvsoft.compare.presentation.screen.duel

import androidx.annotation.StringRes
import com.abvsoft.compare.R

/**
 * Профили бота для «Дуэли» против приложения. Сложность задаёт два числа:
 * как долго бот «думает» (диапазон задержки) и как часто попадает
 * (вероятность верного ответа). Имена ботов — звериные: от медленного
 * к молниеносному.
 *
 * [difficultyValue] едет аргументом маршрута [com.abvsoft.compare.core.navigation.Screen.Duel]
 * (1..3); 0 означает дуэль вдвоём, без бота.
 */
enum class DuelBot(
    val difficultyValue: Int,
    @param:StringRes val nameResId: Int,
    @param:StringRes val descriptionResId: Int,
    /** Минимальное «раздумье» бота, мс. */
    val minDelayMillis: Long,
    /** Максимальное «раздумье» бота, мс (меньше тайм-аута вопроса). */
    val maxDelayMillis: Long,
    /** Вероятность верного ответа, 0..1. */
    val accuracy: Double
) {
    EASY(
        difficultyValue = 1,
        nameResId = R.string.duel_bot_name_turtle,
        descriptionResId = R.string.duel_bot_easy_desc,
        minDelayMillis = 6_000L,
        maxDelayMillis = 14_000L,
        accuracy = 0.45
    ),
    MEDIUM(
        difficultyValue = 2,
        nameResId = R.string.duel_bot_name_owl,
        descriptionResId = R.string.duel_bot_medium_desc,
        minDelayMillis = 4_000L,
        maxDelayMillis = 9_000L,
        accuracy = 0.65
    ),
    HARD(
        difficultyValue = 3,
        nameResId = R.string.duel_bot_name_falcon,
        descriptionResId = R.string.duel_bot_hard_desc,
        minDelayMillis = 2_500L,
        maxDelayMillis = 6_000L,
        accuracy = 0.85
    );

    companion object {
        fun fromDifficultyValue(value: Int): DuelBot? =
            entries.find { it.difficultyValue == value }
    }
}
