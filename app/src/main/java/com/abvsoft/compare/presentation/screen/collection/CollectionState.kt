package com.abvsoft.compare.presentation.screen.collection

import com.abvsoft.compare.domain.model.CollectionCardData
import com.abvsoft.compare.domain.model.SeasonalEvent

sealed class CollectionState {
    data object Loading : CollectionState()

    data class Content(
        /** Карточки в порядке enum: открытые — с артами, закрытые отфильтрованы. */
        val cards: List<CollectionCardData>,
        /** Сколько карточек собрано (для счётчика в шапке). */
        val collectedCount: Int
    ) : CollectionState()
}
