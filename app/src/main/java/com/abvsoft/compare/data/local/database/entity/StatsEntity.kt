package com.abvsoft.compare.data.local.database.entity

data class OverallStatsEntity(
    val totalGames: Int,
    val totalCorrectAnswers: Int,
    val totalQuestions: Int,
    val totalScore: Int,
    val averageScore: Double?,
    val bestScore: Int
)

data class ModeStatsEntity(
    val modeId: String,
    val gamesPlayed: Int,
    val bestScore: Int,
    val averageScore: Double?,
    val totalCorrect: Int,
    val totalQuestions: Int
)

data class BestModeEntity(
    val modeId: String,
    val bestScore: Int
)