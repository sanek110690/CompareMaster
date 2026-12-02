package com.abvsoft.compare.domain.model

data class GameResult(
    val id: Long = 0,
    val modeId: String,
    val score: Int,
    val correctAnswers: Int,
    val totalQuestions: Int,
    val timeSpent: Long,
    val date: Long = System.currentTimeMillis()
) {
    val percentage: Int
        get() = if (totalQuestions > 0) (correctAnswers * 100 / totalQuestions) else 0
}