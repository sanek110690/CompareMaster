package com.abvsoft.compare.data.repository

import com.abvsoft.compare.data.local.database.dao.GameResultDao
import com.abvsoft.compare.data.local.database.entity.BestModeEntity
import com.abvsoft.compare.data.local.database.entity.ModeStatsEntity
import com.abvsoft.compare.data.local.database.entity.OverallStatsEntity
import com.abvsoft.compare.data.local.datastore.GlobalStreakDataStore
import com.abvsoft.compare.data.local.datastore.SettingsDataStore
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.mockk
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Before
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class GameStatsRepositoryImplTest {

    private val testDispatcher = StandardTestDispatcher()

    private val gameResultDao: GameResultDao = mockk()

    private val globalStreakDataStore: GlobalStreakDataStore = mockk()

    private val settingsDataStore: SettingsDataStore = mockk()

    private lateinit var repository: GameStatsRepositoryImpl

    @Before
    fun setUp() {
        Dispatchers.setMain(testDispatcher)

        coEvery { settingsDataStore.getWheelBonusScore() } returns 0

        repository = GameStatsRepositoryImpl(
            gameResultDao = gameResultDao,
            ioDispatcher = testDispatcher,
            globalStreakDataStore = globalStreakDataStore,
            settingsDataStore = settingsDataStore
        )
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    @Test
    fun `get overall statistics calculates values correctly`() = runTest(testDispatcher) {
        // Given
        val overallStats = OverallStatsEntity(
            totalGames = 5,
            totalCorrectAnswers = 40,
            totalQuestions = 50,
            totalScore = 400,
            averageScore = 80.0,
            bestScore = 100
        )

        val bestMode = BestModeEntity(
            modeId = "classic",
            bestScore = 100
        )

        coEvery {
            gameResultDao.getOverallStats()
        } returns overallStats

        coEvery {
            gameResultDao.getBestMode()
        } returns bestMode

        // When
        val result = repository.getOverallStatistics()

        // Then
        assertEquals(5, result?.totalGames)
        assertEquals(40, result?.totalCorrectAnswers)
        assertEquals(50, result?.totalQuestions)
        assertEquals(400, result?.totalScore)
        assertEquals(80.0, result?.averageScore ?: 0.0, 0.0)
        assertEquals(80.0, result?.averagePercentage)
        assertEquals(100, result?.bestScore)
        assertEquals("classic", result?.bestScoreModeId)

        coVerify(exactly = 1) {
            gameResultDao.getOverallStats()
        }

        coVerify(exactly = 1) {
            gameResultDao.getBestMode()
        }
    }

    @Test
    fun `get mode statistics maps and calculates values correctly`() = runTest(testDispatcher) {
        // Given
        val stats = listOf(
            ModeStatsEntity(
                modeId = "classic",
                gamesPlayed = 10,
                bestScore = 100,
                averageScore = 80.0,
                totalCorrect = 40,
                totalQuestions = 50
            ),
            ModeStatsEntity(
                modeId = "survival",
                gamesPlayed = 5,
                bestScore = 90,
                averageScore = 70.0,
                totalCorrect = 30,
                totalQuestions = 40
            )
        )

        coEvery {
            gameResultDao.getModeStats()
        } returns stats

        // When
        val result = repository.getModeStatistics()

        // Then
        assertEquals(2, result.size)

        assertEquals("classic", result[0].modeId)
        assertEquals(10, result[0].gamesPlayed)
        assertEquals(100, result[0].bestScore)
        assertEquals(80.0, result[0].averageScore, 0.0)
        assertEquals(80.0, result[0].averagePercentage, 0.0)
        assertEquals(40, result[0].totalCorrect)
        assertEquals(50, result[0].totalQuestions)

        assertEquals("survival", result[1].modeId)
        assertEquals(5, result[1].gamesPlayed)
        assertEquals(90, result[1].bestScore)
        assertEquals(70.0, result[1].averageScore, 0.0)
        assertEquals(75.0, result[1].averagePercentage, 0.0)
        assertEquals(30, result[1].totalCorrect)
        assertEquals(40, result[1].totalQuestions)

        coVerify(exactly = 1) {
            gameResultDao.getModeStats()
        }
    }
}