package com.abvsoft.compare.presentation.screen.wheel

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.core.analytics.GameAnalytics
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.localEpochDay
import com.abvsoft.compare.domain.model.DailyQuestData
import com.abvsoft.compare.domain.model.Wheel
import com.abvsoft.compare.domain.model.WheelData
import com.abvsoft.compare.domain.model.WheelReward
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import javax.inject.Inject
import kotlin.math.ceil

/** UI-состояние экрана колеса фортуны. */
data class WheelUiState(

    /** Настройки ещё читаются. */
    val isLoading: Boolean = true,

    /** Прокрут доступна: сегодня ещё не крутили или есть доп. вращение. */
    val canSpin: Boolean = false,

    /**
     * Выпавший приз последней прокрутки (в этой сессии). Экран по нему
     * раскручивает колесо и после анимации показывает карточку приза.
     */
    val reward: WheelReward? = null,

    /** Индекс сектора приза (позиция стрелки); -1 — приза ещё нет. */
    val sectorIndex: Int = -1,

    /** Сколько минут осталось у приза «×2 очки»; 0 — не активен. */
    val doubleScoreMinutesLeft: Int = 0,

    /** Неиспользованные заряды бесплатных подсказок (призы колеса). */
    val freeFifty: Int = 0,
    val freeFreeze: Int = 0,
    val freeFriend: Int = 0,
    val freeSkip: Int = 0,

    /** Заработанные квестом дополнительные вращения. */
    val extraSpins: Int = 0,

    /** Ежедневный квест: партий сыграно сегодня и цель. */
    val questGames: Int = 0,
    val questTarget: Int = DailyQuestData.TARGET_GAMES,

    /** Квест дня выполнен / награда уже забрана. */
    val questCompleted: Boolean = false,
    val questClaimed: Boolean = false
)

@HiltViewModel
class WheelViewModel @Inject constructor(
    private val settingsRepository: SettingsRepository,
    private val gameAnalytics: GameAnalytics,
    private val soundPlayer: SoundPlayer
) : ViewModel() {

    // Тест-хуки: в юнит-тестах подменяются фиксированными значениями.
    internal var currentTimeMillis: () -> Long = { System.currentTimeMillis() }
    internal var todayEpochDay: () -> Long = { localEpochDay() }
    internal var nextRandom: () -> Double = { kotlin.random.Random.nextDouble() }

    private val _state = MutableStateFlow(WheelUiState())

    val state: StateFlow<WheelUiState> = _state.asStateFlow()

    init {
        viewModelScope.launch {
            refresh(settingsRepository.observeWheelData().first())
        }
        // Квест дня приходит отдельным потоком: экран сразу показывает прогресс.
        viewModelScope.launch {
            settingsRepository.observeDailyQuest().collect { quest ->
                val today = todayEpochDay()
                _state.value = _state.value.copy(
                    questGames = quest.gamesOn(today),
                    questCompleted = quest.isCompletedOn(today),
                    questClaimed = quest.isRewardClaimedOn(today)
                )
            }
        }
    }

    fun playClickSound() {
        soundPlayer.playClick()
    }

    /** Прокрут колеса: сначала дневная, затем заработанные квестом доп. вращения.
     * Приз выбирается взвешенно, запись в хранилище и аналитика — до анимации,
     * чтобы приз не потерялся, если игрок закроет приложение во время вращения.
     */
    fun spin() {
        val current = _state.value
        if (current.isLoading || !current.canSpin) return

        val dayNumber = todayEpochDay()
        val nowMillis = currentTimeMillis()
        val reward = Wheel.pickWeighted(nextRandom())

        viewModelScope.launch {
            settingsRepository.recordWheelSpin(dayNumber, nowMillis, reward)
            gameAnalytics.logWheelSpin(reward.id)

            val data = settingsRepository.observeWheelData().first()
            _state.value = current.copy(
                isLoading = false,
                canSpin = data.extraSpins > 0,
                reward = reward,
                sectorIndex = Wheel.indexOf(reward),
                doubleScoreMinutesLeft = minutesLeft(data.doubleScoreUntil, nowMillis),
                freeFifty = data.freeFifty,
                freeFreeze = data.freeFreeze,
                freeFriend = data.freeFriend,
                freeSkip = data.freeSkip,
                extraSpins = data.extraSpins
            )
        }
    }

    /** Забирает награду выполненного квеста (+1 доп. вращение). */
    fun claimQuest() {
        viewModelScope.launch {
            if (settingsRepository.claimQuestReward(todayEpochDay())) {
                refresh(settingsRepository.observeWheelData().first())
            }
        }
    }

    private fun refresh(data: WheelData) {
        val now = currentTimeMillis()
        val today = todayEpochDay()

        _state.value = _state.value.copy(
            isLoading = false,
            canSpin = data.lastSpinDay != today || data.extraSpins > 0,
            doubleScoreMinutesLeft = minutesLeft(data.doubleScoreUntil, now),
            freeFifty = data.freeFifty,
            freeFreeze = data.freeFreeze,
            freeFriend = data.freeFriend,
            freeSkip = data.freeSkip,
            extraSpins = data.extraSpins
        )
    }

    private fun minutesLeft(untilMillis: Long, nowMillis: Long): Int {
        if (untilMillis <= nowMillis) return 0
        return ceil((untilMillis - nowMillis) / 60_000.0).toInt()
    }
}
