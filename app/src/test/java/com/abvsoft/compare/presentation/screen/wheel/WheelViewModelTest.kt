package com.abvsoft.compare.presentation.screen.wheel

import com.abvsoft.compare.core.analytics.GameAnalytics
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.domain.model.Wheel
import com.abvsoft.compare.domain.model.WheelData
import com.abvsoft.compare.domain.model.WheelReward
import com.abvsoft.compare.domain.repository.SettingsRepository
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.mockk
import io.mockk.verify
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.advanceUntilIdle
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class WheelViewModelTest {

    private val testDispatcher = StandardTestDispatcher()

    private val settingsRepository: SettingsRepository = mockk(relaxed = true)
    private val gameAnalytics: GameAnalytics = mockk(relaxed = true)
    private val soundPlayer: SoundPlayer = mockk(relaxed = true)

    private val wheelFlow = MutableStateFlow(WheelData())

    /** Фиксированные «сейчас» и «сегодня»: 100-й день, полдень. */
    private val nowMillis = 86_400_000L * 100 + 12 * 3_600_000L
    private val today = 100L

    @Before
    fun setUp() {
        Dispatchers.setMain(testDispatcher)

        coEvery { settingsRepository.observeWheelData() } returns wheelFlow
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    private fun createViewModel(): WheelViewModel {
        return WheelViewModel(
            settingsRepository = settingsRepository,
            gameAnalytics = gameAnalytics,
            soundPlayer = soundPlayer
        ).apply {
            currentTimeMillis = { nowMillis }
            todayEpochDay = { today }
            nextRandom = { 0.0 } // первый сектор: +50 очков
        }
    }

    @Test
    fun `First visit is ready to spin`() = runTest(testDispatcher) {
        // Given — колесо ещё не крутили
        wheelFlow.value = WheelData(lastSpinDay = 0L)

        val viewModel = createViewModel()

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertFalse(state.isLoading)
        assertTrue(state.canSpin)
        assertEquals(null, state.reward)
        assertEquals(0, state.doubleScoreMinutesLeft)
        assertEquals(0, state.freeFifty)
    }

    @Test
    fun `Spin on the same day is not allowed`() = runTest(testDispatcher) {
        // Given — крутили сегодня
        wheelFlow.value = WheelData(lastSpinDay = today)

        val viewModel = createViewModel()

        advanceUntilIdle()

        // When
        viewModel.spin()
        advanceUntilIdle()

        // Then — no-op: ни записи, ни аналитики, ни приза
        assertFalse(viewModel.state.value.canSpin)
        assertEquals(null, viewModel.state.value.reward)

        coVerify(exactly = 0) {
            settingsRepository.recordWheelSpin(any(), any(), any())
        }
        verify(exactly = 0) { gameAnalytics.logWheelSpin(any()) }
    }

    @Test
    fun `Spin records reward and analytics`() = runTest(testDispatcher) {
        // Given — не крутили; nextRandom = 0.0 → сектор «+50 очков»
        wheelFlow.value = WheelData(lastSpinDay = 0L)

        val viewModel = createViewModel()

        advanceUntilIdle()

        // When
        viewModel.spin()
        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertFalse(state.canSpin)
        assertEquals(WheelReward.PointsBonus(50), state.reward)
        assertEquals(Wheel.indexOf(state.reward!!), state.sectorIndex)

        coVerify(exactly = 1) {
            settingsRepository.recordWheelSpin(today, nowMillis, WheelReward.PointsBonus(50))
        }
        verify(exactly = 1) { gameAnalytics.logWheelSpin("points_50") }
    }

    @Test
    fun `Double score prize is reported with minutes left`() = runTest(testDispatcher) {
        // Given — ×2 выдан и действует ещё 20 минут; на колесе выигран заряд 50/50
        wheelFlow.value = WheelData(
            lastSpinDay = today,
            doubleScoreUntil = nowMillis + 20 * 60_000L,
            freeFifty = 2
        )

        val viewModel = createViewModel()

        advanceUntilIdle()

        // Then
        val state = viewModel.state.value

        assertFalse(state.canSpin)
        assertEquals(20, state.doubleScoreMinutesLeft)
        assertEquals(2, state.freeFifty)
    }

    @Test
    fun `Expired double score is reported as zero`() = runTest(testDispatcher) {
        // Given — дедлайн ×2 в прошлом
        wheelFlow.value = WheelData(
            lastSpinDay = today,
            doubleScoreUntil = nowMillis - 1L
        )

        val viewModel = createViewModel()

        advanceUntilIdle()

        // Then
        assertEquals(0, viewModel.state.value.doubleScoreMinutesLeft)
    }

    @Test
    fun `Weighted pick maps roll to sectors in order of weights`() {
        // 0.0 попадает в самый первый сектор (+50), 0.999… — в последний.
        val first = Wheel.pickWeighted(0.0)
        assertEquals(WheelReward.PointsBonus(50), first)

        val last = Wheel.pickWeighted(0.999999)
        assertEquals(Wheel.rewards.last().first, last)

        // Каждый сектор достижим: ролл внутри накопленных весов (сумма = 135).
        val byRoll = listOf(
            0.3 to WheelReward.PointsBonus(100),
            0.5 to WheelReward.DoubleScore,
            0.7 to WheelReward.FreeFreeze,
            0.9 to WheelReward.FreeSkip
        )
        byRoll.forEach { (roll, expected) ->
            assertEquals("roll=$roll", expected, Wheel.pickWeighted(roll))
        }
    }

    @Test
    fun `Reward id is stable for analytics`() {
        assertEquals("points_50", WheelReward.PointsBonus(50).id)
        assertEquals("points_500", WheelReward.PointsBonus(500).id)
        assertEquals("double_score", WheelReward.DoubleScore.id)
        assertEquals("free_fifty", WheelReward.FreeFifty.id)
        assertEquals("free_freeze", WheelReward.FreeFreeze.id)
        assertEquals("free_friend", WheelReward.FreeFriend.id)
        assertEquals("free_skip", WheelReward.FreeSkip.id)
    }

    @Test
    fun `Extra spin lets you spin again on the same day`() = runTest(testDispatcher) {
        // Given — дневная прокрутка уже была, но квест дал одно доп. вращение.
        wheelFlow.value = WheelData(lastSpinDay = today, extraSpins = 1)

        val viewModel = createViewModel()
        advanceUntilIdle()

        assertTrue(viewModel.state.value.canSpin)

        viewModel.spin()
        advanceUntilIdle()

        coVerify(exactly = 1) {
            settingsRepository.recordWheelSpin(today, nowMillis, WheelReward.PointsBonus(50))
        }
    }

    @Test
    fun `Claim quest delegates to repository`() = runTest(testDispatcher) {
        coEvery { settingsRepository.claimQuestReward(today) } returns true
        wheelFlow.value = WheelData(lastSpinDay = today)

        val viewModel = createViewModel()
        advanceUntilIdle()

        viewModel.claimQuest()
        advanceUntilIdle()

        coVerify(exactly = 1) { settingsRepository.claimQuestReward(today) }
    }
}
