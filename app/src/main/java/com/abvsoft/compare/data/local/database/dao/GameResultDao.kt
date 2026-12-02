package com.abvsoft.compare.data.local.database.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.Query
import com.abvsoft.compare.data.local.database.entity.BestModeEntity
import com.abvsoft.compare.data.local.database.entity.GameResultEntity
import com.abvsoft.compare.data.local.database.entity.ModeStatsEntity
import com.abvsoft.compare.data.local.database.entity.OverallStatsEntity
import com.abvsoft.compare.data.local.database.entity.GameStatsEntity
import com.abvsoft.compare.data.local.database.entity.TotalStatsEntity
import kotlinx.coroutines.flow.Flow

@Dao
interface GameResultDao {

    // ============ Вставка ============
    @Insert
    suspend fun insert(result: GameResultEntity): Long

    // ============ Получение результатов ============

    // Все результаты (поток для обновления)
    @Query("SELECT * FROM game_results ORDER BY date DESC")
    fun getAllResults(): Flow<List<GameResultEntity>>

    // Последние N результатов
    @Query("SELECT * FROM game_results ORDER BY date DESC LIMIT :limit")
    suspend fun getRecentResults(limit: Int): List<GameResultEntity>

    // Лучшие результаты по всем режимам
    @Query("SELECT * FROM game_results ORDER BY score DESC LIMIT :limit")
    fun getBestScores(limit: Int = 10): Flow<List<GameResultEntity>>

    // Лучший результат по конкретному режиму
    @Query("SELECT * FROM game_results WHERE modeId = :modeId ORDER BY score DESC LIMIT 1")
    suspend fun getBestScoreByMode(modeId: String): GameResultEntity?

    // ============ Статистика по режимам ============

    // Количество игр по режиму
    @Query("SELECT COUNT(*) FROM game_results WHERE modeId = :modeId")
    suspend fun getGamesCount(modeId: String): Int

    // Средний счет по режиму
    @Query("SELECT AVG(score) FROM game_results WHERE modeId = :modeId")
    suspend fun getAverageScore(modeId: String): Double?

    // Средний процент правильных ответов по режиму
    @Query("SELECT AVG(correctAnswers * 100.0 / totalQuestions) FROM game_results WHERE modeId = :modeId")
    suspend fun getAveragePercentage(modeId: String): Double?

    // Полная статистика по режиму
    @Query(
        """
        SELECT 
            COUNT(*) as gamesPlayed,
            AVG(score) as avgScore,
            AVG(correctAnswers * 100.0 / totalQuestions) as avgPercentage,
            MAX(score) as bestScore,
            SUM(score) as totalScore
        FROM game_results 
        WHERE modeId = :modeId
    """
    )
    suspend fun getStatsByMode(modeId: String): GameStatsEntity?

    // Общая статистика по всем играм
    @Query(
        """
        SELECT 
            COUNT(*) as gamesPlayed,
            AVG(score) as avgScore,
            MAX(score) as bestScore,
            SUM(score) as totalScore
        FROM game_results
    """
    )
    suspend fun getTotalStats(): TotalStatsEntity?

    // ============ Удаление ============

    // Удалить все результаты
    @Query("DELETE FROM game_results")
    suspend fun clearAll()

    // Удалить результаты по режиму
    @Query("DELETE FROM game_results WHERE modeId = :modeId")
    suspend fun clearByMode(modeId: String)

    @Query(
        """
        SELECT 
            COUNT(*) as totalGames,
            SUM(correctAnswers) as totalCorrectAnswers,
            SUM(totalQuestions) as totalQuestions,
            SUM(score) as totalScore,
            AVG(score) as averageScore,
            MAX(score) as bestScore
        FROM game_results
    """
    )
    suspend fun getOverallStats(): OverallStatsEntity?

    // Статистика по режимам (группировка)
    @Query(
        """
        SELECT 
            modeId,
            COUNT(*) as gamesPlayed,
            MAX(score) as bestScore,
            AVG(score) as averageScore,
            SUM(correctAnswers) as totalCorrect,
            SUM(totalQuestions) as totalQuestions
        FROM game_results
        GROUP BY modeId
        ORDER BY bestScore DESC
    """
    )
    suspend fun getModeStats(): List<ModeStatsEntity>

    // Получить режим с лучшим счетом
    @Query(
        """
        SELECT modeId, MAX(score) as bestScore
        FROM game_results
        GROUP BY modeId
        ORDER BY bestScore DESC
        LIMIT 1
    """
    )
    suspend fun getBestMode(): BestModeEntity?

    @Query("SELECT COUNT(*) FROM game_results WHERE correctAnswers = totalQuestions")
    suspend fun getPerfectGamesCount(): Int

    @Query("UPDATE game_results SET score = :newScore WHERE id = :id")
    suspend fun updateScore(id: Long, newScore: Int)
}