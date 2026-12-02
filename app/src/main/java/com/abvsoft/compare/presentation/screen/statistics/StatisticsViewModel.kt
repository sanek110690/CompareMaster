package com.abvsoft.compare.presentation.screen.statistics

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.R
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.domain.rank.RankCalculator
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class StatisticsViewModel @Inject constructor(
    private val gameStatsRepository: GameStatsRepository,
    private val journeyRepository: JourneyRepository,
    private val settingsRepository: SettingsRepository,
    private val soundPlayer: SoundPlayer
) : ViewModel() {

    private val _state = MutableStateFlow<StatisticsState>(
        StatisticsState.Loading
    )

    val state: StateFlow<StatisticsState> =
        _state.asStateFlow()

    init {
        loadStatistics()
    }

    fun loadStatistics() {
        viewModelScope.launch {
            val overall =
                gameStatsRepository.getOverallStatistics()

            val modeStats =
                gameStatsRepository.getModeStatistics()

            val recentGames =
                gameStatsRepository.getRecentGames(10)

            val totalScore =
                overall?.totalScore ?: 0

            val rankProgress =
                RankCalculator.calculate(totalScore)

            val journeyStats = try {
                journeyRepository.getJourneyStatistics()
            } catch (_: Exception) {
                null
            }

            _state.value = StatisticsState.Content(
                overall = overall,
                modeStats = modeStats,
                recentGames = recentGames,
                rankProgress = rankProgress,
                journeyStats = journeyStats,
                eventStats = loadEventStats()
            )
        }
    }

    fun getModeNameResId(modeId: String): Int {
        return when (modeId) {
            "classic" -> R.string.mode_classic
            "time_attack" -> R.string.mode_time_attack
            "survival" -> R.string.mode_survival
            "perfect" -> R.string.mode_perfect
            "journey" -> R.string.mode_journey
            else -> R.string.app_name
        }
    }

    fun playClickSound() {
        soundPlayer.playClick()
    }

    private suspend fun loadEventStats(): Map<String, EventChallengeData> {
        val eventData = mutableMapOf<String, EventChallengeData>()
        SeasonalEvent.entries.forEach { event ->
            val data = settingsRepository.observeEventData(event.id).first()
            // Показываем только ивенты, в которых пользователь хоть раз играл.
            if (data.lastDay > 0) {
                eventData[event.id] = data
            }
        }
        return eventData
    }
}