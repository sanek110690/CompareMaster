package com.abvsoft.compare.core.player

import android.content.Context
import android.media.MediaPlayer
import com.abvsoft.compare.R
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.qualifiers.ApplicationContext
import javax.inject.Inject
import javax.inject.Singleton
import kotlinx.coroutines.flow.first

@Singleton
class MusicPlayer @Inject constructor(
    @param:ApplicationContext private val context: Context,
    private val settingsRepository: SettingsRepository
) {
    private var mediaPlayer: MediaPlayer? = null

    /**
     * Запускает фоновую музыку, если она включена в настройках.
     *
     * Это единственная точка входа: вызывается и при старте/возврате активности
     * (MainActivity.onResume), и при включении музыки в настройках.
     * Плеер создаётся лениво, поэтому на чистой установке (музыка включена по
     * умолчанию) раньше играть было нечему — resumeMusic() дёргал start() у null.
     */
    suspend fun startMusic() {
        if (!settingsRepository.isMusicEnabled().first()) return

        if (mediaPlayer == null) {
            mediaPlayer = MediaPlayer.create(context, R.raw.background_music)?.apply {
                isLooping = true
            }
        }

        // false — и для только что созданного плеера, и для поставленного на паузу
        if (mediaPlayer?.isPlaying == false) {
            mediaPlayer?.start()
        }
    }

    fun stopMusic() {
        mediaPlayer?.stop()
        mediaPlayer?.release()
        mediaPlayer = null
    }

    fun pauseMusic() {
        mediaPlayer?.pause()
    }
}
