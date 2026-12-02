package com.abvsoft.compare.presentation.screen.achievements

import com.abvsoft.compare.domain.model.Achievement

sealed class AchievementsState {
    data object Loading : AchievementsState()
    data class Content(
        val achievements: List<Achievement>,
        val unlockedCount: Int,
        val totalCount: Int
    ) : AchievementsState()
}