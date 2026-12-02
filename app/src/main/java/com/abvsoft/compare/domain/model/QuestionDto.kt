package com.abvsoft.compare.domain.model

import com.squareup.moshi.Json
import com.squareup.moshi.JsonClass

@JsonClass(generateAdapter = true)
data class QuestionPackJson(
    val packId: String,
    val name: String,
    val version: Int,
    val language: String = "ru",
    val questions: List<QuestionJson>
)

@JsonClass(generateAdapter = true)
data class QuestionJson(
    val id: String,
    val text: String,
    /** Ровно 4 варианта ответа. */
    val options: List<String>,
    /** Индекс верного варианта: 0..3. */
    @param:Json(name = "correctIndex")
    val correctIndex: Int,
    val explanation: String,
    val difficulty: Int,
    val imageUrl: String? = null,
    val imagePosition: String? = null,
    /** Жанр вопроса (только для издания «Музыка»): rock, metal, pop, hiphop, electronic, jazz. */
    val genre: String? = null
) {
    fun toQuestion(): Question = Question(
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
