package com.abvsoft.compare.domain.model

import junit.framework.TestCase.assertEquals
import junit.framework.TestCase.assertFalse
import junit.framework.TestCase.assertTrue
import org.junit.After
import org.junit.Test

/**
 * Сезонные ивенты: debug-переопределение дня должно возвращать заданный
 * день для одного ивента, не трогая остальные; maxDay — дни окна.
 */
class SeasonalEventTest {

    @After
    fun tearDown() {
        SeasonalEvent.clearDebugOverride()
    }

    @Test
    fun `debug override returns the requested day`() {
        SeasonalEvent.debugOverrideEventId = SeasonalEvent.HALLOWEEN.id
        SeasonalEvent.debugOverrideDay = 4

        assertEquals(4, SeasonalEvent.HALLOWEEN.seasonDay())
        assertTrue(SeasonalEvent.HALLOWEEN.isActive())
        assertTrue(SeasonalEvent.HALLOWEEN.startsTomorrow())
    }

    @Test
    fun `debug override does not affect other events`() {
        SeasonalEvent.debugOverrideEventId = SeasonalEvent.HALLOWEEN.id
        SeasonalEvent.debugOverrideDay = 4

        // Другой ивент не переопределён: значение берётся из календаря,
        // поэтому заведомо не равно чужому debug-дню, если окна не совпали.
        assertFalse(SeasonalEvent.VICTORY_DAY.seasonDay() == 4)
    }

    @Test
    fun `clearDebugOverride removes the override`() {
        SeasonalEvent.debugOverrideEventId = SeasonalEvent.SPACE_WEEK.id
        SeasonalEvent.debugOverrideDay = 9
        SeasonalEvent.clearDebugOverride()

        // Без переопределения день берётся из календаря — 9 апреля
        // возможно только если тест запущен в окне ивента, поэтому
        // проверяем именно сброс полей.
        assertEquals(null, SeasonalEvent.debugOverrideEventId)
        assertEquals(0, SeasonalEvent.debugOverrideDay)
    }

    @Test
    fun `max day matches event window length`() {
        assertEquals(44, SeasonalEvent.NEW_YEAR.maxDay)
        assertEquals(7, SeasonalEvent.HALLOWEEN.maxDay)
        assertEquals(12, SeasonalEvent.SPACE_WEEK.maxDay)
        assertEquals(14, SeasonalEvent.VALENTINES.maxDay)
        assertEquals(8, SeasonalEvent.WOMENS_DAY.maxDay)
        assertEquals(9, SeasonalEvent.VICTORY_DAY.maxDay)
    }

    @Test
    fun `fromId resolves known ids and ignores unknown`() {
        assertEquals(SeasonalEvent.HALLOWEEN, SeasonalEvent.fromId("halloween"))
        assertEquals(null, SeasonalEvent.fromId("unknown"))
    }
}
