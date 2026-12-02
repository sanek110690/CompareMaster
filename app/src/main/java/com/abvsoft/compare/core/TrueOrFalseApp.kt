package com.abvsoft.compare.core

import android.app.Application
import androidx.hilt.work.HiltWorkerFactory
import androidx.work.Configuration
import com.abvsoft.compare.core.notifications.NotificationChannelManager
import com.abvsoft.compare.core.notifications.NotificationScheduler
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.HiltAndroidApp
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltAndroidApp
class TrueOrFalseApp : Application(), Configuration.Provider {

    @Inject
    lateinit var notificationScheduler: NotificationScheduler

    @Inject
    lateinit var settingsRepository: SettingsRepository

    @Inject
    lateinit var workerFactory: HiltWorkerFactory

    private val appScope = CoroutineScope(SupervisorJob() + Dispatchers.IO)

    override fun onCreate() {
        super.onCreate()

        // Создаём каналы уведомлений
        NotificationChannelManager.createChannels(this)

        // Планируем напоминания только если пользователь их не отключал.
        // scheduleAll() использует UPDATE, поэтому не сбрасывает таймер работы.
        appScope.launch {
            if (settingsRepository.isRemindersEnabled().first()) {
                notificationScheduler.scheduleAll()
            } else {
                notificationScheduler.cancelAll()
            }
        }
    }

    override val workManagerConfiguration: Configuration
        get() = Configuration.Builder()
            .setWorkerFactory(workerFactory)
            .setMinimumLoggingLevel(android.util.Log.DEBUG)
            .build()
}
