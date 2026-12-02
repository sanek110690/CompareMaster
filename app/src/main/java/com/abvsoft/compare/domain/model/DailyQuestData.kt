package com.abvsoft.compare.domain.model

/**
 * Ежедневный квест: «сыграй [TARGET_GAMES] партии за сегодня» даёт
 * одно дополнительное вращение колеса.
 *
 * [day] — номер локального дня, к которому относится прогресс
 * (см. [com.abvsoft.compare.core.util.localEpochDay]); 0 — ещё не играли.
 * [extraSpins] — неиспользованные дополнительные вращения.
 */
data class DailyQuestData(
    val day: Long = 0L,
    val gamesPlayed: Int = 0,
    val rewardClaimed: Boolean = false,
    val extraSpins: Int = 0
) {
    companion object {
        /** Сколько партий нужно завершить за день. */
        const val TARGET_GAMES = 3
    }

    /** Партий сыграно в день [today]. */
    fun gamesOn(today: Long): Int = if (day == today) gamesPlayed else 0

    /** Квест выполнен в день [today]. */
    fun isCompletedOn(today: Long): Boolean = gamesOn(today) >= TARGET_GAMES

    /** Награда за [today] уже забрана. */
    fun isRewardClaimedOn(today: Long): Boolean = day == today && rewardClaimed
}
