package com.abvsoft.compare.domain.model

/**
 * Состояние Испытания дня из хранилища настроек.
 * [lastDay] — номер локального дня последнего завершённого испытания
 * (см. [com.abvsoft.compare.core.util.localEpochDay]); 0 — ещё не играли.
 */
data class DailyChallengeData(
    val lastDay: Long = 0L,
    val streak: Int = 0,
    val score: Int = 0,
    val correct: Int = 0,
    val total: Int = 0,
    /** День, за который израсходована бонусная попытка за рекламу (игра завершена); 0 — не было. */
    val secondAttemptDay: Long = 0L,
    /** День, за который оплачена реклама для бонусной попытки (игра могла не завершиться); 0 — не было. */
    val secondAttemptAdDay: Long = 0L
)
