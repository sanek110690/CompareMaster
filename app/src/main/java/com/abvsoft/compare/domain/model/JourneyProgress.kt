package com.abvsoft.compare.domain.model

import kotlinx.serialization.Serializable

@Serializable
data class JourneyProgress(
    val currentLevel: Int = 1,
    val maxUnlockedLevel: Int = 1,
    val starsPerLevel: Map<Int, Int> = emptyMap(),
    val completedLevels: Set<Int> = emptySet()
) {
    val totalStars: Int
        get() = starsPerLevel.values.sum()

    fun getStars(level: Int): Int = starsPerLevel[level] ?: 0
}

data class LevelConfig(
    val levelNumber: Int,
    val difficulty: Difficulty,
    val questionsCount: Int = 10,
    val requiredCorrect: Int = 6,
    val timeBonus: Int = 0
) {
    companion object {
        fun getAllLevels(): List<LevelConfig> = listOf(
            // Мир 1: Новичок (EASY)
            LevelConfig(1, Difficulty.EASY, 10, 6),
            LevelConfig(2, Difficulty.EASY, 10, 6),
            LevelConfig(3, Difficulty.EASY, 10, 6),
            LevelConfig(4, Difficulty.EASY, 10, 6),
            LevelConfig(5, Difficulty.EASY, 10, 6),
            LevelConfig(6, Difficulty.EASY, 10, 6),

            // Мир 2: Любитель (MEDIUM)
            LevelConfig(7, Difficulty.MEDIUM, 10, 6),
            LevelConfig(8, Difficulty.MEDIUM, 10, 6),
            LevelConfig(9, Difficulty.MEDIUM, 10, 6),
            LevelConfig(10, Difficulty.MEDIUM, 10, 6),
            LevelConfig(11, Difficulty.MEDIUM, 10, 6),
            LevelConfig(12, Difficulty.MEDIUM, 10, 6),

            // Мир 3: Знаток (HARD)
            LevelConfig(13, Difficulty.HARD, 10, 6),
            LevelConfig(14, Difficulty.HARD, 10, 6),
            LevelConfig(15, Difficulty.HARD, 10, 6),
            LevelConfig(16, Difficulty.HARD, 10, 6),
            LevelConfig(17, Difficulty.HARD, 10, 6),
            LevelConfig(18, Difficulty.HARD, 10, 6),

            // Мир 4: Эксперт (EXPERT)
            LevelConfig(19, Difficulty.EXPERT, 10, 6),
            LevelConfig(20, Difficulty.EXPERT, 10, 6),
            LevelConfig(21, Difficulty.EXPERT, 10, 6),
            LevelConfig(22, Difficulty.EXPERT, 10, 6),
            LevelConfig(23, Difficulty.EXPERT, 10, 6),
            LevelConfig(24, Difficulty.EXPERT, 10, 6),

            // Мир 5: Легенда (смешанный — но в LevelConfig пока одна сложность на уровень)
            LevelConfig(25, Difficulty.EXPERT, 10, 7),
            LevelConfig(26, Difficulty.EXPERT, 10, 7),
            LevelConfig(27, Difficulty.EXPERT, 10, 7),
            LevelConfig(28, Difficulty.EXPERT, 10, 7),
            LevelConfig(29, Difficulty.EXPERT, 10, 7),
            LevelConfig(30, Difficulty.EXPERT, 10, 7),
        )
    }
}

data class LevelResult(
    val levelNumber: Int,
    val stars: Int,
    val correctAnswers: Int,
    val totalQuestions: Int,
    val score: Int,
    val timeSpent: Long
)