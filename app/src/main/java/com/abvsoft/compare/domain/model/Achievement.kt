package com.abvsoft.compare.domain.model

import androidx.annotation.DrawableRes
import androidx.annotation.StringRes

data class Achievement(
    val id: AchievementId,
    @param:StringRes val titleResId: Int,
    @param:StringRes val descriptionResId: Int,
    @param:DrawableRes val iconResId: Int,
    val condition: AchievementCondition,
    var isUnlocked: Boolean = false,
    var progress: Int = 0,
    val targetProgress: Int = 1,
    val unlockedAt: Long? = null
)

sealed class AchievementCondition {
    data class GamesPlayed(val count: Int) : AchievementCondition()
    data class PerfectGames(val count: Int) : AchievementCondition()
    data class TotalScore(val score: Int) : AchievementCondition()          // в одной игре
    data class TotalScoreOverall(val score: Int) : AchievementCondition()  // суммарно
    data class CorrectStreak(val count: Int) : AchievementCondition()
    data class ModeMaster(val modeId: String, val gamesCount: Int) : AchievementCondition()
    data class TotalCorrectAnswers(val count: Int) : AchievementCondition()
    data class AllModesPlayed(val gamesCount: Int) : AchievementCondition()  // сыграть во все режимы N раз
    data object AllMasters : AchievementCondition()                          // все ModeMaster получены
    // ─── Journey ─────────────────────────────────────
    data class JourneyLevelsCompleted(val count: Int) : AchievementCondition()
    data class JourneyStarsEarned(val count: Int) : AchievementCondition()
    data class JourneyWorldCompleted(val worldIndex: Int) : AchievementCondition()
    data class JourneyPerfectLevel(val count: Int) : AchievementCondition()
    // ─── Сезонные ивенты ─────────────────────────────
    data class EventCompleted(val eventId: String, val maxDays: Int) : AchievementCondition()
}