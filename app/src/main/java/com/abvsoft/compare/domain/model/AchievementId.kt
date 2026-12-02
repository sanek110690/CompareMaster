package com.abvsoft.compare.domain.model

sealed class AchievementId(val id: String) {

    // ─── Игры ────────────────────────────────────────────────
    data object FirstGame : AchievementId("first_game")
    data object Games10 : AchievementId("games_10")
    data object Games50 : AchievementId("games_50")
    data object Games100 : AchievementId("games_100")
    data object Games500 : AchievementId("games_500")

    // ─── Идеальные игры ──────────────────────────────────────
    data object PerfectScore : AchievementId("perfect_score")
    data object Perfect5 : AchievementId("perfect_5")
    data object Perfect10 : AchievementId("perfect_10")
    data object Perfect25 : AchievementId("perfect_25")
    data object Perfect50 : AchievementId("perfect_50")

    // ─── Серии правильных ответов ────────────────────────────
    data object Streak3 : AchievementId("streak_3")
    data object Streak5 : AchievementId("streak_5")
    data object Streak10 : AchievementId("streak_10")
    data object Streak15 : AchievementId("streak_15")
    data object Streak20 : AchievementId("streak_20")
    data object Streak30 : AchievementId("streak_30")
    data object Streak50 : AchievementId("streak_50")

    // ─── Очки в одной игре ───────────────────────────────────
    data object Score100 : AchievementId("score_100")
    data object Score200 : AchievementId("score_200")
    data object Score300 : AchievementId("score_300")
    data object Score400 : AchievementId("score_400")

    // ─── Очки суммарно ───────────────────────────────────────
    data object ScoreOverall500 : AchievementId("score_overall_500")
    data object ScoreOverall1000 : AchievementId("score_overall_1000")
    data object ScoreOverall5000 : AchievementId("score_overall_5000")
    data object ScoreOverall10000 : AchievementId("score_overall_10000")
    data object ScoreOverall25000 : AchievementId("score_overall_25000")
    data object ScoreOverall50000 : AchievementId("score_overall_50000")
    data object ScoreOverall100000 : AchievementId("score_overall_100000")

    // ─── Правильные ответы суммарно ──────────────────────────
    data object Correct50 : AchievementId("correct_50")
    data object Correct100 : AchievementId("correct_100")
    data object Correct500 : AchievementId("correct_500")
    data object Correct1000 : AchievementId("correct_1000")
    data object Correct5000 : AchievementId("correct_5000")
    data object Correct10000 : AchievementId("correct_10000")

    // ─── Мастера режимов ─────────────────────────────────────
    data object ClassicMaster : AchievementId("classic_master")
    data object TimeMaster : AchievementId("time_master")
    data object SurvivalMaster : AchievementId("survival_master")
    data object PerfectMaster : AchievementId("perfect_master")
    data object JourneyMaster : AchievementId("journey_master")

    // ─── Ультра-мастера (50 игр) ─────────────────────────────
    data object ClassicLegend : AchievementId("classic_legend")
    data object TimeLegend : AchievementId("time_legend")
    data object SurvivalLegend : AchievementId("survival_legend")

    // ─── Все режимы ──────────────────────────────────────────
    data object AllModesPlayed : AchievementId("all_modes_played")
    data object AllMasters : AchievementId("all_masters")

    // ─── Journey ─────────────────────────────────────
    data object JourneyFirstLevel : AchievementId("journey_first_level")
    data object JourneyWorld1 : AchievementId("journey_world_1")
    data object JourneyWorld2 : AchievementId("journey_world_2")
    data object JourneyWorld3 : AchievementId("journey_world_3")
    data object JourneyWorld4 : AchievementId("journey_world_4")
    data object JourneyWorld5 : AchievementId("journey_world_5")
    data object JourneyStars30 : AchievementId("journey_stars_30")
    data object JourneyStars60 : AchievementId("journey_stars_60")
    data object JourneyStars90 : AchievementId("journey_stars_90")
    data object JourneyPerfect10 : AchievementId("journey_perfect_10")
    data object JourneyCompleted : AchievementId("journey_completed")

    // ─── Сезонные ивенты ──────────────────────────
    data object EventNewYear : AchievementId("event_holiday")
    data object EventHalloween : AchievementId("event_halloween")
    data object EventSpaceWeek : AchievementId("event_space_week")
    data object EventValentines : AchievementId("event_valentines")
    data object EventWomensDay : AchievementId("event_womens_day")
    data object EventVictoryDay : AchievementId("event_victory_day")

    companion object {
        fun fromId(id: String): AchievementId? = all.find { it.id == id }

        val all = listOf(
            // Игры
            FirstGame, Games10, Games50, Games100, Games500,
            // Идеальные
            PerfectScore, Perfect5, Perfect10, Perfect25, Perfect50,
            // Серии
            Streak3, Streak5, Streak10, Streak15, Streak20, Streak30, Streak50,
            // Очки в игре
            Score100, Score200, Score300, Score400,
            // Очки суммарно
            ScoreOverall500, ScoreOverall1000, ScoreOverall5000,
            ScoreOverall10000, ScoreOverall25000, ScoreOverall50000, ScoreOverall100000,
            // Правильные суммарно
            Correct50, Correct100, Correct500, Correct1000, Correct5000, Correct10000,
            // Мастера
            ClassicMaster, TimeMaster, SurvivalMaster, PerfectMaster, JourneyMaster,
            // Ультра
            ClassicLegend, TimeLegend, SurvivalLegend,
            // Мета
            AllModesPlayed, AllMasters,
            // Ивенты
            EventNewYear, EventHalloween, EventSpaceWeek,
            EventValentines, EventWomensDay, EventVictoryDay
        )
    }
}