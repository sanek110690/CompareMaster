package com.abvsoft.compare.core.manager

import android.content.Context
import android.os.Build
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.launchIn
import kotlinx.coroutines.flow.onEach
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class VibrationManager @Inject constructor(
    @param:ApplicationContext private val context: Context,
    settingsRepository: SettingsRepository
) {

    private val vibrator: Vibrator? by lazy {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            val vibratorManager = context.getSystemService(Context.VIBRATOR_MANAGER_SERVICE) as VibratorManager
            vibratorManager.defaultVibrator
        } else {
            @Suppress("DEPRECATION")
            context.getSystemService(Context.VIBRATOR_SERVICE) as Vibrator
        }
    }

    private var isEnabled = true

    init {
        settingsRepository.isVibrationEnabled()
            .onEach { isEnabled = it }
            .launchIn(CoroutineScope(Dispatchers.IO))
    }

    fun vibrateShort() {
        if (!isEnabled) return
        vibrate(50)
    }

    fun vibrateLong() {
        if (!isEnabled) return
        vibrate(200)
    }

    fun vibrateCorrect() {
        if (!isEnabled) return
        // Двойная вибрация для правильного ответа
        vibrate(50)
        Thread.sleep(100)
        vibrate(50)
    }

    fun vibrateWrong() {
        if (!isEnabled) return
        // Длинная вибрация для ошибки
        vibrate(100)
    }

    private fun vibrate(duration: Long) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            vibrator?.vibrate(VibrationEffect.createOneShot(duration, VibrationEffect.DEFAULT_AMPLITUDE))
        } else {
            @Suppress("DEPRECATION")
            vibrator?.vibrate(duration)
        }
    }
}