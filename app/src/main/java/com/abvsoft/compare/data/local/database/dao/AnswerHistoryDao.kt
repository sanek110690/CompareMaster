package com.abvsoft.compare.data.local.database.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.abvsoft.compare.data.local.database.entity.AnswerHistoryEntity
import kotlinx.coroutines.flow.Flow

/** Группировка ошибочных ответов по партии. */
data class MistakeGameSummary(
    val gameResultId: Long,
    val modeId: String,
    val date: Long,
    val mistakeCount: Int,
    val totalQuestions: Int,
    val score: Int
)

@Dao
interface AnswerHistoryDao {

    @Insert
    suspend fun insertAll(answers: List<AnswerHistoryEntity>)

    /** Все неправильные ответы для заданной партии. */
    @Query(
        """
        SELECT * FROM answer_history 
        WHERE gameResultId = :gameResultId AND isCorrect = 0
        ORDER BY timestamp ASC
        """
    )
    suspend fun getMistakesForGame(gameResultId: Long): List<AnswerHistoryEntity>

    /** Список партий, в которых были ошибки. */
    @Query(
        """
        SELECT a.gameResultId, a.modeId, a.timestamp as date,
               COUNT(*) as mistakeCount,
               g.totalQuestions,
               g.score
        FROM answer_history a
        JOIN game_results g ON g.id = a.gameResultId
        WHERE a.isCorrect = 0
        GROUP BY a.gameResultId
        ORDER BY a.timestamp DESC
        """
    )
    fun getMistakeGamesSummary(): Flow<List<MistakeGameSummary>>

    /** Количество неправильных ответов всего. */
    @Query("SELECT COUNT(*) FROM answer_history WHERE isCorrect = 0")
    suspend fun getTotalMistakeCount(): Int

    /** Количество уникальных вопросов, на которые дан неверный ответ. */
    @Query("SELECT COUNT(DISTINCT questionId) FROM answer_history WHERE isCorrect = 0")
    suspend fun getDistinctMistakeQuestionCount(): Int

    /** Удалить историю по партии. */
    @Query("DELETE FROM answer_history WHERE gameResultId IN (SELECT id FROM game_results)")
    suspend fun clearAll()
}