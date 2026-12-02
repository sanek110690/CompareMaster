package com.abvsoft.compare.domain.model

/**
 * Состояние сезонного ивента из хранилища настроек.
 * [lastDay] — день сезона (1..N) последнего завершённого испытания
 * (см. [SeasonalEvent.seasonDay]); 0 — ещё не играли.
 */
data class EventChallengeData(
    val lastDay: Int = 0,
    val streak: Int = 0,
    val score: Int = 0,
    val correct: Int = 0,
    val total: Int = 0,
    /** День сезона, за который израсходована бонусная попытка за рекламу (игра завершена); 0 — не было. */
    val secondAttemptDay: Int = 0,
    /** День сезона, за который оплачена реклама для бонусной попытки (игра могла не завершиться); 0 — не было. */
    val secondAttemptAdDay: Int = 0
)