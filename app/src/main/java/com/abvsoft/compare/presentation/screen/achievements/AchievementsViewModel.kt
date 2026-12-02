package com.abvsoft.compare.presentation.screen.achievements

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.domain.model.AchievementCondition
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class AchievementsViewModel @Inject constructor(
    private val achievementManager: AchievementManager,
    private val soundPlayer: SoundPlayer
) : ViewModel() {

    private val _state = MutableStateFlow<AchievementsState>(AchievementsState.Loading)
    val state: StateFlow<AchievementsState> = _state.asStateFlow()

    init {
        loadAchievements()
    }

    fun loadAchievements() {
        viewModelScope.launch {
            val allAchievements = achievementManager.getAchievements().first()
            // Скрываем сезонные ивент-достижения, пока они не открыты,
            // чтобы не было спойлеров к предстоящим ивентам.
            val visibleAchievements = allAchievements.filter { achievement ->
                when (achievement.condition) {
                    is AchievementCondition.EventCompleted -> achievement.isUnlocked
                    else -> true
                }
            }
            val unlockedCount = visibleAchievements.count { it.isUnlocked }
            _state.value = AchievementsState.Content(
                achievements = visibleAchievements,
                unlockedCount = unlockedCount,
                totalCount = visibleAchievements.size
            )
        }
    }

    fun playClickSound() {
        soundPlayer.playClick()
    }
}