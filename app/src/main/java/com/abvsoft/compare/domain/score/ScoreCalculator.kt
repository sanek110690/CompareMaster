package com.abvsoft.compare.domain.score

import com.abvsoft.compare.domain.model.Difficulty
import com.abvsoft.compare.domain.model.GameMode

object ScoreCalculator {

    private const val BASE_POINTS = 10
    private const val DIFFICULTY_STEP = 0.5
    private const val STREAK_STEP = 0.1
    private const val MAX_STREAK_MULTIPLIER = 2.0
    private const val PERFECT_GAME_BONUS = 50

    /**
     * @param mode режим игры (на будущее, если захочешь разные базы)
     * @param difficulty сложность вопроса
     * @param streak текущая серия правильных ответов (включая этот)
     * @return количество очков за правильный ответ
     */
    fun calculate(
        mode: GameMode,
        difficulty: Difficulty,
        streak: Int
    ): Int {
        val difficultyMultiplier =
            1.0 + (difficulty.value - 1).coerceIn(0, 3) * DIFFICULTY_STEP

        return (BASE_POINTS * difficultyMultiplier * streakMultiplier(streak)).toInt()
    }

    /**
     * Множитель за серию правильных ответов: 1.0 → 2.0 (шаг 0.1, упор на 11-м ответе).
     * Вынесен отдельно, чтобы UI (combo-метр) показывал ровно то, что начисляется.
     */
    fun streakMultiplier(streak: Int): Double =
        (1.0 + (streak - 1).coerceIn(0, 10) * STREAK_STEP)
            .coerceAtMost(MAX_STREAK_MULTIPLIER)

    fun perfectGameBonus(): Int = PERFECT_GAME_BONUS
}