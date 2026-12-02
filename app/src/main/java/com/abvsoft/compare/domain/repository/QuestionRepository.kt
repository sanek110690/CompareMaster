package com.abvsoft.compare.domain.repository

import com.abvsoft.compare.domain.model.Question

interface QuestionRepository {
    suspend fun getQuestions(count: Int? = null): List<Question>
    suspend fun getQuestionsByDifficulty(difficulty: Int, count: Int): List<Question>
    suspend fun getRandomQuestions(count: Int): List<Question>
    suspend fun getTotalQuestionsCount(): Int

    /**
     * Вопросы из указанных жанров (только music).
     * genres — список значений genre (rock, metal, pop, hiphop, electronic, jazz);
     * пустой список = все жанры (без фильтра).
     */
    suspend fun getQuestionsByGenres(genres: List<String>, count: Int): List<Question>

    /** Вопросы по жанрам + сложности. */
    suspend fun getQuestionsByGenresAndDifficulty(genres: List<String>, difficulty: Int, count: Int): List<Question>

    /** Случайный факт для пуша; excludeId — id последнего показанного. */
    suspend fun getRandomFact(excludeId: String): Question?

    /**
     * Вопросы Испытания дня: детерминированная выборка по зерну от даты.
     * Одинаковый dayNumber + одинаковый список id = одинаковые вопросы у всех.
     */
    suspend fun getDailyChallengeQuestions(dayNumber: Long, count: Int): List<Question>

    /**
     * Вопросы сезонного ивента [eventId]: детерминированная выборка из пула
     * questions-{eventId}-<lang>.json по зерну от дня сезона (1..N).
     * Одинаковый seasonDay + одинаковый пул = одинаковые вопросы у всех.
     */
    suspend fun getEventChallengeQuestions(eventId: String, seasonDay: Int, count: Int): List<Question>
}
