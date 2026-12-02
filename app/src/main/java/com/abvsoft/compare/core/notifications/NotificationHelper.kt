package com.abvsoft.compare.core.notifications

import android.annotation.SuppressLint
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import androidx.core.app.NotificationCompat
import com.abvsoft.compare.R
import com.abvsoft.compare.core.util.LanguageManager
import com.abvsoft.compare.presentation.screen.main.MainActivity

object NotificationHelper {

    private const val NOTIFICATION_ID_JOURNEY = 1001
    private const val NOTIFICATION_ID_STREAK = 1002
    private const val NOTIFICATION_ID_ACHIEVEMENT = 1003
    private const val NOTIFICATION_ID_RANK = 1004
    private const val NOTIFICATION_ID_GENERAL = 1005
    private const val NOTIFICATION_ID_FACT = 1006
    private const val NOTIFICATION_ID_EVENT_UPCOMING = 1007
    const val EXTRA_DESTINATION = "notification_destination"

    const val DESTINATION_JOURNEY = "journey"
    const val DESTINATION_MODE_SELECTION = "mode_selection"
    const val DESTINATION_ACHIEVEMENTS = "achievements"
    const val DESTINATION_STATISTICS = "statistics"
    const val DESTINATION_GENERAL = "general"

    private fun createPendingIntent(
        context: Context,
        requestCode: Int,
        destination: String
    ): PendingIntent {
        val intent = Intent(context, MainActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_CLEAR_TOP or
                    Intent.FLAG_ACTIVITY_SINGLE_TOP
            putExtra(EXTRA_DESTINATION, destination)
        }

        return PendingIntent.getActivity(
            context,
            requestCode,
            intent,
            PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT
        )
    }

    fun showGeneralReminder(context: Context): Boolean {
        // Локаль приложения, не системная: worker приходит с applicationContext,
        // а язык применяется только в MainActivity.attachBaseContext (см. LanguageManager.localizedContext).
        val context = LanguageManager.localizedContext(context)
        val pendingIntent = createPendingIntent(
            context,
            NOTIFICATION_ID_GENERAL,
            DESTINATION_GENERAL
        )

        val notification = NotificationCompat.Builder(
            context,
            NotificationChannelManager.CHANNEL_REMINDERS
        )
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(context.getString(R.string.notification_general_title))
            .setContentText(context.getString(R.string.notification_general_text))
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setContentIntent(pendingIntent)
            .setAutoCancel(true)
            .build()

        return postNotification(context, NOTIFICATION_ID_GENERAL, notification)
    }

    /**
     * Пуш со случайным правдивым фактом из базы вопросов.
     * Тап ведёт на экран режимов; в развёрнутом виде к факту добавляется призыв зайти.
     */
    fun showFactNotification(context: Context, factText: String): Boolean {
        val context = LanguageManager.localizedContext(context)
        val pendingIntent = createPendingIntent(
            context,
            NOTIFICATION_ID_FACT,
            DESTINATION_MODE_SELECTION
        )

        val bigText = factText + "\n\n" + context.getString(R.string.notification_fact_cta)

        val notification = NotificationCompat.Builder(
            context,
            NotificationChannelManager.CHANNEL_REMINDERS
        )
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(context.getString(R.string.notification_fact_title))
            .setContentText(factText)
            .setStyle(NotificationCompat.BigTextStyle().bigText(bigText))
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setContentIntent(pendingIntent)
            .setAutoCancel(true)
            .build()

        return postNotification(context, NOTIFICATION_ID_FACT, notification)
    }

    fun showJourneyReminder(context: Context, levelNumber: Int): Boolean {
        val context = LanguageManager.localizedContext(context)
        val pendingIntent = createPendingIntent(
            context, NOTIFICATION_ID_JOURNEY, DESTINATION_JOURNEY
        )

        val notification = NotificationCompat.Builder(
            context,
            NotificationChannelManager.CHANNEL_REMINDERS
        )
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(context.getString(R.string.notification_journey_title))
            .setContentText(
                context.getString(R.string.notification_journey_text, levelNumber)
            )
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setContentIntent(pendingIntent)
            .setAutoCancel(true)
            .build()

        return postNotification(context, NOTIFICATION_ID_JOURNEY, notification)
    }

