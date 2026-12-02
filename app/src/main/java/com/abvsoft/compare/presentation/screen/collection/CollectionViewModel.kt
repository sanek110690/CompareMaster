package com.abvsoft.compare.presentation.screen.collection

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.domain.model.CollectionCardData
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class CollectionViewModel @Inject constructor(
    private val achievementManager: AchievementManager,
    private val soundPlayer: SoundPlayer
) : ViewModel() {

    private val _state = MutableStateFlow<CollectionState>(CollectionState.Loading)
    val state: StateFlow<CollectionState> = _state.asStateFlow()

    init {
        loadCollection()
    }

    fun loadCollection() {
        viewModelScope.launch {
            val pairs = achievementManager.getEventCardData()
            // Показываем собранные карточки первыми, остальные (с пиксельным
            // силуэтом «?» из иконки ивента) — после них, витрина живая.
            val cards = pairs.map { (event, unlocked) ->
                CollectionCardData(
                    event = event,
                    unlocked = unlocked,
                    daysCompleted = 0,
                    iconRes = event.iconResId,
                    titleRes = event.nameResId,
                    descriptionRes = event.descriptionResId,
                    accentColorRes = event.cardAccentColorRes
                )
            }.sortedByDescending { it.unlocked }

            _state.value = CollectionState.Content(
                cards = cards,
                collectedCount = cards.count { it.unlocked }
            )
        }
    }

    fun playClickSound() {
        soundPlayer.playClick()
    }
}
