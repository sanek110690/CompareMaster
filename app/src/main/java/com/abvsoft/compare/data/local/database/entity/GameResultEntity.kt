package com.abvsoft.compare.data.local.database.entity

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "game_results")
data class GameResultEntity(
    @PrimaryKey(autoGenerate = true)
    val id: Long = 0,
    val modeId: String,
    val score: Int,
    val correctAnswers: Int,
    val totalQuestions: Int,
    val timeSpent: Long,
    val date: Long = System.currentTimeMillis()
) {
    // Для удобства можно добавить computed поле
    val percentage: Int
        get() = if (totalQuestions > 0) (correctAnswers * 100 / totalQuestions) else 0
}