    fun showStreakReminder(context: Context, streak: Int): Boolean {
        val context = LanguageManager.localizedContext(context)
        val pendingIntent = createPendingIntent(
            context, NOTIFICATION_ID_STREAK, DESTINATION_MODE_SELECTION
        )


        val notification = NotificationCompat.Builder(
            context,
            NotificationChannelManager.CHANNEL_REMINDERS
        )
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(context.getString(R.string.notification_streak_title))
            .setContentText(
                context.getString(R.string.notification_streak_text, streak)
            )
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setContentIntent(pendingIntent)
            .setAutoCancel(true)
            .build()

        return postNotification(context, NOTIFICATION_ID_STREAK, notification)
    }

    fun showAchievementReminder(
        context: Context,
        achievementTitle: String,
        remaining: Int
    ): Boolean {
        val context = LanguageManager.localizedContext(context)
        val pendingIntent = createPendingIntent(
            context, NOTIFICATION_ID_ACHIEVEMENT, DESTINATION_ACHIEVEMENTS
        )

        val notification = NotificationCompat.Builder(
            context,
            NotificationChannelManager.CHANNEL_ACHIEVEMENTS
        )
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(context.getString(R.string.notification_achievement_title))
            .setContentText(
                context.getString(
                    R.string.notification_achievement_text,
                    remaining,
                    achievementTitle
                )
            )
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setContentIntent(pendingIntent)
            .setAutoCancel(true)
            .build()

        return postNotification(context, NOTIFICATION_ID_ACHIEVEMENT, notification)
    }

    fun showRankReminder(
        context: Context,
        nextRankTitle: String,
        remainingScore: Int
    ): Boolean {
        val context = LanguageManager.localizedContext(context)
        val pendingIntent = createPendingIntent(
            context, NOTIFICATION_ID_RANK, DESTINATION_STATISTICS
        )

        val notification = NotificationCompat.Builder(
            context,
            NotificationChannelManager.CHANNEL_ACHIEVEMENTS
        )
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(context.getString(R.string.notification_rank_title))
            .setContentText(
                context.getString(
                    R.string.notification_rank_text,
                    nextRankTitle,
                    remainingScore
                )
            )
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setContentIntent(pendingIntent)
            .setAutoCancel(true)
            .build()

        return postNotification(context, NOTIFICATION_ID_RANK, notification)
    }

    fun showEventUpcomingReminder(context: Context, eventName: String): Boolean {
        val context = LanguageManager.localizedContext(context)
        val pendingIntent = createPendingIntent(
            context,
            NOTIFICATION_ID_EVENT_UPCOMING,
            DESTINATION_MODE_SELECTION
        )

        val notification = NotificationCompat.Builder(
            context,
            NotificationChannelManager.CHANNEL_REMINDERS
        )
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(context.getString(R.string.notification_event_tomorrow_title))
            .setContentText(
                context.getString(R.string.notification_event_tomorrow_text, eventName)
            )
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .setContentIntent(pendingIntent)
            .setAutoCancel(true)
            .build()

        return postNotification(context, NOTIFICATION_ID_EVENT_UPCOMING, notification)
    }

    @SuppressLint("MissingPermission")
    private fun postNotification(
        context: Context,
        notificationId: Int,
        notification: android.app.Notification
    ): Boolean {
        val manager = androidx.core.app.NotificationManagerCompat.from(context)

        if (!manager.areNotificationsEnabled()) return false

        // Канал мог быть выключен пользователем: тогда notify() молча ничего
        // не делает, а вызывающий код поставил бы кулдаун на 48 часов.
        if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.O) {
            val channel = context.getSystemService(android.app.NotificationManager::class.java)
                ?.getNotificationChannel(notification.channelId)
            if (channel == null ||
                channel.importance == android.app.NotificationManager.IMPORTANCE_NONE
            ) {
                return false
            }
        }

        manager.notify(notificationId, notification)
        return true
    }
}