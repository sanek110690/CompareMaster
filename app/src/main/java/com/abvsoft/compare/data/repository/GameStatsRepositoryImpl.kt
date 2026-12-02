package com.abvsoft.compare.data.repository

import com.abvsoft.compare.core.di.IoDispatcher
import com.abvsoft.compare.core.util.DateUtils.formatDate
import com.abvsoft.compare.data.local.database.dao.GameResultDao
import com.abvsoft.compare.data.local.database.entity.GameResultEntity
import com.abvsoft.compare.data.local.datastore.GlobalStreakDataStore
import com.abvsoft.compare.data.local.datastore.SettingsDataStore
import com.abvsoft.compare.domain.model.GameResult
import com.abvsoft.compare.domain.model.ModeStatistics
import com.abvsoft.compare.domain.model.OverallStatistics
import com.abvsoft.compare.domain.model.RecentGame
import com.abvsoft.compare.domain.repository.GameStatsData
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.TotalStatsData
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.withContext
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class GameStatsRepositoryImpl @Inject constructor(
    private val gameResultDao: GameResultDao,
    @param:IoDispatcher private val ioDispatcher: CoroutineDispatcher,
    private val globalStreakDataStore: GlobalStreakDataStore,
    private val settingsDataStore: SettingsDataStore
) : GameStatsRepository {

    override suspend fun updateResultScore(id: Long, newScore: Int) {
        withContext(ioDispatcher) {
            gameResultDao.updateScore(id, newScore)
        }
    }

    override suspend fun saveResult(result: GameResult): Long {
        return withContext(ioDispatcher) {
            val entity = GameResultEntity(
                modeId = result.modeId,
                score = result.score,
                correctAnswers = result.correctAnswers,
                totalQuestions = result.totalQuestions,
                timeSpent = result.timeSpent,
                date = result.date
            )
            gameResultDao.insert(entity)
        }
    }

    override fun getRecentResults(): Flow<List<GameResult>> {
        return gameResultDao.getAllResults().map { entities ->
            entities.map { it.toDomain() }
        }
    }


    override fun getBestScores(): Flow<List<GameResult>> {
        return gameResultDao.getAllResults().map { entities ->
            entities.sortedByDescending { it.score }.take(10).map { it.toDomain() }
        }
    }

    override suspend fun getBestScoreByMode(modeId: String): GameResult? {
        return withContext(ioDispatcher) {
            gameResultDao.getBestScoreByMode(modeId)?.toDomain()
        }
    }

    override suspend fun getStatsByMode(modeId: String): GameStatsData? {
        return withContext(ioDispatcher) {
            val stats = gameResultDao.getStatsByMode(modeId)
            stats?.let {
                GameStatsData(
                    gamesPlayed = it.gamesPlayed,
                    avgScore = it.avgScore,
                    avgPercentage = it.avgPercentage,
                    bestScore = it.bestScore,
                    totalScore = it.totalScore
                )
            }
        }
    }

    override suspend fun getTotalStats(): TotalStatsData? {
        return withContext(ioDispatcher) {
            // Очки с колеса фортуны живут отдельным счётчиком (фейковых партий
            // нет), поэтому прибавляются к агрегату Room здесь — ранг и
            // статистика видят их автоматически.
            val wheelBonus = settingsDataStore.getWheelBonusScore()
            val stats = gameResultDao.getTotalStats()
            when {
                stats != null -> TotalStatsData(
                    gamesPlayed = stats.gamesPlayed,
                    avgScore = stats.avgScore,
                    bestScore = stats.bestScore,
                    totalScore = (stats.totalScore ?: 0) + wheelBonus
                )

                wheelBonus > 0 -> TotalStatsData(
                    gamesPlayed = 0,
                    avgScore = null,
                    bestScore = null,
                    totalScore = wheelBonus
                )

                else -> null
            }
        }
    }

    override suspend fun clearAll() {
        withContext(ioDispatcher) {
            gameResultDao.clearAll()
        }
    }

    override suspend fun getAverageScore(modeId: String): Double? {
        return withContext(ioDispatcher) {
            gameResultDao.getAverageScore(modeId)
        }
    }

    override suspend fun getGamesCount(modeId: String): Int {
        return withContext(ioDispatcher) {
            gameResultDao.getGamesCount(modeId)
        }
    }

    override suspend fun getOverallStatistics(): OverallStatistics? {
        return withContext(ioDispatcher) {
            // Бонусные очки колеса прибавляются к общему счёту здесь (см. getTotalStats).
            val wheelBonus = settingsDataStore.getWheelBonusScore()
            val overall = gameResultDao.getOverallStats()
            val bestMode = gameResultDao.getBestMode()

            when {
                overall != null -> OverallStatistics(
                    totalGames = overall.totalGames,
                    totalCorrectAnswers = overall.totalCorrectAnswers,
                    totalQuestions = overall.totalQuestions,
                    totalScore = overall.totalScore + wheelBonus,
                    averageScore = overall.averageScore ?: 0.0,
                    averagePercentage = if (overall.totalQuestions > 0) {
                        overall.totalCorrectAnswers * 100.0 / overall.totalQuestions
                    } else {
                        0.0
                    },
                    bestScore = overall.bestScore,
                    bestScoreModeId = bestMode?.modeId
                )

                wheelBonus > 0 -> OverallStatistics(
                    totalGames = 0,
                    totalCorrectAnswers = 0,
                    totalQuestions = 0,
                    totalScore = wheelBonus,
                    averageScore = 0.0,
                    averagePercentage = 0.0,
                    bestScore = 0,
                    bestScoreModeId = null
                )

                else -> null
            }
        }
    }

    override suspend fun getModeStatistics(): List<ModeStatistics> {
        return withContext(ioDispatcher) {
            val stats = gameResultDao.getModeStats()
            stats.map { stat ->
                ModeStatistics(
                    modeId = stat.modeId,
                    gamesPlayed = stat.gamesPlayed,
                    bestScore = stat.bestScore,
                    averageScore = stat.averageScore ?: 0.0,
                    averagePercentage = if (stat.totalQuestions > 0) {
                        stat.totalCorrect * 100.0 / stat.totalQuestions
                    } else {
                        0.0
                    },
                    totalCorrect = stat.totalCorrect,
                    totalQuestions = stat.totalQuestions
                )
            }
        }
    }

    override suspend fun getRecentGames(limit: Int): List<RecentGame> {
        return withContext(ioDispatcher) {
            val games = gameResultDao.getRecentResults(limit)
            games.map { game ->
                RecentGame(
                    date = formatDate(game.date),
                    modeId = game.modeId,
                    score = game.score,
                    correct = game.correctAnswers,
                    total = game.totalQuestions
                )
            }
        }
    }

    override suspend fun getPerfectGamesCount(): Int {
        return withContext(ioDispatcher) {
            gameResultDao.getPerfectGamesCount()
        }
    }

    override suspend fun incrementGlobalStreak(): Int {
        return withContext(ioDispatcher) {
            globalStreakDataStore.increment()
        }
    }

    override suspend fun resetGlobalStreak() {
        withContext(ioDispatcher) {
            globalStreakDataStore.reset()
        }
    }

    override suspend fun getGlobalStreakValue(): Int {
        return withContext(ioDispatcher) {
            globalStreakDataStore.getCurrentStreak()
        }
    }

    private fun GameResultEntity.toDomain(): GameResult {
        return GameResult(
            id = id,
            modeId = modeId,
            score = score,
            correctAnswers = correctAnswers,
            totalQuestions = totalQuestions,
            timeSpent = timeSpent,
            date = date
        )
    }
}