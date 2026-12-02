package com.abvsoft.compare.core.manager

import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.mockk
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.launch
import kotlinx.coroutines.test.runCurrent
import kotlinx.coroutines.test.runTest
import org.junit.Test

class ProgressResetManagerTest {

    private val gameStatsRepository = mockk<GameStatsRepository>()
    private val achievementManager = mockk<AchievementManager>()
    private val journeyRepository = mockk<JourneyRepository>()

    private val manager = ProgressResetManager(
        gameStatsRepository = gameStatsRepository,
        achievementManager = achievementManager,
        journeyRepository = journeyRepository
    )

    @Test
    fun `resetAll clears results, streak, achievements and journey progress`() = runTest {
        coEvery { gameStatsRepository.clearAll() } returns Unit
        coEvery { gameStatsRepository.resetGlobalStreak() } returns Unit
        coEvery { achievementManager.clearAll() } returns Unit
        coEvery { journeyRepository.resetProgress() } returns Unit

        manager.resetAll()

        coVerify(exactly = 1) { gameStatsRepository.clearAll() }
        coVerify(exactly = 1) { gameStatsRepository.resetGlobalStreak() }
        coVerify(exactly = 1) { achievementManager.clearAll() }
        coVerify(exactly = 1) { journeyRepository.resetProgress() }
    }

    @OptIn(ExperimentalCoroutinesApi::class)
    @Test
    fun `resetAll finishes even when the caller is cancelled`() = runTest {
        // Первый шаг «зависает», чтобы успеть отменить вызывающего
        val stepStarted = CompletableDeferred<Unit>()
        val releaseStep = CompletableDeferred<Unit>()

        coEvery { gameStatsRepository.clearAll() } coAnswers {
            stepStarted.complete(Unit)
            releaseStep.await()
        }
        coEvery { gameStatsRepository.resetGlobalStreak() } returns Unit
        coEvery { achievementManager.clearAll() } returns Unit
        coEvery { journeyRepository.resetProgress() } returns Unit

        val job = launch { manager.resetAll() }

        runCurrent()

        // Пользователь ушёл с экрана настроек — viewModelScope отменён
        job.cancel()
        releaseStep.complete(Unit)
        job.join()

        // Сброс всё равно доходит до конца
        coVerify(exactly = 1) { gameStatsRepository.resetGlobalStreak() }
        coVerify(exactly = 1) { achievementManager.clearAll() }
        coVerify(exactly = 1) { journeyRepository.resetProgress() }
    }
}
