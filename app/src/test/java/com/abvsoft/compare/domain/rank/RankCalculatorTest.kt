package com.abvsoft.compare.domain.rank

import com.abvsoft.compare.domain.model.Rank
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class RankCalculatorTest {

    // ---------------------------------------------------------
    // Rank calculation
    // ---------------------------------------------------------

    @Test
    fun `score 0 returns PLAYER rank`() {
        val result = RankCalculator.calculate(0)

        assertEquals(Rank.PLAYER, result.rank)
        assertEquals(0, result.currentScore)
        assertEquals(Rank.BEGINNER, result.nextRank)
        assertEquals(500, result.scoreForNextRank)
        assertEquals(0f, result.progress, 0.0001f)
    }

    @Test
    fun `score below first threshold returns PLAYER rank`() {
        val result = RankCalculator.calculate(499)

        assertEquals(Rank.PLAYER, result.rank)
        assertEquals(499, result.currentScore)
        assertEquals(Rank.BEGINNER, result.nextRank)
        assertEquals(500, result.scoreForNextRank)

        assertEquals(
            499f / 500f,
            result.progress,
            0.0001f
        )
    }

    @Test
    fun `score at BEGINNER threshold returns BEGINNER rank`() {
        val result = RankCalculator.calculate(500)

        assertEquals(Rank.BEGINNER, result.rank)
        assertEquals(500, result.currentScore)
        assertEquals(Rank.AMATEUR, result.nextRank)
        assertEquals(1500, result.scoreForNextRank)
        assertEquals(0f, result.progress, 0.0001f)
    }

    @Test
    fun `score at AMATEUR threshold returns AMATEUR rank`() {
        val result = RankCalculator.calculate(1500)

        assertEquals(Rank.AMATEUR, result.rank)
        assertEquals(1500, result.currentScore)
        assertEquals(Rank.EXPERIENCED, result.nextRank)
        assertEquals(3000, result.scoreForNextRank)
        assertEquals(0f, result.progress, 0.0001f)
    }

    @Test
    fun `score at EXPERIENCED threshold returns EXPERIENCED rank`() {
        val result = RankCalculator.calculate(3000)

        assertEquals(Rank.EXPERIENCED, result.rank)
        assertEquals(3000, result.currentScore)
        assertEquals(Rank.EXPERT, result.nextRank)
        assertEquals(5000, result.scoreForNextRank)
        assertEquals(0f, result.progress, 0.0001f)
    }

    @Test
    fun `score at EXPERT threshold returns EXPERT rank`() {
        val result = RankCalculator.calculate(5000)

        assertEquals(Rank.EXPERT, result.rank)
        assertEquals(5000, result.currentScore)
        assertEquals(Rank.MASTER, result.nextRank)
        assertEquals(10000, result.scoreForNextRank)
        assertEquals(0f, result.progress, 0.0001f)
    }

    @Test
    fun `score at MASTER threshold returns MASTER rank`() {
        val result = RankCalculator.calculate(10000)

        assertEquals(Rank.MASTER, result.rank)
        assertEquals(10000, result.currentScore)
        assertEquals(Rank.LEGEND, result.nextRank)
        assertEquals(25000, result.scoreForNextRank)
        assertEquals(0f, result.progress, 0.0001f)
    }

    @Test
    fun `score at LEGEND threshold returns LEGEND rank`() {
        val result = RankCalculator.calculate(25000)

        assertEquals(Rank.LEGEND, result.rank)
        assertEquals(25000, result.currentScore)
        assertNull(result.nextRank)
        assertNull(result.scoreForNextRank)
        assertEquals(1f, result.progress, 0.0001f)
    }

    // ---------------------------------------------------------
    // Scores above thresholds
    // ---------------------------------------------------------

    @Test
    fun `score above BEGINNER threshold keeps BEGINNER until AMATEUR`() {
        val result = RankCalculator.calculate(1000)

        assertEquals(Rank.BEGINNER, result.rank)
        assertEquals(Rank.AMATEUR, result.nextRank)
        assertEquals(1500, result.scoreForNextRank)

        // (1000 - 500) / (1500 - 500) = 0.5
        assertEquals(0.5f, result.progress, 0.0001f)
    }

    @Test
    fun `score halfway from AMATEUR to EXPERIENCED has 50 percent progress`() {
        val result = RankCalculator.calculate(2250)

        assertEquals(Rank.AMATEUR, result.rank)
        assertEquals(Rank.EXPERIENCED, result.nextRank)
        assertEquals(3000, result.scoreForNextRank)
        assertEquals(0.5f, result.progress, 0.0001f)
    }

    @Test
    fun `score halfway from EXPERIENCED to EXPERT has 50 percent progress`() {
        val result = RankCalculator.calculate(4000)

        assertEquals(Rank.EXPERIENCED, result.rank)
        assertEquals(Rank.EXPERT, result.nextRank)
        assertEquals(5000, result.scoreForNextRank)
        assertEquals(0.5f, result.progress, 0.0001f)
    }

    @Test
    fun `score halfway from EXPERT to MASTER has 50 percent progress`() {
        val result = RankCalculator.calculate(7500)

        assertEquals(Rank.EXPERT, result.rank)
        assertEquals(Rank.MASTER, result.nextRank)
        assertEquals(10000, result.scoreForNextRank)
        assertEquals(0.5f, result.progress, 0.0001f)
    }

    @Test
    fun `score halfway from MASTER to LEGEND has 50 percent progress`() {
        val result = RankCalculator.calculate(17500)

        assertEquals(Rank.MASTER, result.rank)
        assertEquals(Rank.LEGEND, result.nextRank)
        assertEquals(25000, result.scoreForNextRank)
        assertEquals(0.5f, result.progress, 0.0001f)
    }

    // ---------------------------------------------------------
    // Progress boundaries
    // ---------------------------------------------------------

    @Test
    fun `progress is zero at every non-final rank threshold`() {
        val thresholds = listOf(
            0 to Rank.PLAYER,
            500 to Rank.BEGINNER,
            1500 to Rank.AMATEUR,
            3000 to Rank.EXPERIENCED,
            5000 to Rank.EXPERT,
            10000 to Rank.MASTER
        )

        thresholds.forEach { (score, expectedRank) ->
            val result = RankCalculator.calculate(score)

            assertEquals(expectedRank, result.rank)
            assertEquals(0f, result.progress, 0.0001f)
        }
    }

    @Test
    fun `progress is one at LEGEND`() {
        val result = RankCalculator.calculate(25000)

        assertEquals(Rank.LEGEND, result.rank)
        assertEquals(1f, result.progress, 0.0001f)
    }

    @Test
    fun `progress never exceeds one`() {
        val scores = listOf(
            0,
            499,
            500,
            1000,
            1499,
            1500,
            2999,
            3000,
            4999,
            5000,
            9999,
            10000,
            24999,
            25000,
            30000,
            100000
        )

        scores.forEach { score ->
            val result = RankCalculator.calculate(score)

            assertTrue(
                "Progress should not exceed 1 for score $score",
                result.progress <= 1f
            )
        }
    }

    @Test
    fun `progress never goes below zero`() {
        val scores = listOf(
            -1000,
            -1,
            0,
            1,
            499,
            500,
            1000,
            1500,
            3000,
            5000,
            10000,
            25000
        )

        scores.forEach { score ->
            val result = RankCalculator.calculate(score)

            assertTrue(
                "Progress should not be negative for score $score",
                result.progress >= 0f
            )
        }
    }

    // ---------------------------------------------------------
    // Negative score
    // ---------------------------------------------------------

    @Test
    fun `negative score returns PLAYER with zero progress`() {
        val result = RankCalculator.calculate(-100)

        assertEquals(Rank.PLAYER, result.rank)
        assertEquals(-100, result.currentScore)
        assertEquals(Rank.BEGINNER, result.nextRank)
        assertEquals(500, result.scoreForNextRank)
        assertEquals(0f, result.progress, 0.0001f)
    }

    // ---------------------------------------------------------
    // Exact transition boundaries
    // ---------------------------------------------------------

    @Test
    fun `score one point before BEGINNER remains PLAYER`() {
        val result = RankCalculator.calculate(499)

        assertEquals(Rank.PLAYER, result.rank)
    }

    @Test
    fun `score one point before AMATEUR remains BEGINNER`() {
        val result = RankCalculator.calculate(1499)

        assertEquals(Rank.BEGINNER, result.rank)
    }

    @Test
    fun `score one point before EXPERIENCED remains AMATEUR`() {
        val result = RankCalculator.calculate(2999)

        assertEquals(Rank.AMATEUR, result.rank)
    }

    @Test
    fun `score one point before EXPERT remains EXPERIENCED`() {
        val result = RankCalculator.calculate(4999)

        assertEquals(Rank.EXPERIENCED, result.rank)
    }

    @Test
    fun `score one point before MASTER remains EXPERT`() {
        val result = RankCalculator.calculate(9999)

        assertEquals(Rank.EXPERT, result.rank)
    }

    @Test
    fun `score one point before LEGEND remains MASTER`() {
        val result = RankCalculator.calculate(24999)

        assertEquals(Rank.MASTER, result.rank)
    }

    // ---------------------------------------------------------
    // Maximum rank
    // ---------------------------------------------------------

    @Test
    fun `score above LEGEND threshold stays LEGEND`() {
        val result = RankCalculator.calculate(100000)

        assertEquals(Rank.LEGEND, result.rank)
        assertEquals(100000, result.currentScore)
        assertNull(result.nextRank)
        assertNull(result.scoreForNextRank)
        assertEquals(1f, result.progress, 0.0001f)
    }
}