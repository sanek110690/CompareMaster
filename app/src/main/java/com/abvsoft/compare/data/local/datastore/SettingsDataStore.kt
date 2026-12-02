package com.abvsoft.compare.data.local.datastore

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.emptyPreferences
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.longPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import com.abvsoft.compare.BuildConfig
import com.abvsoft.compare.domain.model.DailyChallengeData
import com.abvsoft.compare.domain.model.DailyQuestData
import com.abvsoft.compare.domain.model.EventChallengeData
import com.abvsoft.compare.domain.model.Wheel
import com.abvsoft.compare.domain.model.WheelData
import com.abvsoft.compare.domain.model.WheelReward
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.catch
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

private val Context.dataStore: DataStore<Preferences> by preferencesDataStore(
    name = BuildConfig.DATASTORE_SETTINGS_NAME,
    corruptionHandler = ReplaceFileCorruptionHandler { emptyPreferences() }
)

@Singleton
class SettingsDataStore @Inject constructor(
    @param:ApplicationContext private val context: Context
) {

    companion object {
        val SOUND_ENABLED = booleanPreferencesKey("sound_enabled")
        val MUSIC_ENABLED = booleanPreferencesKey("music_enabled")
        val VIBRATION_ENABLED = booleanPreferencesKey("vibration_enabled")
        val REMINDERS_ENABLED = booleanPreferencesKey("reminders_enabled")
        val LAST_PLAYED_TIMESTAMP = longPreferencesKey("last_played_timestamp")
        val ASKED_FOR_NOTIFICATIONS = booleanPreferencesKey("asked_for_notifications")
        val LAST_REMINDER_TIMESTAMP = longPreferencesKey("last_reminder_timestamp")
        val ONBOARDING_COMPLETED = booleanPreferencesKey("onboarding_completed")

        /** Выбранная сложность: 0 = Микс (адаптив/вперемешку), 1–4 = явный выбор. */
        const val DIFFICULTY_MIX = 0
        val SELECTED_DIFFICULTY = intPreferencesKey("selected_difficulty")

        /** Id последнего показанного в пуше факта, чтобы не повторять его. */
        val LAST_FACT_QUESTION_ID = stringPreferencesKey("last_fact_question_id")

        /** Испытание дня: номер последнего завершённого дня и серия дней подряд. */
        val DAILY_CHALLENGE_LAST_DAY = longPreferencesKey("daily_challenge_last_day")
        val DAILY_CHALLENGE_STREAK = intPreferencesKey("daily_challenge_streak")

        /** Результат последнего испытания — для карточки и «Итога дня». */
        val DAILY_CHALLENGE_LAST_SCORE = intPreferencesKey("daily_challenge_last_score")
        val DAILY_CHALLENGE_LAST_CORRECT = intPreferencesKey("daily_challenge_last_correct")
        val DAILY_CHALLENGE_LAST_TOTAL = intPreferencesKey("daily_challenge_last_total")

        /** День, за который израсходована бонусная попытка (за рекламу). */
        val DAILY_CHALLENGE_SECOND_DAY = longPreferencesKey("daily_challenge_second_day")

        /** День, за который оплачена реклама для бонусной попытки (игра могла не завершиться). */
        val DAILY_CHALLENGE_SECOND_AD_DAY = longPreferencesKey("daily_challenge_second_ad_day")

        /** Сезонные ивенты: ключи вида event_{id}_last_day и т.д. */
        /** Для «holiday» — старые ключи (обратная совместимость). */
        private fun eventLastDayKey(eventId: String) =
            intPreferencesKey(if (eventId == "holiday") "holiday_last_day" else "event_${eventId}_last_day")
        private fun eventStreakKey(eventId: String) =
            intPreferencesKey(if (eventId == "holiday") "holiday_streak" else "event_${eventId}_streak")
        private fun eventScoreKey(eventId: String) =
            intPreferencesKey(if (eventId == "holiday") "holiday_last_score" else "event_${eventId}_score")
        private fun eventCorrectKey(eventId: String) =
            intPreferencesKey(if (eventId == "holiday") "holiday_last_correct" else "event_${eventId}_correct")
        private fun eventTotalKey(eventId: String) =
            intPreferencesKey(if (eventId == "holiday") "holiday_last_total" else "event_${eventId}_total")
        private fun eventSecondAttemptKey(eventId: String) =
            intPreferencesKey(if (eventId == "holiday") "holiday_second_day" else "event_${eventId}_second_day")
        private fun eventSecondAdKey(eventId: String) =
            intPreferencesKey(if (eventId == "holiday") "holiday_second_ad_day" else "event_${eventId}_second_ad_day")

        /** Колесо фортуны: день последней прокрутки и активные призы. */
        val WHEEL_LAST_SPIN_DAY = longPreferencesKey("wheel_last_spin_day")
        val WHEEL_BONUS_SCORE = intPreferencesKey("wheel_bonus_score")
        val WHEEL_DOUBLE_SCORE_UNTIL = longPreferencesKey("wheel_double_score_until")
        val WHEEL_FREE_FIFTY = intPreferencesKey("wheel_free_fifty")
        val WHEEL_FREE_FREEZE = intPreferencesKey("wheel_free_freeze")
        val WHEEL_FREE_FRIEND = intPreferencesKey("wheel_free_friend")
        val WHEEL_FREE_SKIP = intPreferencesKey("wheel_free_skip")
        val WHEEL_EXTRA_SPINS = intPreferencesKey("wheel_extra_spins")

        /** Ежедневный квест: день, число партий и флаг забранной награды. */
        val QUEST_DAY = longPreferencesKey("daily_quest_day")
        val QUEST_GAMES = intPreferencesKey("daily_quest_games")
        val QUEST_REWARD_CLAIMED = booleanPreferencesKey("daily_quest_reward_claimed")

        /**
         * Выбранные жанры (только music): pipe-разделённый список
         * "rock|metal|pop|hiphop|electronic|jazz". Пустая строка = все жанры.
         */
        val SELECTED_GENRES = stringPreferencesKey("selected_genres")
    }

    val isSoundEnabled: Flow<Boolean> = context.dataStore.data
        .map { preferences -> preferences[SOUND_ENABLED] ?: true }
        .catch { emit(true) }

    val isMusicEnabled: Flow<Boolean> = context.dataStore.data
        .map { preferences -> preferences[MUSIC_ENABLED] ?: true }
        .catch { emit(true) }

    val isVibrationEnabled: Flow<Boolean> = context.dataStore.data
        .map { preferences -> preferences[VIBRATION_ENABLED] ?: true }
        .catch { emit(true) }

    val isRemindersEnabled: Flow<Boolean> = context.dataStore.data
        .map { preferences -> preferences[REMINDERS_ENABLED] ?: true }
        .catch { emit(true) }

    val isOnboardingCompleted: Flow<Boolean> = context.dataStore.data
        .map { preferences -> preferences[ONBOARDING_COMPLETED] ?: false }
        .catch { emit(false) }

    val selectedDifficulty: Flow<Int> = context.dataStore.data
        .map { preferences -> preferences[SELECTED_DIFFICULTY] ?: DIFFICULTY_MIX }
        .catch { emit(DIFFICULTY_MIX) }

    suspend fun getSelectedDifficulty(): Int {
        return context.dataStore.data
            .map { it[SELECTED_DIFFICULTY] ?: DIFFICULTY_MIX }
            .first()
    }

    suspend fun setSelectedDifficulty(difficulty: Int) {
        context.dataStore.edit { preferences ->
            preferences[SELECTED_DIFFICULTY] = difficulty
        }
    }

    /** Выбранные жанры: pipe-разделённый список или пусто = все. */
    val selectedGenres: Flow<String> = context.dataStore.data
        .map { preferences -> preferences[SELECTED_GENRES] ?: "" }
        .catch { emit("") }

    suspend fun setSelectedGenres(genres: String) {
        context.dataStore.edit { preferences ->
            preferences[SELECTED_GENRES] = genres
        }
    }

    suspend fun getLastFactQuestionId(): String {
        return context.dataStore.data
            .map { it[LAST_FACT_QUESTION_ID] ?: "" }
            .first()
    }

    suspend fun setLastFactQuestionId(id: String) {
        context.dataStore.edit { preferences ->
            preferences[LAST_FACT_QUESTION_ID] = id
        }
    }

    val dailyChallengeData: Flow<DailyChallengeData> = context.dataStore.data
        .map { preferences ->
            DailyChallengeData(
                lastDay = preferences[DAILY_CHALLENGE_LAST_DAY] ?: 0L,
                streak = preferences[DAILY_CHALLENGE_STREAK] ?: 0,
                score = preferences[DAILY_CHALLENGE_LAST_SCORE] ?: 0,
                correct = preferences[DAILY_CHALLENGE_LAST_CORRECT] ?: 0,
                total = preferences[DAILY_CHALLENGE_LAST_TOTAL] ?: 0,
                secondAttemptDay = preferences[DAILY_CHALLENGE_SECOND_DAY] ?: 0L,
                secondAttemptAdDay = preferences[DAILY_CHALLENGE_SECOND_AD_DAY] ?: 0L
            )
        }
        .catch { emit(DailyChallengeData()) }

    /**
     * Испытание дня завершено в день [dayNumber] с результатом
     * [score] / [correct] из [total]: запоминаем дату, ведём серию.
     * Играли вчера — серия +1, пропустили — сброс на 1.
     *
     * [secondAttempt] — повторная попытка за рекламу: серия не меняется,
     * а в хранилище остаётся лучший из двух результатов.
     */
    suspend fun completeDailyChallenge(
        dayNumber: Long,
        score: Int,
        correct: Int,
        total: Int,
        secondAttempt: Boolean = false
    ) {
        context.dataStore.edit { preferences ->
            val lastDay = preferences[DAILY_CHALLENGE_LAST_DAY] ?: 0L
            if (lastDay == dayNumber) {
                // Повторная попытка: результат дня — лучший из двух.
                val bestScore = preferences[DAILY_CHALLENGE_LAST_SCORE] ?: 0
                val bestCorrect = preferences[DAILY_CHALLENGE_LAST_CORRECT] ?: 0
                if (score > bestScore || (score == bestScore && correct > bestCorrect)) {
                    preferences[DAILY_CHALLENGE_LAST_SCORE] = score
                    preferences[DAILY_CHALLENGE_LAST_CORRECT] = correct
                    preferences[DAILY_CHALLENGE_LAST_TOTAL] = total
                }
                if (secondAttempt) {
                    preferences[DAILY_CHALLENGE_SECOND_DAY] = dayNumber
                }
                return@edit
            }

            val streak =
                if (lastDay == dayNumber - 1) {
                    (preferences[DAILY_CHALLENGE_STREAK] ?: 0) + 1
                } else {
                    1
                }

            preferences[DAILY_CHALLENGE_LAST_DAY] = dayNumber
            preferences[DAILY_CHALLENGE_STREAK] = streak
            preferences[DAILY_CHALLENGE_LAST_SCORE] = score
            preferences[DAILY_CHALLENGE_LAST_CORRECT] = correct
            preferences[DAILY_CHALLENGE_LAST_TOTAL] = total
        }
    }

    /**
     * Данные сезонного ивента [eventId] из хранилища.
     * Для событий, не игравшихся, возвращает [EventChallengeData] по умолчанию.
     */
    fun eventData(eventId: String): Flow<EventChallengeData> = context.dataStore.data
        .map { preferences ->
            EventChallengeData(
                lastDay = preferences[eventLastDayKey(eventId)] ?: 0,
                streak = preferences[eventStreakKey(eventId)] ?: 0,
                score = preferences[eventScoreKey(eventId)] ?: 0,
                correct = preferences[eventCorrectKey(eventId)] ?: 0,
                total = preferences[eventTotalKey(eventId)] ?: 0,
                secondAttemptDay = preferences[eventSecondAttemptKey(eventId)] ?: 0,
                secondAttemptAdDay = preferences[eventSecondAdKey(eventId)] ?: 0
            )
        }
        .catch { emit(EventChallengeData()) }

    /**
     * Ивент завершён в день сезона [seasonDay] (1..N) с результатом.
     * Логика серии: подряд +1, пропуск — сброс на 1.
     * [secondAttempt] — повторная попытка за рекламу: серия не меняется,
     * в хранилище остаётся лучший из двух результатов.
     */
    suspend fun completeEventChallenge(
        eventId: String,
        seasonDay: Int,
        score: Int,
        correct: Int,
        total: Int,
        secondAttempt: Boolean = false
    ) {
        context.dataStore.edit { preferences ->
            val key = eventLastDayKey(eventId)
            val lastDay = preferences[key] ?: 0
            if (lastDay == seasonDay) {
                // Повторная попытка: результат дня — лучший из двух.
                val bestScore = preferences[eventScoreKey(eventId)] ?: 0
                val bestCorrect = preferences[eventCorrectKey(eventId)] ?: 0
                if (score > bestScore || (score == bestScore && correct > bestCorrect)) {
                    preferences[eventScoreKey(eventId)] = score
                    preferences[eventCorrectKey(eventId)] = correct
                    preferences[eventTotalKey(eventId)] = total
                }
                if (secondAttempt) {
                    preferences[eventSecondAttemptKey(eventId)] = seasonDay
                }
                return@edit
            }

            val streak =
                if (lastDay == seasonDay - 1) {
                    (preferences[eventStreakKey(eventId)] ?: 0) + 1
                } else {
                    1
                }

            preferences[key] = seasonDay
            preferences[eventStreakKey(eventId)] = streak
            preferences[eventScoreKey(eventId)] = score
            preferences[eventCorrectKey(eventId)] = correct
            preferences[eventTotalKey(eventId)] = total
        }
    }

    suspend fun setOnboardingCompleted(completed: Boolean) {
        context.dataStore.edit { preferences ->
            preferences[ONBOARDING_COMPLETED] = completed
        }
    }

    /** Пометка: реклама для бонусной попытки дня оплачена (попытка начата). */
    suspend fun setDailySecondAttemptAdDay(dayNumber: Long) {
        context.dataStore.edit { preferences ->
            preferences[DAILY_CHALLENGE_SECOND_AD_DAY] = dayNumber
        }
    }

    /** Пометка: реклама для бонусной попытки ивента оплачена (попытка начата). */
    suspend fun setEventSecondAttemptAdDay(eventId: String, seasonDay: Int) {
        context.dataStore.edit { preferences ->
            preferences[eventSecondAdKey(eventId)] = seasonDay
        }
    }

    /** Колесо фортуны: день последней прокрутки и активные призы. */
    val wheelData: Flow<WheelData> = context.dataStore.data
        .map { preferences ->
            WheelData(
                lastSpinDay = preferences[WHEEL_LAST_SPIN_DAY] ?: 0L,
                doubleScoreUntil = preferences[WHEEL_DOUBLE_SCORE_UNTIL] ?: 0L,
                freeFifty = preferences[WHEEL_FREE_FIFTY] ?: 0,
                freeFreeze = preferences[WHEEL_FREE_FREEZE] ?: 0,
                freeFriend = preferences[WHEEL_FREE_FRIEND] ?: 0,
                freeSkip = preferences[WHEEL_FREE_SKIP] ?: 0,
                extraSpins = preferences[WHEEL_EXTRA_SPINS] ?: 0
            )
        }
        .catch { emit(WheelData()) }

    /** Ежедневный квест и дополнительные вращения. */
    val dailyQuestData: Flow<DailyQuestData> = context.dataStore.data
        .map { preferences ->
            DailyQuestData(
                day = preferences[QUEST_DAY] ?: 0L,
                gamesPlayed = preferences[QUEST_GAMES] ?: 0,
                rewardClaimed = preferences[QUEST_REWARD_CLAIMED] ?: false,
                extraSpins = preferences[WHEEL_EXTRA_SPINS] ?: 0
            )
        }
        .catch { emit(DailyQuestData()) }

    /**
     * Учитывает завершённую партию для квеста дня [dayNumber].
     * Новый день сбрасывает счётчик и флаг награды.
     */
    suspend fun recordGamePlayedForQuest(dayNumber: Long) {
        context.dataStore.edit { preferences ->
            if ((preferences[QUEST_DAY] ?: 0L) != dayNumber) {
                preferences[QUEST_DAY] = dayNumber
                preferences[QUEST_GAMES] = 1
                preferences[QUEST_REWARD_CLAIMED] = false
            } else {
                preferences[QUEST_GAMES] = (preferences[QUEST_GAMES] ?: 0) + 1
            }
        }
    }

    /**
     * Забирает награду квеста за день [dayNumber]: выдаёт +1 доп. вращение.
     * true — награда начислена сейчас (повторно или до выполнения — false).
     */
    suspend fun claimQuestReward(dayNumber: Long): Boolean {
        var claimed = false
        context.dataStore.edit { preferences ->
            val storedDay = preferences[QUEST_DAY] ?: 0L
            val games = if (storedDay == dayNumber) (preferences[QUEST_GAMES] ?: 0) else 0
            val alreadyClaimed =
                storedDay == dayNumber && (preferences[QUEST_REWARD_CLAIMED] ?: false)

            if (storedDay == dayNumber &&
                !alreadyClaimed &&
                games >= DailyQuestData.TARGET_GAMES
            ) {
                preferences[QUEST_REWARD_CLAIMED] = true
                preferences[WHEEL_EXTRA_SPINS] = (preferences[WHEEL_EXTRA_SPINS] ?: 0) + 1
                claimed = true
            }
        }
        return claimed
    }

    suspend fun getWheelLastSpinDay(): Long {
        return context.dataStore.data
            .map { it[WHEEL_LAST_SPIN_DAY] ?: 0L }
            .first()
    }

    suspend fun getWheelDoubleScoreUntil(): Long {
        return context.dataStore.data
            .map { it[WHEEL_DOUBLE_SCORE_UNTIL] ?: 0L }
            .first()
    }

    /** Неиспользованные заряды бесплатной подсказки [reward] (призы колеса). */
    suspend fun getFreeHintCount(reward: WheelReward): Int {
        val key = when (reward) {
            WheelReward.FreeFifty -> WHEEL_FREE_FIFTY
            WheelReward.FreeFreeze -> WHEEL_FREE_FREEZE
            WheelReward.FreeFriend -> WHEEL_FREE_FRIEND
            WheelReward.FreeSkip -> WHEEL_FREE_SKIP
            is WheelReward.PointsBonus, WheelReward.DoubleScore -> return 0
        }
        return context.dataStore.data
            .map { it[key] ?: 0 }
            .first()
    }

    /** Бонусные очки колеса: репозиторий статистики прибавляет их к totalScore. */
    suspend fun getWheelBonusScore(): Int {
        return context.dataStore.data
            .map { it[WHEEL_BONUS_SCORE] ?: 0 }
            .first()
    }

    /**
     * Фиксирует прокрут колеса в день [dayNumber] (попытка одна) и применяет
     * приз [reward]. Всё — одной атомарной правкой: [WheelReward.PointsBonus]
     * копится в [WHEEL_BONUS_SCORE], «×2» ставит дедлайн от [nowMillis],
     * заряд подсказки увеличивает соответствующий счётчик.
     */
    suspend fun recordWheelSpin(
        dayNumber: Long,
        nowMillis: Long,
        reward: WheelReward
    ) {
        context.dataStore.edit { preferences ->
            val alreadySpunToday = preferences[WHEEL_LAST_SPIN_DAY] == dayNumber
            if (alreadySpunToday) {
                val extras = preferences[WHEEL_EXTRA_SPINS] ?: 0
                // Доп. вращение тратится только если оно реально есть.
                if (extras <= 0) return@edit
                preferences[WHEEL_EXTRA_SPINS] = extras - 1
            } else {
                preferences[WHEEL_LAST_SPIN_DAY] = dayNumber
            }

            when (reward) {
                is WheelReward.PointsBonus -> {
                    preferences[WHEEL_BONUS_SCORE] =
                        (preferences[WHEEL_BONUS_SCORE] ?: 0) + reward.amount
                }

                WheelReward.DoubleScore -> {
                    preferences[WHEEL_DOUBLE_SCORE_UNTIL] =
                        nowMillis + Wheel.DOUBLE_SCORE_MILLIS
                }

                WheelReward.FreeFifty -> {
                    preferences[WHEEL_FREE_FIFTY] =
                        (preferences[WHEEL_FREE_FIFTY] ?: 0) + 1
                }

                WheelReward.FreeFreeze -> {
                    preferences[WHEEL_FREE_FREEZE] =
                        (preferences[WHEEL_FREE_FREEZE] ?: 0) + 1
                }

                WheelReward.FreeFriend -> {
                    preferences[WHEEL_FREE_FRIEND] =
                        (preferences[WHEEL_FREE_FRIEND] ?: 0) + 1
                }

                WheelReward.FreeSkip -> {
                    preferences[WHEEL_FREE_SKIP] =
                        (preferences[WHEEL_FREE_SKIP] ?: 0) + 1
                }
            }
        }
    }

    /**
     * Списывает один заряд бесплатной подсказки [reward]; false — заряда нет.
     * Заряды выдаются колесом и в партии списываются вместо rewarded-рекламы.
     */
    suspend fun consumeFreeHint(reward: WheelReward): Boolean {
        val key = when (reward) {
            WheelReward.FreeFifty -> WHEEL_FREE_FIFTY
            WheelReward.FreeFreeze -> WHEEL_FREE_FREEZE
            WheelReward.FreeFriend -> WHEEL_FREE_FRIEND
            WheelReward.FreeSkip -> WHEEL_FREE_SKIP
            is WheelReward.PointsBonus, WheelReward.DoubleScore -> return false
        }
        var consumed = false
        context.dataStore.edit { preferences ->
            val current = preferences[key] ?: 0
            if (current > 0) {
                preferences[key] = current - 1
                consumed = true
            }
        }
        return consumed
    }

    suspend fun setSoundEnabled(enabled: Boolean) {
        context.dataStore.edit { preferences ->
            preferences[SOUND_ENABLED] = enabled
        }
    }

    suspend fun setMusicEnabled(enabled: Boolean) {
        context.dataStore.edit { preferences ->
            preferences[MUSIC_ENABLED] = enabled
        }
    }

    suspend fun setVibrationEnabled(enabled: Boolean) {
        context.dataStore.edit { preferences ->
            preferences[VIBRATION_ENABLED] = enabled
        }
    }

    suspend fun setRemindersEnabled(enabled: Boolean) {
        context.dataStore.edit { preferences ->
            preferences[REMINDERS_ENABLED] = enabled
        }
    }

    suspend fun getLastPlayedTimestamp(): Long {
        return context.dataStore.data.map { it[LAST_PLAYED_TIMESTAMP] ?: 0L }.first()
    }

    suspend fun setLastPlayedTimestamp(timestamp: Long) {
        context.dataStore.edit { it[LAST_PLAYED_TIMESTAMP] = timestamp }
    }

    suspend fun hasAskedForNotifications(): Boolean {
        return context.dataStore.data
            .map { it[ASKED_FOR_NOTIFICATIONS] ?: false }
            .first()
    }

    suspend fun setAskedForNotifications(asked: Boolean) {
        context.dataStore.edit { preferences ->
            preferences[ASKED_FOR_NOTIFICATIONS] = asked
        }
    }

    suspend fun getLastReminderTimestamp(): Long {
        return context.dataStore.data
            .map { it[LAST_REMINDER_TIMESTAMP] ?: 0L }
            .first()
    }

    suspend fun setLastReminderTimestamp(timestamp: Long) {
        context.dataStore.edit { preferences ->
            preferences[LAST_REMINDER_TIMESTAMP] = timestamp
        }
    }
}