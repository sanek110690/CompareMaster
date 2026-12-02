package com.abvsoft.compare.core.util

import com.abvsoft.compare.data.local.database.dao.AchievementDao
import com.abvsoft.compare.data.local.database.entity.AchievementEntity
import com.abvsoft.compare.domain.model.AchievementId
import com.abvsoft.compare.domain.model.GameResult
import io.mockk.Runs
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.just
import io.mockk.mockk
import junit.framework.TestCase.assertEquals
import junit.framework.TestCase.assertFalse
import junit.framework.TestCase.assertTrue
import kotlinx.coroutines.test.runTest
import org.junit.Before
import org.junit.Test

/**
 * Сезонные ивенты: достижение «пройден весь ивент» должно открываться
 * ровно при `completedDays >= maxDays`, а до этого — копить прогресс.
 */
class AchievementManagerEventTest {

    private val dao = mockk<AchievementDao>()
    private lateinit var manager: AchievementManager

    private val emptyResult = GameResult(
        id = 1,
        modeId = "classic",
        score = 0,
        correctAnswers = 0,
        totalQuestions = 0,
        timeSpent = 0
    )

    @Before
    fun setup() {
        coEvery { dao.getById(any()) } returns null
        coEvery { dao.upsert(any()) } just Runs
        manager = AchievementManager(dao)
    }

    private suspend fun check(eventDaysCompleted: Map<String, Int>) =
        manager.checkAchievements(
            gameResult = emptyResult,
            totalGamesCount = 0,
            modeGamesCount = emptyMap(),
            totalCorrectAnswers = 0,
            streak = 0,
            perfectGamesCount = 0,
            totalScore = 0,
            eventDaysCompleted = eventDaysCompleted
        )

    @Test
    fun `event unlocks when all days completed`() = runTest {
        val newlyUnlocked = check(mapOf("halloween" to 7))

        assertTrue(newlyUnlocked.any { it.id == AchievementId.EventHalloween })
        coVerify(exactly = 1) {
            dao.upsert(match { it.id == "event_halloween" && it.isUnlocked && it.progress == 7 })
        }
    }

    @Test
    fun `event does not unlock on partial progress but stores it`() = runTest {
        val newlyUnlocked = check(mapOf("halloween" to 3))

        assertTrue(newlyUnlocked.isEmpty())
        coVerify(exactly = 1) {
            dao.upsert(
                match { it.id == "event_halloween" && !it.isUnlocked && it.progress == 3 }
            )
        }
    }

    @Test
    fun `already unlocked event is skipped`() = runTest {
        coEvery { dao.getById("event_holiday") } returns
            AchievementEntity(id = "event_holiday", isUnlocked = true, progress = 44)

        val newlyUnlocked = check(mapOf("holiday" to 44))

        assertFalse(newlyUnlocked.any { it.id == AchievementId.EventNewYear })
        coVerify(exactly = 0) { dao.upsert(any()) }
    }

    @Test
    fun `only the completed event unlocks`() = runTest {
        val newlyUnlocked = check(
            mapOf(
                "valentines" to 14,
                "womens_day" to 5
            )
        )

        assertTrue(newlyUnlocked.any { it.id == AchievementId.EventValentines })
        assertFalse(newlyUnlocked.any { it.id == AchievementId.EventWomensDay })
    }
}
