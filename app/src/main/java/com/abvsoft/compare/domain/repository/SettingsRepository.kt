package com.abvsoft.compare.domain.repository

import com.abvsoft.compare.domain.model.DailyChallengeData
import com.abvsoft.compare.domain.model.DailyQuestData
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.WheelData
import com.abvsoft.compare.domain.model.WheelReward
import kotlinx.coroutines.flow.Flow

interface SettingsRepository {
    fun isSoundEnabled(): Flow<Boolean>
    fun isMusicEnabled(): Flow<Boolean>
    fun isVibrationEnabled(): Flow<Boolean>
    suspend fun setSoundEnabled(enabled: Boolean)
    suspend fun setMusicEnabled(enabled: Boolean)
    suspend fun setVibrationEnabled(enabled: Boolean)
    fun isRemindersEnabled(): Flow<Boolean>
    suspend fun setRemindersEnabled(enabled: Boolean)
    fun isOnboardingCompleted(): Flow<Boolean>
    suspend fun setOnboardingCompleted(completed: Boolean)

    /** 0 = Микс (как раньше), 1–4 = явный выбор сложности. */
    fun observeSelectedDifficulty(): Flow<Int>
    suspend fun getSelectedDifficulty(): Int
    suspend fun setSelectedDifficulty(difficulty: Int)

    /**
     * Выбранные жанры (только music): pipe-разделённый список
     * "rock|metal|pop|hiphop|electronic|jazz", пусто = все.
     */
    fun observeSelectedGenres(): Flow<String>
    suspend fun setSelectedGenres(genres: String)

    /** Id последнего показанного в пуше факта ("" — ещё не показывали). */
    suspend fun getLastFactQuestionId(): String
    suspend fun setLastFactQuestionId(id: String)

    /** Испытание дня: дата последнего завершения, серия и результат дня. */
    fun observeDailyChallenge(): Flow<DailyChallengeData>
    suspend fun completeDailyChallenge(
        dayNumber: Long,
        score: Int,
        correct: Int,
        total: Int,
        secondAttempt: Boolean = false
    )

    /** Сезонные ивенты (Новый год, Хэллоуин…): данные и завершение. */
    fun observeEventData(eventId: String): Flow<EventChallengeData>
    suspend fun completeEventChallenge(
        eventId: String,
        seasonDay: Int,
        score: Int,
        correct: Int,
        total: Int,
        secondAttempt: Boolean = false
    )

    /** Пометка: реклама для бонусной попытки дня оплачена. */
    suspend fun setDailySecondAttemptAdDay(dayNumber: Long)
    /** Пометка: реклама для бонусной попытки ивента оплачена. */
    suspend fun setEventSecondAttemptAdDay(eventId: String, seasonDay: Int)

    /** Колесо фортуны: день последней прокрутки и активные призы. */
    fun observeWheelData(): Flow<WheelData>
    suspend fun getWheelDoubleScoreUntil(): Long
    suspend fun getFreeHintCount(reward: WheelReward): Int
    /** Списывает заряд бесплатной подсказки; false — заряда не было. */
    suspend fun consumeFreeHint(reward: WheelReward): Boolean
    suspend fun recordWheelSpin(dayNumber: Long, nowMillis: Long, reward: WheelReward)

    /** Ежедневный квест «сыграй N партий» → дополнительное вращение. */
    fun observeDailyQuest(): Flow<DailyQuestData>
    suspend fun recordGamePlayedForQuest(dayNumber: Long)
    /** Забирает награду квеста; true — награда начислена сейчас. */
    suspend fun claimQuestReward(dayNumber: Long): Boolean

    suspend fun getLastPlayedTimestamp(): Long

    suspend fun updateLastPlayedTimestamp()
    suspend fun hasAskedForNotifications(): Boolean
    suspend fun setAskedForNotifications(asked: Boolean)
    suspend fun getLastReminderTimestamp(): Long

    suspend fun updateLastReminderTimestamp()
}