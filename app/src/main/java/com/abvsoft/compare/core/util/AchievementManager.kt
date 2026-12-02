package com.abvsoft.compare.core.util

import com.abvsoft.compare.R
import com.abvsoft.compare.data.local.database.dao.AchievementDao
import com.abvsoft.compare.data.local.database.entity.AchievementEntity
import com.abvsoft.compare.domain.model.Achievement
import com.abvsoft.compare.domain.model.AchievementCondition
import com.abvsoft.compare.domain.model.AchievementId
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.GameResult
import com.abvsoft.compare.domain.model.SeasonalEvent
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class AchievementManager @Inject constructor(
    private val achievementDao: AchievementDao
) {
    private val achievements = listOf(
        // ─── Игры ────────────────────────────────────────────
        Achievement(
            id = AchievementId.FirstGame,
            titleResId = R.string.achievement_first_game_title,
            descriptionResId = R.string.achievement_first_game_desc,
            iconResId = R.drawable.ic_achievement_first_game,
            condition = AchievementCondition.GamesPlayed(1)
        ),
        Achievement(
            id = AchievementId.Games10,
            titleResId = R.string.achievement_games_10_title,
            descriptionResId = R.string.achievement_games_10_desc,
            iconResId = R.drawable.ic_achievement_games_10,
            condition = AchievementCondition.GamesPlayed(10)
        ),
        Achievement(
            id = AchievementId.Games50,
            titleResId = R.string.achievement_games_50_title,
            descriptionResId = R.string.achievement_games_50_desc,
            iconResId = R.drawable.ic_achievement_games_50,
            condition = AchievementCondition.GamesPlayed(50)
        ),
        Achievement(
            id = AchievementId.Games100,
            titleResId = R.string.achievement_games_100_title,
            descriptionResId = R.string.achievement_games_100_desc,
            iconResId = R.drawable.ic_achievement_games_100,
            condition = AchievementCondition.GamesPlayed(100)
        ),
        Achievement(
            id = AchievementId.Games500,
            titleResId = R.string.achievement_games_500_title,
            descriptionResId = R.string.achievement_games_500_desc,
            iconResId = R.drawable.ic_achievement_games_500,
            condition = AchievementCondition.GamesPlayed(500)
        ),

        // ─── Идеальные игры ──────────────────────────────────
        Achievement(
            id = AchievementId.PerfectScore,
            titleResId = R.string.achievement_perfect_score_title,
            descriptionResId = R.string.achievement_perfect_score_desc,
            iconResId = R.drawable.ic_achievement_perfect_score,
            condition = AchievementCondition.PerfectGames(1)
        ),
        Achievement(
            id = AchievementId.Perfect5,
            titleResId = R.string.achievement_perfect_5_title,
            descriptionResId = R.string.achievement_perfect_5_desc,
            iconResId = R.drawable.ic_achievement_perfect_5,
            condition = AchievementCondition.PerfectGames(5)
        ),
        Achievement(
            id = AchievementId.Perfect10,
            titleResId = R.string.achievement_perfect_10_title,
            descriptionResId = R.string.achievement_perfect_10_desc,
            iconResId = R.drawable.ic_achievement_perfect_10,
            condition = AchievementCondition.PerfectGames(10)
        ),
        Achievement(
            id = AchievementId.Perfect25,
            titleResId = R.string.achievement_perfect_25_title,
            descriptionResId = R.string.achievement_perfect_25_desc,
            iconResId = R.drawable.ic_achievement_perfect_25,
            condition = AchievementCondition.PerfectGames(25)
        ),
        Achievement(
            id = AchievementId.Perfect50,
            titleResId = R.string.achievement_perfect_50_title,
            descriptionResId = R.string.achievement_perfect_50_desc,
            iconResId = R.drawable.ic_achievement_perfect_50,
            condition = AchievementCondition.PerfectGames(50)
        ),

        // ─── Серии ───────────────────────────────────────────
        Achievement(
            id = AchievementId.Streak3,
            titleResId = R.string.achievement_streak_3_title,
            descriptionResId = R.string.achievement_streak_3_desc,
            iconResId = R.drawable.ic_achievement_streak_3,
            condition = AchievementCondition.CorrectStreak(3)
        ),
        Achievement(
            id = AchievementId.Streak5,
            titleResId = R.string.achievement_streak_5_title,
            descriptionResId = R.string.achievement_streak_5_desc,
            iconResId = R.drawable.ic_achievement_streak_5,
            condition = AchievementCondition.CorrectStreak(5)
        ),
        Achievement(
            id = AchievementId.Streak10,
            titleResId = R.string.achievement_streak_10_title,
            descriptionResId = R.string.achievement_streak_10_desc,
            iconResId = R.drawable.ic_achievement_streak_10,
            condition = AchievementCondition.CorrectStreak(10)
        ),
        Achievement(
            id = AchievementId.Streak15,
            titleResId = R.string.achievement_streak_15_title,
            descriptionResId = R.string.achievement_streak_15_desc,
            iconResId = R.drawable.ic_achievement_streak_15,
            condition = AchievementCondition.CorrectStreak(15)
        ),
        Achievement(
            id = AchievementId.Streak20,
            titleResId = R.string.achievement_streak_20_title,
            descriptionResId = R.string.achievement_streak_20_desc,
            iconResId = R.drawable.ic_achievement_streak_20,
            condition = AchievementCondition.CorrectStreak(20)
        ),
        Achievement(
            id = AchievementId.Streak30,
            titleResId = R.string.achievement_streak_30_title,
            descriptionResId = R.string.achievement_streak_30_desc,
            iconResId = R.drawable.ic_achievement_streak_30,
            condition = AchievementCondition.CorrectStreak(30)
        ),
        Achievement(
            id = AchievementId.Streak50,
            titleResId = R.string.achievement_streak_50_title,
            descriptionResId = R.string.achievement_streak_50_desc,
            iconResId = R.drawable.ic_achievement_streak_50,
            condition = AchievementCondition.CorrectStreak(50)
        ),

        // ─── Очки в одной игре ───────────────────────────────
        Achievement(
            id = AchievementId.Score100,
            titleResId = R.string.achievement_score_100_title,
            descriptionResId = R.string.achievement_score_100_desc,
            iconResId = R.drawable.ic_achievement_score_100,
            condition = AchievementCondition.TotalScore(100)
        ),
        Achievement(
            id = AchievementId.Score200,
            titleResId = R.string.achievement_score_200_title,
            descriptionResId = R.string.achievement_score_200_desc,
            iconResId = R.drawable.ic_achievement_score_200,
            condition = AchievementCondition.TotalScore(200)
        ),
        Achievement(
            id = AchievementId.Score300,
            titleResId = R.string.achievement_score_300_title,
            descriptionResId = R.string.achievement_score_300_desc,
            iconResId = R.drawable.ic_achievement_score_300,
            condition = AchievementCondition.TotalScore(300)
        ),
        Achievement(
            id = AchievementId.Score400,
            titleResId = R.string.achievement_score_400_title,
            descriptionResId = R.string.achievement_score_400_desc,
            iconResId = R.drawable.ic_achievement_score_400,
            condition = AchievementCondition.TotalScore(400)
        ),

        // ─── Очки суммарно ───────────────────────────────────
        Achievement(
            id = AchievementId.ScoreOverall500,
            titleResId = R.string.achievement_score_overall_500_title,
            descriptionResId = R.string.achievement_score_overall_500_desc,
            iconResId = R.drawable.ic_achievement_score_overall_500,
            condition = AchievementCondition.TotalScoreOverall(500)
        ),
        Achievement(
            id = AchievementId.ScoreOverall1000,
            titleResId = R.string.achievement_score_overall_1000_title,
            descriptionResId = R.string.achievement_score_overall_1000_desc,
            iconResId = R.drawable.ic_achievement_score_overall_1000,
            condition = AchievementCondition.TotalScoreOverall(1000)
        ),
        Achievement(
            id = AchievementId.ScoreOverall5000,
            titleResId = R.string.achievement_score_overall_5000_title,
            descriptionResId = R.string.achievement_score_overall_5000_desc,
            iconResId = R.drawable.ic_achievement_score_overall_5000,
            condition = AchievementCondition.TotalScoreOverall(5000)
        ),
        Achievement(
            id = AchievementId.ScoreOverall10000,
            titleResId = R.string.achievement_score_overall_10000_title,
            descriptionResId = R.string.achievement_score_overall_10000_desc,
            iconResId = R.drawable.ic_achievement_score_overall_10000,
            condition = AchievementCondition.TotalScoreOverall(10000)
        ),
        Achievement(
            id = AchievementId.ScoreOverall25000,
            titleResId = R.string.achievement_score_overall_25000_title,
            descriptionResId = R.string.achievement_score_overall_25000_desc,
            iconResId = R.drawable.ic_achievement_score_overall_25000,
            condition = AchievementCondition.TotalScoreOverall(25000)
        ),
        Achievement(
            id = AchievementId.ScoreOverall50000,
            titleResId = R.string.achievement_score_overall_50000_title,
            descriptionResId = R.string.achievement_score_overall_50000_desc,
            iconResId = R.drawable.ic_achievement_score_overall_50000,
            condition = AchievementCondition.TotalScoreOverall(50000)
        ),
        Achievement(
            id = AchievementId.ScoreOverall100000,
            titleResId = R.string.achievement_score_overall_100000_title,
            descriptionResId = R.string.achievement_score_overall_100000_desc,
            iconResId = R.drawable.ic_achievement_score_overall_100000,
            condition = AchievementCondition.TotalScoreOverall(100000)
        ),

        // ─── Правильные ответы суммарно ──────────────────────
        Achievement(
            id = AchievementId.Correct50,
            titleResId = R.string.achievement_correct_50_title,
            descriptionResId = R.string.achievement_correct_50_desc,
            iconResId = R.drawable.ic_achievement_correct_50,
            condition = AchievementCondition.TotalCorrectAnswers(50)
        ),
        Achievement(
            id = AchievementId.Correct100,
            titleResId = R.string.achievement_correct_100_title,
            descriptionResId = R.string.achievement_correct_100_desc,
            iconResId = R.drawable.ic_achievement_correct_100,
            condition = AchievementCondition.TotalCorrectAnswers(100)
        ),
        Achievement(
            id = AchievementId.Correct500,
            titleResId = R.string.achievement_correct_500_title,
            descriptionResId = R.string.achievement_correct_500_desc,
            iconResId = R.drawable.ic_achievement_correct_500,
            condition = AchievementCondition.TotalCorrectAnswers(500)
        ),
        Achievement(
            id = AchievementId.Correct1000,
            titleResId = R.string.achievement_correct_1000_title,
            descriptionResId = R.string.achievement_correct_1000_desc,
            iconResId = R.drawable.ic_achievement_correct_1000,
            condition = AchievementCondition.TotalCorrectAnswers(1000)
        ),
        Achievement(
            id = AchievementId.Correct5000,
            titleResId = R.string.achievement_correct_5000_title,
            descriptionResId = R.string.achievement_correct_5000_desc,
            iconResId = R.drawable.ic_achievement_correct_5000,
            condition = AchievementCondition.TotalCorrectAnswers(5000)
        ),
        Achievement(
            id = AchievementId.Correct10000,
            titleResId = R.string.achievement_correct_10000_title,
            descriptionResId = R.string.achievement_correct_10000_desc,
            iconResId = R.drawable.ic_achievement_correct_10000,
            condition = AchievementCondition.TotalCorrectAnswers(10000)
        ),

        // ─── Мастера режимов ─────────────────────────────────
        Achievement(
            id = AchievementId.ClassicMaster,
            titleResId = R.string.achievement_classic_master_title,
            descriptionResId = R.string.achievement_classic_master_desc,
            iconResId = R.drawable.ic_achievement_classic_master,
            condition = AchievementCondition.ModeMaster(GameMode.Classic.id, 10)
        ),
        Achievement(
            id = AchievementId.TimeMaster,
            titleResId = R.string.achievement_time_master_title,
            descriptionResId = R.string.achievement_time_master_desc,
            iconResId = R.drawable.ic_achievement_time_master,
            condition = AchievementCondition.ModeMaster(GameMode.TimeAttack.id, 10)
        ),
        Achievement(
            id = AchievementId.SurvivalMaster,
            titleResId = R.string.achievement_survival_master_title,
            descriptionResId = R.string.achievement_survival_master_desc,
            iconResId = R.drawable.ic_achievement_survival_master,
            condition = AchievementCondition.ModeMaster(GameMode.Survival.id, 10)
        ),
        Achievement(
            id = AchievementId.PerfectMaster,
            titleResId = R.string.achievement_perfect_master_title,
            descriptionResId = R.string.achievement_perfect_master_desc,
            iconResId = R.drawable.ic_achievement_perfect_master,
            condition = AchievementCondition.ModeMaster(GameMode.Perfect.id, 10)
        ),
        Achievement(
            id = AchievementId.JourneyMaster,
            titleResId = R.string.achievement_journey_master_title,
            descriptionResId = R.string.achievement_journey_master_desc,
            iconResId = R.drawable.ic_achievement_journey_master,
            condition = AchievementCondition.ModeMaster(GameMode.Journey.id, 5)
        ),

        // ─── Ультра-мастера ──────────────────────────────────
        Achievement(
            id = AchievementId.ClassicLegend,
            titleResId = R.string.achievement_classic_legend_title,
            descriptionResId = R.string.achievement_classic_legend_desc,
            iconResId = R.drawable.ic_achievement_classic_legend,
            condition = AchievementCondition.ModeMaster(GameMode.Classic.id, 50)
        ),
        Achievement(
            id = AchievementId.TimeLegend,
            titleResId = R.string.achievement_time_legend_title,
            descriptionResId = R.string.achievement_time_legend_desc,
            iconResId = R.drawable.ic_achievement_time_legend,
            condition = AchievementCondition.ModeMaster(GameMode.TimeAttack.id, 50)
        ),
        Achievement(
            id = AchievementId.SurvivalLegend,
            titleResId = R.string.achievement_survival_legend_title,
            descriptionResId = R.string.achievement_survival_legend_desc,
            iconResId = R.drawable.ic_achievement_survival_legend,
            condition = AchievementCondition.ModeMaster(GameMode.Survival.id, 50)
        ),

        // ─── Все режимы / все мастера ────────────────────────
        Achievement(
            id = AchievementId.AllModesPlayed,
            titleResId = R.string.achievement_all_modes_played_title,
            descriptionResId = R.string.achievement_all_modes_played_desc,
            iconResId = R.drawable.ic_achievement_all_modes_played,
            condition = AchievementCondition.AllModesPlayed(5)
        ),
        Achievement(
            id = AchievementId.AllMasters,
            titleResId = R.string.achievement_all_masters_title,
            descriptionResId = R.string.achievement_all_masters_desc,
            iconResId = R.drawable.ic_achievement_all_masters,
            condition = AchievementCondition.AllMasters
        ),
        // ─── Journey ─────────────────────────────────────────
        Achievement(
            id = AchievementId.JourneyFirstLevel,
            titleResId = R.string.achievement_journey_first_level_title,
            descriptionResId = R.string.achievement_journey_first_level_desc,
            iconResId = R.drawable.ic_achievement_journey_first_level,
            condition = AchievementCondition.JourneyLevelsCompleted(1)
        ),
        Achievement(
            id = AchievementId.JourneyWorld1,
            titleResId = R.string.achievement_journey_world_1_title,
            descriptionResId = R.string.achievement_journey_world_1_desc,
            iconResId = R.drawable.ic_achievement_journey_world_1,
            condition = AchievementCondition.JourneyWorldCompleted(0)
        ),
        Achievement(
            id = AchievementId.JourneyWorld2,
            titleResId = R.string.achievement_journey_world_2_title,
            descriptionResId = R.string.achievement_journey_world_2_desc,
            iconResId = R.drawable.ic_achievement_journey_world_2,
            condition = AchievementCondition.JourneyWorldCompleted(1)
        ),
        Achievement(
            id = AchievementId.JourneyWorld3,
            titleResId = R.string.achievement_journey_world_3_title,
            descriptionResId = R.string.achievement_journey_world_3_desc,
            iconResId = R.drawable.ic_achievement_journey_world_3,
            condition = AchievementCondition.JourneyWorldCompleted(2)
        ),
        Achievement(
            id = AchievementId.JourneyWorld4,
            titleResId = R.string.achievement_journey_world_4_title,
            descriptionResId = R.string.achievement_journey_world_4_desc,
            iconResId = R.drawable.ic_achievement_journey_world_4,
            condition = AchievementCondition.JourneyWorldCompleted(3)
        ),
        Achievement(
            id = AchievementId.JourneyWorld5,
            titleResId = R.string.achievement_journey_world_5_title,
            descriptionResId = R.string.achievement_journey_world_5_desc,
            iconResId = R.drawable.ic_achievement_journey_world_5,
            condition = AchievementCondition.JourneyWorldCompleted(4)
        ),
        Achievement(
            id = AchievementId.JourneyStars30,
            titleResId = R.string.achievement_journey_stars_30_title,
            descriptionResId = R.string.achievement_journey_stars_30_desc,
            iconResId = R.drawable.ic_achievement_journey_stars_30,
            condition = AchievementCondition.JourneyStarsEarned(30)
        ),
        Achievement(
            id = AchievementId.JourneyStars60,
            titleResId = R.string.achievement_journey_stars_60_title,
            descriptionResId = R.string.achievement_journey_stars_60_desc,
            iconResId = R.drawable.ic_achievement_journey_stars_60,
            condition = AchievementCondition.JourneyStarsEarned(60)
        ),
        Achievement(
            id = AchievementId.JourneyStars90,
            titleResId = R.string.achievement_journey_stars_90_title,
            descriptionResId = R.string.achievement_journey_stars_90_desc,
            iconResId = R.drawable.ic_achievement_journey_stars_90,
            condition = AchievementCondition.JourneyStarsEarned(90)
        ),
        Achievement(
            id = AchievementId.JourneyPerfect10,
            titleResId = R.string.achievement_journey_perfect_10_title,
            descriptionResId = R.string.achievement_journey_perfect_10_desc,
            iconResId = R.drawable.ic_achievement_journey_perfect_10,
            condition = AchievementCondition.JourneyPerfectLevel(10)
        ),
        Achievement(
            id = AchievementId.JourneyCompleted,
            titleResId = R.string.achievement_journey_completed_title,
            descriptionResId = R.string.achievement_journey_completed_desc,
            iconResId = R.drawable.ic_achievement_journey_completed,
            condition = AchievementCondition.JourneyLevelsCompleted(30)
        ),

        // ─── Сезонные ивенты ────────────────────────────────
        Achievement(
            id = AchievementId.EventNewYear,
            titleResId = R.string.achievement_event_holiday_title,
            descriptionResId = R.string.achievement_event_holiday_desc,
            iconResId = R.drawable.ic_event_holiday,
            condition = AchievementCondition.EventCompleted("holiday", 44)
        ),
        Achievement(
            id = AchievementId.EventHalloween,
            titleResId = R.string.achievement_event_halloween_title,
            descriptionResId = R.string.achievement_event_halloween_desc,
            iconResId = R.drawable.ic_event_halloween,
            condition = AchievementCondition.EventCompleted("halloween", 7)
        ),
        Achievement(
            id = AchievementId.EventSpaceWeek,
            titleResId = R.string.achievement_event_space_week_title,
            descriptionResId = R.string.achievement_event_space_week_desc,
            iconResId = R.drawable.ic_event_space_week,
            condition = AchievementCondition.EventCompleted("space_week", 12)
        ),
        Achievement(
            id = AchievementId.EventValentines,
            titleResId = R.string.achievement_event_valentines_title,
            descriptionResId = R.string.achievement_event_valentines_desc,
            iconResId = R.drawable.ic_event_valentines,
            condition = AchievementCondition.EventCompleted("valentines", 14)
        ),
        Achievement(
            id = AchievementId.EventWomensDay,
            titleResId = R.string.achievement_event_womens_day_title,
            descriptionResId = R.string.achievement_event_womens_day_desc,
            iconResId = R.drawable.ic_event_womens_day,
            condition = AchievementCondition.EventCompleted("womens_day", 8)
        ),
        Achievement(
            id = AchievementId.EventVictoryDay,
            titleResId = R.string.achievement_event_victory_day_title,
            descriptionResId = R.string.achievement_event_victory_day_desc,
            iconResId = R.drawable.ic_event_victory_day,
            condition = AchievementCondition.EventCompleted("victory_day", 9)
        ),
    )

    fun getAchievements(): Flow<List<Achievement>> {
        return achievementDao.getAll().map { entities ->
            val entityById = entities.associateBy { it.id }

            achievements.map { achievement ->
                val entity = entityById[achievement.id.id]

                achievement.copy(
                    isUnlocked = entity?.isUnlocked ?: false,
                    progress = entity?.progress ?: 0,
                    targetProgress = getTargetProgress(achievement),
                    unlockedAt = entity?.unlockedAt
                )
            }
        }
    }

    /**
     * Данные для экрана «Коллекция карточек»: по каждому сезонному ивенту —
     * открыта ли карточка (ачивка EventCompleted получена) и сколько дней
     * пройдено. Источник истины — та же ачивка, что и в сетке достижений:
     * «собрал карточку» = «прошёл ивент полностью».
     */
    suspend fun getEventCardData(): List<Pair<SeasonalEvent, Boolean>> {
        val entities = achievementDao.getAll().first()
        val unlockedById = entities.filter { it.isUnlocked }.map { it.id }.toSet()
        return SeasonalEvent.entries.map { event ->
            val achievementId = "event_${event.id}"
            event to (achievementId in unlockedById)
        }
    }

    /**
     * Сбрасывает прогресс достижений.
     *
     * Каталог достижений — константный список в этом классе, поэтому сброс
     * означает удаление их состояния из БД: getAchievements() снова отдаст
     * их закрытыми и с нулевым прогрессом.
     */
    suspend fun clearAll() {
        achievementDao.clearAll()
    }

    suspend fun checkAchievements(
        gameResult: GameResult,
        totalGamesCount: Int,
        modeGamesCount: Map<String, Int>,
        totalCorrectAnswers: Int,
        streak: Int,
        perfectGamesCount: Int,
        totalScore: Int,
        // ─── Journey ─────────────────────────────────────
        journeyLevelsCompleted: Int = 0,
        journeyStarsEarned: Int = 0,
        journeyWorldsCompleted: Int = 0,
        journeyPerfectLevels: Int = 0,
        // ─── Сезонные ивенты ─────────────────────────────
        eventDaysCompleted: Map<String, Int> = emptyMap()
    ): List<Achievement> {
        val newlyUnlocked = mutableListOf<Achievement>()

        for (achievement in achievements) {
            if (achievement.condition is AchievementCondition.AllMasters) continue

            val entity = achievementDao.getById(achievement.id.id)
            if (entity?.isUnlocked == true) continue

            val isUnlocked = when (val condition = achievement.condition) {
                is AchievementCondition.GamesPlayed -> totalGamesCount >= condition.count
                is AchievementCondition.PerfectGames -> perfectGamesCount >= condition.count
                is AchievementCondition.TotalScore -> gameResult.score >= condition.score
                is AchievementCondition.TotalScoreOverall -> totalScore >= condition.score
                is AchievementCondition.CorrectStreak -> streak >= condition.count
                is AchievementCondition.ModeMaster ->
                    (modeGamesCount[condition.modeId] ?: 0) >= condition.gamesCount

                is AchievementCondition.TotalCorrectAnswers -> totalCorrectAnswers >= condition.count
                is AchievementCondition.AllModesPlayed ->
                    GameMode.allModes.all { (modeGamesCount[it.id] ?: 0) >= condition.gamesCount }
                is AchievementCondition.JourneyLevelsCompleted ->
                    journeyLevelsCompleted >= condition.count

                is AchievementCondition.JourneyStarsEarned ->
                    journeyStarsEarned >= condition.count

                is AchievementCondition.JourneyWorldCompleted ->
                    journeyWorldsCompleted > condition.worldIndex

                is AchievementCondition.JourneyPerfectLevel ->
                    journeyPerfectLevels >= condition.count

                is AchievementCondition.EventCompleted ->
                    (eventDaysCompleted[condition.eventId] ?: 0) >= condition.maxDays
            }

            if (isUnlocked) {
                val unlockedAt = System.currentTimeMillis()
                achievementDao.upsert(
                    AchievementEntity(
                        id = achievement.id.id,
                        isUnlocked = true,
                        unlockedAt = unlockedAt,
                        progress = getTargetProgress(achievement)
                    )
                )
                newlyUnlocked.add(
                    achievement.copy(
                        isUnlocked = true,
                        unlockedAt = unlockedAt
                    )
                )
            } else {
                val progress = calculateProgress(
                    achievement, gameResult, totalGamesCount, modeGamesCount,
                    totalCorrectAnswers, streak, perfectGamesCount, totalScore,
                    journeyLevelsCompleted, journeyStarsEarned,
                    journeyWorldsCompleted, journeyPerfectLevels,
                    eventDaysCompleted
                )
                if (progress > (entity?.progress ?: 0)) {
                    achievementDao.upsert(
                        AchievementEntity(
                            id = achievement.id.id,
                            isUnlocked = false,
                            progress = progress
                        )
                    )
                }
            }
        }

        // AllMasters
        val allMastersAchievement = achievements.find { it.id == AchievementId.AllMasters }
        if (allMastersAchievement != null) {
            val entity = achievementDao.getById(AchievementId.AllMasters.id)
            if (entity?.isUnlocked != true) {
                val masterIds = listOf(
                    AchievementId.ClassicMaster.id,
                    AchievementId.TimeMaster.id,
                    AchievementId.SurvivalMaster.id,
                    AchievementId.PerfectMaster.id,
                    AchievementId.JourneyMaster.id
                )
                val allUnlocked = masterIds.all { id ->
                    achievementDao.getById(id)?.isUnlocked == true
                }
                if (allUnlocked) {
                    val unlockedAt = System.currentTimeMillis()
                    achievementDao.upsert(
                        AchievementEntity(
                            id = AchievementId.AllMasters.id,
                            isUnlocked = true,
                            unlockedAt = unlockedAt,
                            progress = 1
                        )
                    )
                    newlyUnlocked.add(
                        allMastersAchievement.copy(
                            isUnlocked = true,
                            unlockedAt = unlockedAt
                        )
                    )
                }
            }
        }

        return newlyUnlocked
    }

    private fun calculateProgress(
        achievement: Achievement,
        gameResult: GameResult,
        totalGamesCount: Int,
        modeGamesCount: Map<String, Int>,
        totalCorrectAnswers: Int,
        streak: Int,
        perfectGamesCount: Int,
        totalScore: Int,
        journeyLevelsCompleted: Int = 0,
        journeyStarsEarned: Int = 0,
        journeyWorldsCompleted: Int = 0,
        journeyPerfectLevels: Int = 0,
        eventDaysCompleted: Map<String, Int> = emptyMap()
    ): Int {
        return when (val condition = achievement.condition) {
            is AchievementCondition.GamesPlayed -> totalGamesCount.coerceAtMost(condition.count)
            is AchievementCondition.PerfectGames -> perfectGamesCount.coerceAtMost(condition.count)
            is AchievementCondition.TotalScore -> gameResult.score.coerceAtMost(condition.score)
            is AchievementCondition.TotalScoreOverall -> totalScore.coerceAtMost(condition.score)
            is AchievementCondition.CorrectStreak -> streak.coerceAtMost(condition.count)
            is AchievementCondition.ModeMaster ->
                (modeGamesCount[condition.modeId] ?: 0).coerceAtMost(condition.gamesCount)

            is AchievementCondition.TotalCorrectAnswers ->
                totalCorrectAnswers.coerceAtMost(condition.count)

            is AchievementCondition.AllModesPlayed -> {
                val minGames = GameMode.allModes.minOf { modeGamesCount[it.id] ?: 0 }
                minGames.coerceAtMost(condition.gamesCount)
            }

            is AchievementCondition.AllMasters -> 0
            is AchievementCondition.JourneyLevelsCompleted ->
                journeyLevelsCompleted.coerceAtMost(condition.count)

            is AchievementCondition.JourneyStarsEarned ->
                journeyStarsEarned.coerceAtMost(condition.count)

            is AchievementCondition.JourneyWorldCompleted ->
                journeyWorldsCompleted.coerceAtMost(condition.worldIndex + 1)

            is AchievementCondition.JourneyPerfectLevel ->
                journeyPerfectLevels.coerceAtMost(condition.count)

            is AchievementCondition.EventCompleted ->
                (eventDaysCompleted[condition.eventId] ?: 0).coerceAtMost(condition.maxDays)
        }
    }

    private fun getTargetProgress(achievement: Achievement): Int {
        return when (val condition = achievement.condition) {
            is AchievementCondition.GamesPlayed -> condition.count
            is AchievementCondition.PerfectGames -> condition.count
            is AchievementCondition.TotalScore -> condition.score
            is AchievementCondition.TotalScoreOverall -> condition.score
            is AchievementCondition.CorrectStreak -> condition.count
            is AchievementCondition.ModeMaster -> condition.gamesCount
            is AchievementCondition.TotalCorrectAnswers -> condition.count
            is AchievementCondition.AllModesPlayed -> condition.gamesCount
            is AchievementCondition.AllMasters -> 1
            is AchievementCondition.JourneyLevelsCompleted -> condition.count
            is AchievementCondition.JourneyStarsEarned -> condition.count
            is AchievementCondition.JourneyWorldCompleted -> condition.worldIndex + 1
            is AchievementCondition.JourneyPerfectLevel -> condition.count

            is AchievementCondition.EventCompleted -> condition.maxDays
        }
    }
}