package com.abvsoft.compare.domain.rank

import com.abvsoft.compare.domain.model.Rank
import com.abvsoft.compare.domain.model.RankProgress

object RankCalculator {

    fun calculate(totalScore: Int): RankProgress {
        val rank = calculateRank(totalScore)
        val nextRank = Rank.entries.getOrNull(rank.ordinal + 1) ?: return RankProgress(
            rank = rank,
            currentScore = totalScore,
            nextRank = null,
            scoreForNextRank = null,
            progress = 1f
        )

        val currentThreshold = rank.minScore
        val nextThreshold = nextRank.minScore

        val progress = (
                (totalScore - currentThreshold).toFloat() /
                        (nextThreshold - currentThreshold)
                ).coerceIn(0f, 1f)

        return RankProgress(
            rank = rank,
            currentScore = totalScore,
            nextRank = nextRank,
            scoreForNextRank = nextThreshold,
            progress = progress
        )
    }

    private fun calculateRank(totalScore: Int): Rank {
        return Rank.entries
            .lastOrNull { totalScore >= it.minScore }
            ?: Rank.PLAYER
    }
}