package com.abvsoft.compare.core.notifications

import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.os.Build
import com.abvsoft.compare.R
import com.abvsoft.compare.core.util.LanguageManager

object NotificationChannelManager {

    /*
     * Идентификаторы каналов версионированы: важность канала нельзя изменить
     * после создания, поэтому при смене IMPORTANCE нужен новый id.
     * v1 (reminders_channel / achievements_channel) создавался с DEFAULT,
     * в него никогда ничего не отправлялось — удаляем его при старте.
     */
    const val CHANNEL_REMINDERS = "reminders_channel_v2"
    const val CHANNEL_ACHIEVEMENTS = "achievements_channel_v2"

    private const val LEGACY_CHANNEL_REMINDERS = "reminders_channel"
    private const val LEGACY_CHANNEL_ACHIEVEMENTS = "achievements_channel"

    fun createChannels(context: Context) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.O) return

        // Имена/описания каналов — на языке приложения, не системного:
        // Application.onCreate() идёт с голым application context.
        // createNotificationChannel с существующим id обновляет метаданные
        // (name/description), поэтому при каждом старте процесса каналы
        // «переименовываются» на актуальный язык приложения.
        val context = LanguageManager.localizedContext(context)

        val manager = context.getSystemService(NotificationManager::class.java)

        manager.deleteNotificationChannel(LEGACY_CHANNEL_REMINDERS)
        manager.deleteNotificationChannel(LEGACY_CHANNEL_ACHIEVEMENTS)

        val remindersChannel = NotificationChannel(
            CHANNEL_REMINDERS,
            context.getString(R.string.notification_channel_reminders),
            NotificationManager.IMPORTANCE_HIGH
        ).apply {
            description = context.getString(R.string.notification_channel_reminders_desc)
            enableVibration(true)
        }

        val achievementsChannel = NotificationChannel(
            CHANNEL_ACHIEVEMENTS,
            context.getString(R.string.notification_channel_achievements),
            NotificationManager.IMPORTANCE_HIGH
        ).apply {
            description = context.getString(R.string.notification_channel_achievements_desc)
            enableVibration(true)
        }

        manager.createNotificationChannel(remindersChannel)
        manager.createNotificationChannel(achievementsChannel)
    }
}
