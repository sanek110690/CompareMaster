package com.abvsoft.compare.data.local.database.entity

import androidx.room.Entity
import com.abvsoft.compare.domain.model.Difficulty
import com.abvsoft.compare.domain.model.ImagePosition
import com.abvsoft.compare.domain.model.Question

@Entity(
    tableName = "questions",
    primaryKeys = ["id", "language"]
)
data class QuestionEntity(
    val id: String,
    val text: String,
    /** Варианты ответа, сериализованные JSON-массивом (ровно 4 строки). */
    val optionsJson: String,
    /** Индекс верного варианта: 0..3. */
    val correctIndex: Int,
    val explanation: String,
    val difficulty: Int,
    val language: String = "ru",
    val imageUrl: String? = null,
    val imagePosition: String = ImagePosition.ANSWER.name,
    /** Жанр (только music): rock, metal, pop, hiphop, electronic, jazz. */
    val genre: String? = null
) {
    fun toQuestion(options: List<String>): Question {
        return Question(
            id = id,
            text = text,
            options = options,
            correctIndex = correctIndex,
            explanation = explanation,
            difficulty = Difficulty.fromValue(difficulty),
            imageUrl = imageUrl,
            imagePosition = ImagePosition.fromValue(imagePosition),
            genre = genre
        )
    }

    companion object {
        fun fromQuestion(question: Question, optionsJson: String, language: String): QuestionEntity {
            return QuestionEntity(
                id = question.id,
                text = question.text,
                optionsJson = optionsJson,
                correctIndex = question.correctIndex,
                explanation = question.explanation,
                difficulty = question.difficulty.value,
                language = language,
                imageUrl = question.imageUrl,
                imagePosition = question.imagePosition.name,
                genre = question.genre
            )
        }
    }
}
