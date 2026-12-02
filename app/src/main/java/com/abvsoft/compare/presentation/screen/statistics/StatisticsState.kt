package com.abvsoft.compare.presentation.screen.statistics

import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.JourneyStatistics
import com.abvsoft.compare.domain.model.ModeStatistics
import com.abvsoft.compare.domain.model.OverallStatistics
import com.abvsoft.compare.domain.model.RankProgress
import com.abvsoft.compare.domain.model.RecentGame

sealed class StatisticsState {
    data object Loading : StatisticsState()
    data class Content(
        val overall: OverallStatistics?,
        val modeStats: List<ModeStatistics>,
        val recentGames: List<RecentGame>,
        val rankProgress: RankProgress,
        val journeyStats: JourneyStatistics? = null,
        val eventStats: Map<String, EventChallengeData> = emptyMap()
    ) : StatisticsState()
    data object Error : StatisticsState()
}