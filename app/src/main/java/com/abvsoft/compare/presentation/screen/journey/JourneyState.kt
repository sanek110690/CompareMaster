package com.abvsoft.compare.presentation.screen.journey

import com.abvsoft.compare.domain.model.Achievement
import com.abvsoft.compare.domain.model.JourneyProgress
import com.abvsoft.compare.domain.model.LevelConfig
import com.abvsoft.compare.domain.model.LevelResult
import com.abvsoft.compare.domain.model.Question

sealed class JourneyState {
    data object Loading : JourneyState()

    data class Content(
        val progress: JourneyProgress,
        val levels: List<LevelConfig>,
        val newAchievements: List<Achievement> = emptyList(),
        val newLevelUnlocked: Boolean = false
    ) : JourneyState()

    data class LevelReady(
        val levelConfig: LevelConfig,
        val questions: List<Question>
    ) : JourneyState()
}

sealed class JourneyEvent {
    data class StartLevel(val levelNumber: Int) : JourneyEvent()
    data class CompleteLevel(val result: LevelResult) : JourneyEvent()
    data object ResetProgress : JourneyEvent()
    data object ResetToContent : JourneyEvent()
    data object DismissAchievements : JourneyEvent()
}