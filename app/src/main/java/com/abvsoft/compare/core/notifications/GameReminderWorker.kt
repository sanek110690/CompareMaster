package com.abvsoft.compare.core.notifications

import android.content.Context
import androidx.hilt.work.HiltWorker
import androidx.work.CoroutineWorker
import androidx.work.WorkerParameters
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.core.util.LanguageManager
import com.abvsoft.compare.domain.model.Rank
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.domain.model.titleResId
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.assisted.Assisted
import dagger.assisted.AssistedInject
import kotlinx.coroutines.flow.first

@HiltWorker
class GameReminderWorker @AssistedInject constructor(
    @Assisted context: Context,
    @Assisted params: WorkerParameters,
    private val journeyRepository: JourneyRepository,
    private val gameStatsRepository: GameStatsRepository,
    private val achievementManager: AchievementManager,
    private val questionRepository: QuestionRepository,
    private val settingsRepository: SettingsRepository
) : CoroutineWorker(context, params) {

    override suspend fun doWork(): Result {
        if (!settingsRepository.isRemindersEnabled().first()) {
            return Result.success()
        }

        // ВРЕМЕННО: принудительная проверка общего уведомления.
        if (inputData.getBoolean("test_general_reminder", false)) {
            postIfShown {
                NotificationHelper.showGeneralReminder(applicationContext)
            }
            return Result.success()
        }

        // Пуш за день до старта сезонного ивента: «Завтра начинается Новогодний ивент».
        // Строки, которые передаются в NotificationHelper готовым текстом
        // (параметры eventName/achievementTitle/nextRankTitle), резолвим
        // локалью приложения: application context воркера знает только
        // системную локаль. Сам контекст в хелперы не передаём — они
        // оборачивают applicationContext сами, ровно один localized() на показ.
        val localizedCtx = LanguageManager.localizedContext(applicationContext)
        val upcomingEvent = SeasonalEvent.entries.firstOrNull { it.startsTomorrow() }
        if (upcomingEvent != null) {
            val eventName = localizedCtx.getString(upcomingEvent.nameResId)
            postIfShown {
                NotificationHelper.showEventUpcomingReminder(applicationContext, eventName)
            }
            return Result.success()
        }

        val now = System.currentTimeMillis()
        val lastPlayed = settingsRepository.getLastPlayedTimestamp()

        // Не напоминаем пользователю, который ещё не открывал приложение.
        if (lastPlayed <= 0L) return Result.success()

        val inactivityPeriod = now - lastPlayed
        if (inactivityPeriod < MIN_INACTIVITY_MS) return Result.success()

        val lastReminder = settingsRepository.getLastReminderTimestamp()
        if (lastReminder > 0L && now - lastReminder < REMINDER_COOLDOWN_MS) {
            return Result.success()
        }

        // Приоритет 1: достижение, которое почти получено.
        val achievements = achievementManager.getAchievements().first()

        val closestAchievement = achievements
            .filter {
                !it.isUnlocked &&
                        it.targetProgress > 1 &&
                        it.progress > 0
            }
            .filter {
                it.progress.toFloat() / it.targetProgress >= 0.8f
            }
            .minByOrNull {
                it.targetProgress - it.progress
            }

        if (closestAchievement != null) {
            val remaining =
                closestAchievement.targetProgress - closestAchievement.progress

            if (
                postIfShown {
                    NotificationHelper.showAchievementReminder(
                        context = applicationContext,
                        achievementTitle = localizedCtx.getString(
                            closestAchievement.titleResId
                        ),
                        remaining = remaining
                    )
                }
            ) {
                return Result.success()
            }
        }

        // Приоритет 2: близость следующего ранга.
        val totalScore = gameStatsRepository.getTotalStats()?.totalScore ?: 0
        val currentRank = Rank.fromScore(totalScore)
        val currentIndex = Rank.entries.indexOf(currentRank)
        val nextRank = Rank.entries.getOrNull(currentIndex + 1)

        if (nextRank != null) {
            val remaining = nextRank.minScore - totalScore
            val step = nextRank.minScore - currentRank.minScore

            if (step > 0 && remaining >= 0 && remaining <= step * 0.3) {
                if (
                    postIfShown {
                        NotificationHelper.showRankReminder(
                            context = applicationContext,
                            nextRankTitle = localizedCtx.getString(
                                nextRank.titleResId()
                            ),
                            remainingScore = remaining
                        )
                    }
                ) {
                    return Result.success()
                }
            }
        }

        // Приоритет 3: незавершённое путешествие.
        val progress = journeyRepository.getProgress()

        if (
            progress.completedLevels.isNotEmpty() &&
            progress.completedLevels.size < 30
        ) {
            if (
                postIfShown {
                    NotificationHelper.showJourneyReminder(
                        context = applicationContext,
                        levelNumber = progress.currentLevel
                    )
                }
            ) {
                return Result.success()
            }
        }

        // Приоритет 4: серия правильных ответов.
        val streak = gameStatsRepository.getGlobalStreakValue()

        if (streak > 0) {
            if (
                postIfShown {
                    NotificationHelper.showStreakReminder(
                        context = applicationContext,
                        streak = streak
                    )
                }
            ) {
                return Result.success()
            }
        }

        // Приоритет 5: случайный факт из базы правдивых вопросов.
        // Интереснее безличного «заходи поиграть»; не повторяет последний показанный.
        // Тап ведёт на экран режимов.
        val fact = questionRepository.getRandomFact(
            settingsRepository.getLastFactQuestionId()
        )

        if (fact != null && postIfShown {
                val shown = NotificationHelper.showFactNotification(
                    applicationContext,
                    fact.text
                )
                if (shown) {
                    settingsRepository.setLastFactQuestionId(fact.id)
                }
                shown
            }
        ) {
            return Result.success()
        }

        // Фолбэк: фактов нет (пустая база) — старое общее напоминание.
        postIfShown {
            NotificationHelper.showGeneralReminder(applicationContext)
        }

        return Result.success()
    }

    private suspend fun postIfShown(showNotification: suspend () -> Boolean): Boolean {
        if (!showNotification()) return false

        settingsRepository.updateLastReminderTimestamp()
        return true
    }

    private companion object {
        const val MIN_INACTIVITY_MS = 24L * 60 * 60 * 1000
        const val REMINDER_COOLDOWN_MS = 48L * 60 * 60 * 1000
    }
}