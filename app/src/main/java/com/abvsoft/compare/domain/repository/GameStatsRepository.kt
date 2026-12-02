package com.abvsoft.compare.domain.repository

import com.abvsoft.compare.domain.model.GameResult
import com.abvsoft.compare.domain.model.ModeStatistics
import com.abvsoft.compare.domain.model.OverallStatistics
import com.abvsoft.compare.domain.model.RecentGame
import kotlinx.coroutines.flow.Flow

interface GameStatsRepository {
    suspend fun saveResult(result: GameResult): Long
    fun getRecentResults(): Flow<List<GameResult>>
    fun getBestScores(): Flow<List<GameResult>>
    suspend fun getAverageScore(modeId: String): Double?
    suspend fun getGamesCount(modeId: String): Int
    suspend fun getBestScoreByMode(modeId: String): GameResult?

    // Получить статистику по режиму
    suspend fun getStatsByMode(modeId: String): GameStatsData?

    // Получить общую статистику
    suspend fun getTotalStats(): TotalStatsData?

    // Очистить все результаты
    suspend fun clearAll()

    suspend fun getOverallStatistics(): OverallStatistics?
    suspend fun getModeStatistics(): List<ModeStatistics>
    suspend fun getRecentGames(limit: Int): List<RecentGame>
    suspend fun getPerfectGamesCount(): Int

    suspend fun incrementGlobalStreak(): Int
    suspend fun resetGlobalStreak()
    suspend fun getGlobalStreakValue(): Int
    suspend fun updateResultScore(id: Long, newScore: Int)

}

data class GameStatsData(
    val gamesPlayed: Int,
    val avgScore: Double?,
    val avgPercentage: Double?,
    val bestScore: Int?,
    val totalScore: Int?
)

data class TotalStatsData(
    val gamesPlayed: Int,
    val avgScore: Double?,
    val bestScore: Int?,
    val totalScore: Int?
)