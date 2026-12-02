package com.abvsoft.compare.core.util

import java.util.Calendar

private const val MILLIS_PER_DAY = 24L * 60 * 60 * 1000

/**
 * Номер локального дня (аналог LocalDate.toEpochDay) по местной полночи.
 *
 * java.time недоступен напрямую: minSdk 24 без coreLibraryDesugaring.
 * Зерно Испытания дня и «пройдено сегодня» считаются по одному и тому же
 * значению у всех компонентов — меняется само в местную полночь.
 */
fun localEpochDay(): Long {
    val calendar = Calendar.getInstance().apply {
        set(Calendar.HOUR_OF_DAY, 0)
        set(Calendar.MINUTE, 0)
        set(Calendar.SECOND, 0)
        set(Calendar.MILLISECOND, 0)
    }
    return calendar.timeInMillis / MILLIS_PER_DAY
}

/** Удалено: см. [com.abvsoft.compare.domain.model.GameEvent].seasonDay() */
@Deprecated("Use SeasonalEvent.NEW_YEAR.seasonDay() instead")
fun holidaySeasonDay(): Int = -1