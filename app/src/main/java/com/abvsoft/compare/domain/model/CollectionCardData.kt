package com.abvsoft.compare.domain.model

import androidx.annotation.DrawableRes
import androidx.annotation.StringRes

/**
 * Карточка коллекции «Сезонные ивенты»: витрина пройденных ивентов.
 * Карточка «открыта», когда ачивка [AchievementCondition.EventCompleted]
 * получена — ивент пройден полностью (все дни сезона).
 */
data class CollectionCardData(
    val event: SeasonalEvent,
    /** Ачивка открыта — ивент пройден полностью, карточка показывается открытой. */
    val unlocked: Boolean,
    /** Сколько дней сезона пройдено (0..maxDay). */
    val daysCompleted: Int,
    @DrawableRes val iconRes: Int,
    @StringRes val titleRes: Int,
    @StringRes val descriptionRes: Int,
    /** Акцентный цвет карточки (id ресурса из издания). */
    val accentColorRes: Int
)
