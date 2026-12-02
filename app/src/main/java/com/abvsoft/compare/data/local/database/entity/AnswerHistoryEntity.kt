package com.abvsoft.compare.data.local.database.entity

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey

/**
 * История ответов: каждый ответ в каждой партии.
 * Позволяет реализовать экран «Работа над ошибками».
 */
@Entity(
    tableName = "answer_history",
    foreignKeys = [
        ForeignKey(
            entity = GameResultEntity::class,
            parentColumns = ["id"],
            childColumns = ["gameResultId"],
            onDelete = ForeignKey.CASCADE
        )
    ],
    indices = [
        Index("gameResultId"),
        Index("isCorrect"),
        Index("questionId")
    ]
)
data class AnswerHistoryEntity(
    @PrimaryKey(autoGenerate = true)
    val id: Long = 0,
    val gameResultId: Long,
    val questionId: String,
    val questionText: String,
    val selectedOptionIndex: Int,
    val correctOptionIndex: Int,
    /** 4 варианта, JSON-массив строк. */
    val optionsJson: String,
    val isCorrect: Boolean,
    val modeId: String,
    val timestamp: Long
)