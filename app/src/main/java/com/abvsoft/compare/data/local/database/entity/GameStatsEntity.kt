package com.abvsoft.compare.data.local.database.entity

import androidx.room.ColumnInfo

data class GameStatsEntity(
    @ColumnInfo(name = "gamesPlayed")
    val gamesPlayed: Int,
    @ColumnInfo(name = "avgScore")
    val avgScore: Double?,
    @ColumnInfo(name = "avgPercentage")
    val avgPercentage: Double?,
    @ColumnInfo(name = "bestScore")
    val bestScore: Int?,
    @ColumnInfo(name = "totalScore")
    val totalScore: Int?
)

data class TotalStatsEntity(
    @ColumnInfo(name = "gamesPlayed")
    val gamesPlayed: Int,
    @ColumnInfo(name = "avgScore")
    val avgScore: Double?,
    @ColumnInfo(name = "bestScore")
    val bestScore: Int?,
    @ColumnInfo(name = "totalScore")
    val totalScore: Int?
)

data class DailyStatsEntity(
    @ColumnInfo(name = "day")
    val day: String,
    @ColumnInfo(name = "gamesCount")
    val gamesCount: Int,
    @ColumnInfo(name = "avgScore")
    val avgScore: Double?
)