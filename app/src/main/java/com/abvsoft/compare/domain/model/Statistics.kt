package com.abvsoft.compare.domain.model

data class ModeStatistics(
    val modeId: String,
    val gamesPlayed: Int,
    val bestScore: Int,
    val averageScore: Double,
    val averagePercentage: Double,
    val totalCorrect: Int,
    val totalQuestions: Int
)

data class OverallStatistics(
    val totalGames: Int,
    val totalCorrectAnswers: Int,
    val totalQuestions: Int,
    val totalScore: Int,
    val averageScore: Double,
    val averagePercentage: Double,
    val bestScore: Int,
    val bestScoreModeId: String? = null
)

data class JourneyStatistics(
    val levelsCompleted: Int,
    val totalLevels: Int,
    val starsEarned: Int,
    val totalStars: Int,
    val bestStars: Int,
    val worldsCompleted: Int,      // новое: сколько миров пройдено (0..5)
    val perfectLevels: Int         // новое: сколько уровней на 3 звезды
)

data class RecentGame(
    val date: String,
    val modeId: String,
    val score: Int,
    val correct: Int,
    val total: Int
)