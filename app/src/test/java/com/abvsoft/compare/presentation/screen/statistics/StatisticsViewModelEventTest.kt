package com.abvsoft.compare.presentation.screen.statistics

import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.JourneyStatistics
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import junit.framework.TestCase.assertEquals
import junit.framework.TestCase.assertNull
import junit.framework.TestCase.assertTrue
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.advanceUntilIdle
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Before
import org.junit.Test

/**
 * Экран статистики показывает только те сезонные ивенты,
 * в которых пользователь хоть раз играл (lastDay > 0).
 */
@OptIn(ExperimentalCoroutinesApi::class)
class StatisticsViewModelEventTest {

    private val testDispatcher = StandardTestDispatcher()

    private val gameStatsRepository = mockk<GameStatsRepository>()
    private val journeyRepository = mockk<JourneyRepository>()
    private val settingsRepository = mockk<SettingsRepository>()
    private val soundPlayer = mockk<SoundPlayer>(relaxed = true)

    @Before
    fun setup() {
        Dispatchers.setMain(testDispatcher)

        coEvery { gameStatsRepository.getOverallStatistics() } returns null
        coEvery { gameStatsRepository.getModeStatistics() } returns emptyList()
        coEvery { gameStatsRepository.getRecentGames(any()) } returns emptyList()
        coEvery { journeyRepository.getJourneyStatistics() } returns
            mockk<JourneyStatistics>(relaxed = true)

        every { settingsRepository.observeEventData(any()) } answers {
            val id = firstArg<String>()
            val day = when (id) {
                SeasonalEvent.VALENTINES.id -> 9
                SeasonalEvent.HALLOWEEN.id -> 7
                else -> 0
            }
            flowOf(EventChallengeData(lastDay = day))
        }
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    @Test
    fun `event stats only include played seasonal events`() = runTest(testDispatcher) {
        val viewModel = StatisticsViewModel(
            gameStatsRepository = gameStatsRepository,
            journeyRepository = journeyRepository,
            settingsRepository = settingsRepository,
            soundPlayer = soundPlayer
        )

        advanceUntilIdle()

        val state = viewModel.state.value
        assertTrue(state is StatisticsState.Content)

        val eventStats = (state as StatisticsState.Content).eventStats
        // Только VALENTINES (lastDay=9) и HALLOWEEN (lastDay=7) — они lastDay>0.
        assertEquals(2, eventStats.size)
        assertTrue(SeasonalEvent.VALENTINES.id in eventStats)
        assertTrue(SeasonalEvent.HALLOWEEN.id in eventStats)
        // NEW_YEAR с lastDay=0 не должен попасть в статистику.
        assertTrue(SeasonalEvent.NEW_YEAR.id !in eventStats)
    }

    @Test
    fun `event stats carry per-event progress`() = runTest(testDispatcher) {
        val viewModel = StatisticsViewModel(
            gameStatsRepository = gameStatsRepository,
            journeyRepository = journeyRepository,
            settingsRepository = settingsRepository,
            soundPlayer = soundPlayer
        )

        advanceUntilIdle()

        val eventStats = (viewModel.state.value as StatisticsState.Content).eventStats
        assertEquals(9, eventStats[SeasonalEvent.VALENTINES.id]?.lastDay)
        assertEquals(7, eventStats[SeasonalEvent.HALLOWEEN.id]?.lastDay)
        // NEW_YEAR с lastDay=0 не должен попасть в статистику.
        assertNull(eventStats[SeasonalEvent.NEW_YEAR.id])
    }
}
