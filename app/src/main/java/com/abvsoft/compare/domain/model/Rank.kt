package com.abvsoft.compare.domain.model

enum class Rank(
    val minScore: Int
) {
    PLAYER(0),
    BEGINNER(500),
    AMATEUR(1_500),
    EXPERIENCED(3_000),
    EXPERT(5_000),
    MASTER(10_000),
    LEGEND(25_000);

    companion object {
        fun fromScore(totalScore: Int): Rank {
            return entries
                .lastOrNull { totalScore >= it.minScore }
                ?: PLAYER
        }
    }
}