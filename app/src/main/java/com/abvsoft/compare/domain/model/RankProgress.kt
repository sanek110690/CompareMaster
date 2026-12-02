package com.abvsoft.compare.domain.model

import com.abvsoft.compare.R

data class RankProgress(
    val rank: Rank,
    val currentScore: Int,
    val nextRank: Rank?,
    val scoreForNextRank: Int?,
    val progress: Float
)

fun Rank.titleResId(): Int {
    return when (this) {
        Rank.PLAYER -> R.string.rank_player
        Rank.BEGINNER -> R.string.rank_beginner
        Rank.AMATEUR -> R.string.rank_amateur
        Rank.EXPERIENCED -> R.string.rank_experienced
        Rank.EXPERT -> R.string.rank_expert
        Rank.MASTER -> R.string.rank_master
        Rank.LEGEND -> R.string.rank_legend
    }
}

fun Rank.iconResId(): Int {
    return when (this) {
        Rank.PLAYER -> R.drawable.ic_rank_player
        Rank.BEGINNER -> R.drawable.ic_rank_beginner
        Rank.AMATEUR -> R.drawable.ic_rank_amateur
        Rank.EXPERIENCED -> R.drawable.ic_rank_experienced
        Rank.EXPERT -> R.drawable.ic_rank_expert
        Rank.MASTER -> R.drawable.ic_rank_master
        Rank.LEGEND -> R.drawable.ic_rank_legend
    }
}