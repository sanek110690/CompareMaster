package com.abvsoft.compare.domain.model

data class Question(
    val id: String,
    val text: String,
    /** Ровно 4 варианта ответа. */
    val options: List<String>,
    /** Индекс верного варианта в [options]: 0..3. */
    val correctIndex: Int,
    val explanation: String,
    val difficulty: Difficulty,
    val imageUrl: String? = null,
    val imagePosition: ImagePosition = ImagePosition.ANSWER,
    /** Жанр (только для издания «Музыка»): rock, metal, pop, hiphop, electronic, jazz. */
    val genre: String? = null
) {
    /**
     * Перемешивает [options], корректируя [correctIndex] — чтобы
     * запоминали ответ, а не его позицию. Стабильно (фиксированный
     * сид не нужен — каждый показ вопроса своя перетасовка).
     * Если [shuffleEnabled] = false — возвращает себя (для тестов).
     */
    fun shuffledOptions(): Question {
        if (!shuffleEnabled) return this
        val indices = options.indices.toMutableList().apply { shuffle() }
        val newCorrectIndex = indices.indexOf(correctIndex)
        require(newCorrectIndex >= 0)
        return copy(
            options = indices.map { options[it] },
            correctIndex = newCorrectIndex
        )
    }

    companion object {
        /** Отключает перемешивание для тестов (по умолчанию включено). */
        var shuffleEnabled = true
    }
}

enum class Difficulty(val value: Int) {
    EASY(1),
    MEDIUM(2),
    HARD(3),
    EXPERT(4);

    companion object {
        fun fromValue(value: Int): Difficulty = entries.find { it.value == value } ?: MEDIUM
    }
}

enum class ImagePosition {
    QUESTION,
    ANSWER;

    companion object {
        fun fromValue(value: String?): ImagePosition =
            entries.firstOrNull {
                it.name.equals(value, ignoreCase = true)
            } ?: ANSWER
    }
}
