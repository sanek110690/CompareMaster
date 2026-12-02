package com.abvsoft.compare.domain.model

import com.abvsoft.compare.R
import java.util.Calendar

/**
 * Перечень сезонных ивентов с фиксированным окном.
 * Каждый ивент: отдельный пул вопросов `questions-{id}-<lang>.json`
 * в main/assets, карточка на главной, серия дней подряд, одна попытка в день.
 *
 * [seasonDay] возвращает 1..N для дат внутри окна, -1 вне его.
 * Зерно выборки: `seasonDay xor (localEpochDay() / 365L)` — годовой сдвиг.
 */
enum class SeasonalEvent(
    val id: String,
    val nameResId: Int,
    val descriptionResId: Int,
    val cardTitleResId: Int,
    val cardDayResId: Int,
    val iconResId: Int,
    val cardAccentColorRes: Int,
    val startMonth: Int,
    val startDay: Int,
    val endMonth: Int,
    val endDay: Int,
    val questionCount: Int = 10
) {
    NEW_YEAR(
        id = "holiday",
        nameResId = R.string.mode_holiday,
        descriptionResId = R.string.mode_holiday_desc,
        cardTitleResId = R.string.holiday_card_title,
        cardDayResId = R.string.holiday_card_day,
        iconResId = R.drawable.ic_event_holiday,
        cardAccentColorRes = R.color.mode_time,
        startMonth = Calendar.DECEMBER,
        startDay = 1,
        endMonth = Calendar.JANUARY,
        endDay = 13,
        questionCount = 10
    ),
    HALLOWEEN(
        id = "halloween",
        nameResId = R.string.mode_halloween,
        descriptionResId = R.string.mode_halloween_desc,
        cardTitleResId = R.string.halloween_card_title,
        cardDayResId = R.string.halloween_card_day,
        iconResId = R.drawable.ic_event_halloween,
        cardAccentColorRes = R.color.mode_duel,
        startMonth = Calendar.OCTOBER,
        startDay = 25,
        endMonth = Calendar.OCTOBER,
        endDay = 31,
        questionCount = 10
    ),
    SPACE_WEEK(
        id = "space_week",
        nameResId = R.string.mode_space_week,
        descriptionResId = R.string.mode_space_week_desc,
        cardTitleResId = R.string.space_week_card_title,
        cardDayResId = R.string.space_week_card_day,
        iconResId = R.drawable.ic_event_space_week,
        cardAccentColorRes = R.color.mode_journey,
        startMonth = Calendar.APRIL,
        startDay = 1,
        endMonth = Calendar.APRIL,
        endDay = 12,
        questionCount = 10
    ),
    VALENTINES(
        id = "valentines",
        nameResId = R.string.mode_valentines,
        descriptionResId = R.string.mode_valentines_desc,
        cardTitleResId = R.string.valentines_card_title,
        cardDayResId = R.string.valentines_card_day,
        iconResId = R.drawable.ic_event_valentines,
        cardAccentColorRes = R.color.mode_all_in,
        startMonth = Calendar.FEBRUARY,
        startDay = 1,
        endMonth = Calendar.FEBRUARY,
        endDay = 14,
        questionCount = 10
    ),
    WOMENS_DAY(
        id = "womens_day",
        nameResId = R.string.mode_womens_day,
        descriptionResId = R.string.mode_womens_day_desc,
        cardTitleResId = R.string.womens_day_card_title,
        cardDayResId = R.string.womens_day_card_day,
        iconResId = R.drawable.ic_event_womens_day,
        cardAccentColorRes = R.color.mode_perfect,
        startMonth = Calendar.MARCH,
        startDay = 1,
        endMonth = Calendar.MARCH,
        endDay = 8,
        questionCount = 10
    ),
    VICTORY_DAY(
        id = "victory_day",
        nameResId = R.string.mode_victory_day,
        descriptionResId = R.string.mode_victory_day_desc,
        cardTitleResId = R.string.victory_day_card_title,
        cardDayResId = R.string.victory_day_card_day,
        iconResId = R.drawable.ic_event_victory_day,
        cardAccentColorRes = R.color.gold,
        startMonth = Calendar.MAY,
        startDay = 1,
        endMonth = Calendar.MAY,
        endDay = 9,
        questionCount = 10
    );

    /**
     * День события 1..N, -1 вне сезона.
     * Например, Хэллоуин 25–31 окт: 25 окт = 1, 31 окт = 7.
     * Новый год 1 дек – 13 янв: 1 дек = 1, 13 янв = 44.
     */
    fun seasonDay(): Int {
        // Debug: если установлено переопределение для этого ивента, возвращаем его.
        if (debugOverrideEventId == this.id && debugOverrideDay > 0) {
            return debugOverrideDay
        }

        val now = Calendar.getInstance()
        val month = now.get(Calendar.MONTH)
        val day = now.get(Calendar.DAY_OF_MONTH)

        // Окно через НГ (startMonth > endMonth, напр. Dec → Jan)
        if (startMonth > endMonth) {
            return when {
                month == startMonth && day >= startDay -> day - startDay + 1
                month == endMonth && day <= endDay -> {
                    val daysInStart = when (startMonth) {
                        Calendar.DECEMBER -> 31
                        else -> 31
                    }
                    daysInStart - startDay + 1 + day
                }
                else -> -1
            }
        }

        // Окно в пределах одного месяца (напр. Oct 25–31)
        if (startMonth == endMonth) {
            return if (month == startMonth && day >= startDay && day <= endDay) {
                day - startDay + 1
            } else -1
        }

        // Окно в пределах одного года, разные месяцы — не используется
        return -1
    }

    /** true если сегодня в окне события. */
    fun isActive(): Boolean = seasonDay() > 0

    /** Количество дней события: 1..N. */
    val maxDay: Int get() {
        if (startMonth > endMonth) {
            // Окно через НГ (Dec → Jan): дни декабря + дни января
            val daysInStart = when (startMonth) {
                Calendar.DECEMBER -> 31
                else -> 31
            }
            return (daysInStart - startDay + 1) + endDay
        }
        // Окно в пределах одного месяца
        return endDay - startDay + 1
    }

    /** true если завтра событие начинается. */
    fun startsTomorrow(): Boolean {
        // Debug: переопределённый ивент считается «начинающимся завтра».
        if (debugOverrideEventId == this.id && debugOverrideDay > 0) {
            return true
        }

        val tomorrow = Calendar.getInstance().apply { add(Calendar.DAY_OF_MONTH, 1) }
        val tomorrowMonth = tomorrow.get(Calendar.MONTH)
        val tomorrowDay = tomorrow.get(Calendar.DAY_OF_MONTH)
        return tomorrowMonth == startMonth && tomorrowDay == startDay
    }

    companion object {
        /** Debug: id ивента, для которого сезонDay() возвращает [debugOverrideDay]. */
        @Volatile
        var debugOverrideEventId: String? = null
        /** Debug: день сезона (1..N) для [debugOverrideEventId]. */
        @Volatile
        var debugOverrideDay: Int = 0

        fun fromId(id: String): SeasonalEvent? = entries.find { it.id == id }
        val activeEvents: List<SeasonalEvent> get() = entries.filter { it.isActive() }

        /** Сбросить debug-переопределение даты. */
        fun clearDebugOverride() {
            debugOverrideEventId = null
            debugOverrideDay = 0
        }
    }
}