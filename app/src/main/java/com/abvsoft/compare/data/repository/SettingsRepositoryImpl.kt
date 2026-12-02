package com.abvsoft.compare.data.repository

import com.abvsoft.compare.data.local.datastore.SettingsDataStore
import com.abvsoft.compare.domain.model.DailyChallengeData
import com.abvsoft.compare.domain.model.DailyQuestData
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.WheelData
import com.abvsoft.compare.domain.model.WheelReward
import com.abvsoft.compare.domain.repository.SettingsRepository
import kotlinx.coroutines.flow.Flow
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class SettingsRepositoryImpl @Inject constructor(
    private val settingsDataStore: SettingsDataStore
) : SettingsRepository {

    override fun isSoundEnabled(): Flow<Boolean> = settingsDataStore.isSoundEnabled
    override fun isMusicEnabled(): Flow<Boolean> = settingsDataStore.isMusicEnabled
    override fun isVibrationEnabled(): Flow<Boolean> = settingsDataStore.isVibrationEnabled
    override fun isRemindersEnabled(): Flow<Boolean> = settingsDataStore.isRemindersEnabled

    override suspend fun setSoundEnabled(enabled: Boolean) =
        settingsDataStore.setSoundEnabled(enabled)

    override suspend fun setMusicEnabled(enabled: Boolean) =
        settingsDataStore.setMusicEnabled(enabled)

    override suspend fun setVibrationEnabled(enabled: Boolean) =
        settingsDataStore.setVibrationEnabled(enabled)

    override suspend fun setRemindersEnabled(enabled: Boolean) =
        settingsDataStore.setRemindersEnabled(enabled)

    override fun isOnboardingCompleted(): Flow<Boolean> =
        settingsDataStore.isOnboardingCompleted

    override suspend fun setOnboardingCompleted(completed: Boolean) {
        settingsDataStore.setOnboardingCompleted(completed)
    }

    override suspend fun setDailySecondAttemptAdDay(dayNumber: Long) {
        settingsDataStore.setDailySecondAttemptAdDay(dayNumber)
    }

    override suspend fun setEventSecondAttemptAdDay(eventId: String, seasonDay: Int) {
        settingsDataStore.setEventSecondAttemptAdDay(eventId, seasonDay)
    }

    override fun observeSelectedDifficulty(): Flow<Int> =
        settingsDataStore.selectedDifficulty

    override suspend fun getSelectedDifficulty(): Int =
        settingsDataStore.getSelectedDifficulty()

    override suspend fun setSelectedDifficulty(difficulty: Int) {
        settingsDataStore.setSelectedDifficulty(difficulty)
    }

    override fun observeSelectedGenres(): Flow<String> =
        settingsDataStore.selectedGenres

    override suspend fun setSelectedGenres(genres: String) {
        settingsDataStore.setSelectedGenres(genres)
    }

    override suspend fun getLastFactQuestionId(): String =
        settingsDataStore.getLastFactQuestionId()

    override suspend fun setLastFactQuestionId(id: String) {
        settingsDataStore.setLastFactQuestionId(id)
    }

    override fun observeDailyChallenge(): Flow<DailyChallengeData> =
        settingsDataStore.dailyChallengeData

    override suspend fun completeDailyChallenge(
        dayNumber: Long,
        score: Int,
        correct: Int,
        total: Int,
        secondAttempt: Boolean
    ) {
        settingsDataStore.completeDailyChallenge(dayNumber, score, correct, total, secondAttempt)
    }

    override fun observeEventData(eventId: String): Flow<EventChallengeData> =
        settingsDataStore.eventData(eventId)

    override suspend fun completeEventChallenge(
        eventId: String,
        seasonDay: Int,
        score: Int,
        correct: Int,
        total: Int,
        secondAttempt: Boolean
    ) {
        settingsDataStore.completeEventChallenge(
            eventId, seasonDay, score, correct, total, secondAttempt
        )
    }

    override fun observeWheelData(): Flow<WheelData> =
        settingsDataStore.wheelData

    override suspend fun getWheelDoubleScoreUntil(): Long =
        settingsDataStore.getWheelDoubleScoreUntil()

    override suspend fun getFreeHintCount(reward: WheelReward): Int =
        settingsDataStore.getFreeHintCount(reward)

    override suspend fun consumeFreeHint(reward: WheelReward): Boolean =
        settingsDataStore.consumeFreeHint(reward)

    override suspend fun recordWheelSpin(
        dayNumber: Long,
        nowMillis: Long,
        reward: WheelReward
    ) {
        settingsDataStore.recordWheelSpin(dayNumber, nowMillis, reward)
    }

    override fun observeDailyQuest(): Flow<DailyQuestData> =
        settingsDataStore.dailyQuestData

    override suspend fun recordGamePlayedForQuest(dayNumber: Long) {
        settingsDataStore.recordGamePlayedForQuest(dayNumber)
    }

    override suspend fun claimQuestReward(dayNumber: Long): Boolean =
        settingsDataStore.claimQuestReward(dayNumber)

    override suspend fun getLastPlayedTimestamp(): Long =
        settingsDataStore.getLastPlayedTimestamp()

    override suspend fun updateLastPlayedTimestamp() {
        settingsDataStore.setLastPlayedTimestamp(System.currentTimeMillis())
    }

    override suspend fun hasAskedForNotifications(): Boolean =
        settingsDataStore.hasAskedForNotifications()

    override suspend fun setAskedForNotifications(asked: Boolean) {
        settingsDataStore.setAskedForNotifications(asked)
    }

    override suspend fun getLastReminderTimestamp(): Long =
        settingsDataStore.getLastReminderTimestamp()

    override suspend fun updateLastReminderTimestamp() {
        settingsDataStore.setLastReminderTimestamp(System.currentTimeMillis())
    }
}