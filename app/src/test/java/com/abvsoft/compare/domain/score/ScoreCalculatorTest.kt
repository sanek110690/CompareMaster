package com.abvsoft.compare.domain.score

import com.abvsoft.compare.domain.model.Difficulty
import com.abvsoft.compare.domain.model.GameMode
import junit.framework.TestCase
import org.junit.Test

class ScoreCalculatorTest {
    @Test
    fun `base question gives 10 points`() {
        val result = ScoreCalculator.calculate(
            mode = GameMode.Classic,
            difficulty = Difficulty.EASY,
            streak = 1
        )
        TestCase.assertEquals(10, result)
    }

    @Test
    fun `difficulty 4 doubles points`() {
        val result = ScoreCalculator.calculate(
            mode = GameMode.Classic,
            difficulty = Difficulty.EXPERT,
            streak = 1
        )
        TestCase.assertEquals(25, result)  // 10 * 2.5
    }

    @Test
    fun `streak 10 caps at x2`() {
        val result = ScoreCalculator.calculate(
            mode = GameMode.Classic,
            difficulty = Difficulty.EASY,
            streak = 20
        )
        TestCase.assertEquals(20, result)  // 10 * 1.0 * 2.0
    }
}