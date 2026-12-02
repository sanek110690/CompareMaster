package com.abvsoft.compare.data.local.database.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Transaction
import com.abvsoft.compare.data.local.database.entity.QuestionEntity

@Dao
interface QuestionDao {

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertAll(questions: List<QuestionEntity>)

    @Query("SELECT * FROM questions WHERE language = :language ORDER BY RANDOM() LIMIT :limit")
    suspend fun getRandomQuestions(
        language: String,
        limit: Int
    ): List<QuestionEntity>

    @Query(
        """
        SELECT * FROM questions
        WHERE language = :language AND difficulty = :difficulty
        ORDER BY RANDOM()
        LIMIT :limit
        """
    )
    suspend fun getQuestionsByDifficulty(
        language: String,
        difficulty: Int,
        limit: Int
    ): List<QuestionEntity>

    /** Вопросы по жанрам (только music). genres — SQL-список 'rock','metal',… */
    @Query(
        """
        SELECT * FROM questions
        WHERE language = :language AND genre IN (:genres)
        ORDER BY RANDOM()
        LIMIT :limit
        """
    )
    suspend fun getQuestionsByGenres(
        language: String,
        genres: List<String>,
        limit: Int
    ): List<QuestionEntity>

    /** Вопросы по жанрам + сложности. */
    @Query(
        """
        SELECT * FROM questions
        WHERE language = :language AND genre IN (:genres) AND difficulty = :difficulty
        ORDER BY RANDOM()
        LIMIT :limit
        """
    )
    suspend fun getQuestionsByGenresAndDifficulty(
        language: String,
        genres: List<String>,
        difficulty: Int,
        limit: Int
    ): List<QuestionEntity>

    /**
     * Случайный факт для пуш-уведомления; excludeId — не повторять последний.
     * Пуш показывает текст вопроса без вариантов, поэтому берём любой.
     */
    @Query(
        """
        SELECT * FROM questions
        WHERE language = :language AND id != :excludeId
        ORDER BY RANDOM()
        LIMIT 1
        """
    )
    suspend fun getRandomFact(
        language: String,
        excludeId: String
    ): QuestionEntity?

    /** Все id вопросов языка — вход для детерминированного перемешивания Испытания дня. */
    @Query("SELECT id FROM questions WHERE language = :language")
    suspend fun getAllIds(language: String): List<String>

    /** Вопросы по конкретным id (для Испытания дня). */
    @Query(
        """
        SELECT * FROM questions
        WHERE language = :language AND id IN (:ids)
        """
    )
    suspend fun getByIds(
        language: String,
        ids: List<String>
    ): List<QuestionEntity>

    @Query("SELECT COUNT(*) FROM questions WHERE language = :language")
    suspend fun getCount(language: String): Int

    @Query("DELETE FROM questions WHERE language = :language")
    suspend fun clearByLanguage(language: String)

    @Transaction
    suspend fun replaceLanguageQuestions(
        language: String,
        questions: List<QuestionEntity>
    ) {
        clearByLanguage(language)
        insertAll(questions)
    }
}
