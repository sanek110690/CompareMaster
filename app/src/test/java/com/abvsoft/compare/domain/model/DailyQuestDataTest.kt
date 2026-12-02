package com.abvsoft.compare.domain.model

import junit.framework.TestCase.assertEquals
import junit.framework.TestCase.assertFalse
import junit.framework.TestCase.assertTrue
import org.junit.Test

/** Ежедневный квест: прогресс привязан к дню, награда — один раз в день. */
class DailyQuestDataTest {

    private val today = 100L

    @Test
    fun `progress from another day counts as zero`() {
        val data = DailyQuestData(day = today - 1, gamesPlayed = 3)

        assertEquals(0, data.gamesOn(today))
        assertFalse(data.isCompletedOn(today))
        assertFalse(data.isRewardClaimedOn(today))
    }

    @Test
    fun `quest completes only at target`() {
        assertFalse(DailyQuestData(day = today, gamesPlayed = 2).isCompletedOn(today))
        assertTrue(DailyQuestData(day = today, gamesPlayed = 3).isCompletedOn(today))
        assertTrue(DailyQuestData(day = today, gamesPlayed = 5).isCompletedOn(today))
    }

    @Test
    fun `reward claimed is scoped to the day`() {
        val data = DailyQuestData(day = today, gamesPlayed = 3, rewardClaimed = true)

        assertTrue(data.isRewardClaimedOn(today))
        assertFalse(data.isRewardClaimedOn(today + 1))
    }
}
