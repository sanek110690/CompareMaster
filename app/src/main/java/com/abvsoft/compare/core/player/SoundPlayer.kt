package com.abvsoft.compare.core.player

import android.content.Context
import android.media.AudioAttributes
import android.media.SoundPool
import com.abvsoft.compare.R
import com.abvsoft.compare.core.di.IoDispatcher
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.flow.launchIn
import kotlinx.coroutines.flow.onEach
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class SoundPlayer @Inject constructor(
    @param:ApplicationContext private val context: Context,
    settingsRepository: SettingsRepository,
    @param:IoDispatcher private val dispatcher: CoroutineDispatcher
) {

    private var soundPool: SoundPool
    private var sounds = mutableMapOf<Int, Int>()
    private var isEnabled = true
    private val scope = CoroutineScope(dispatcher)

    init {
        val audioAttributes = AudioAttributes.Builder()
            .setUsage(AudioAttributes.USAGE_GAME)
            .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
            .build()

        soundPool = SoundPool.Builder()
            .setMaxStreams(5)
            .setAudioAttributes(audioAttributes)
            .build()

        loadSounds()

        // Следим за настройками звука
        settingsRepository.isSoundEnabled()
            .onEach { isEnabled = it }
            .launchIn(scope)
    }

    private fun loadSounds() {
        sounds[R.raw.click] = soundPool.load(context, R.raw.click, 1)
        sounds[R.raw.correct] = soundPool.load(context, R.raw.correct, 1)
        sounds[R.raw.wrong] = soundPool.load(context, R.raw.wrong, 1)
        sounds[R.raw.achievement] = soundPool.load(context, R.raw.achievement, 1)
        sounds[R.raw.game_over] = soundPool.load(context, R.raw.game_over, 1)
        sounds[R.raw.win] = soundPool.load(context, R.raw.win, 1)
    }

    fun playClick() {
        playSound(R.raw.click)
    }

    fun playCorrect() {
        playSound(R.raw.correct)
    }

    fun playWrong() {
        playSound(R.raw.wrong)
    }

    fun playAchievement() {
        playSound(R.raw.achievement)
    }

    fun playGameOver() {
        playSound(R.raw.game_over)
    }

    fun playWin() {
        playSound(R.raw.win)
    }

    private fun playSound(rawId: Int) {
        if (!isEnabled) return
        val soundId = sounds[rawId] ?: return
        soundPool.play(soundId, 1.0f, 1.0f, 1, 0, 1.0f)
    }

    fun release() {
        soundPool.release()
    }
}