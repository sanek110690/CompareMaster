package com.abvsoft.compare.core.notifications

import android.content.Context
import androidx.work.ExistingPeriodicWorkPolicy
import androidx.work.PeriodicWorkRequestBuilder
import androidx.work.WorkManager
import dagger.hilt.android.qualifiers.ApplicationContext
import java.util.concurrent.TimeUnit
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class NotificationScheduler @Inject constructor(
    @param:ApplicationContext private val context: Context
) {

    companion object {
        private const val WORK_GAME_REMINDER = "game_reminder_work"
    }

    /**
     * Планирует ежедневную проверку напоминаний.
     *
     * Уникальную работу НЕ отменяем: политика UPDATE сохраняет исходное время
     * следующего запуска, поэтому частые старты приложения не сдвигают таймер
     * (раньше cancel + enqueue сбрасывали сутки при каждом открытии).
     * Первый запуск — через сутки: сразу после старта напоминать бессмысленно.
     */
    fun scheduleAll() {
        val request = PeriodicWorkRequestBuilder<GameReminderWorker>(
            2,
            TimeUnit.DAYS
        )
            .setInitialDelay(2, TimeUnit.DAYS)
            .build()

        WorkManager.getInstance(context).enqueueUniquePeriodicWork(
            WORK_GAME_REMINDER,
            ExistingPeriodicWorkPolicy.UPDATE,
            request
        )
    }

    fun cancelAll() {
        WorkManager.getInstance(context).apply {
            cancelUniqueWork(WORK_GAME_REMINDER)
        }
    }
}