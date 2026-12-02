package com.abvsoft.compare.core.player

import android.content.Context
import android.media.MediaPlayer
import com.abvsoft.compare.domain.repository.SettingsRepository
import io.mockk.every
import io.mockk.mockk
import io.mockk.mockkStatic
import io.mockk.unmockkStatic
import io.mockk.verify
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.runTest
import org.junit.After
import org.junit.Test

class MusicPlayerTest {

    private val context = mockk<Context>(relaxed = true)
    private val settingsRepository = mockk<SettingsRepository>()

    @After
    fun tearDown() {
        unmockkStatic(MediaPlayer::class)
    }

    @Test
    fun `music starts when it is enabled in settings`() = runTest {
        val mediaPlayer = mockk<MediaPlayer>(relaxed = true)

        mockkStatic(MediaPlayer::class)
        every { MediaPlayer.create(any(), any<Int>()) } returns mediaPlayer
        every { mediaPlayer.isPlaying } returns false
        every { settingsRepository.isMusicEnabled() } returns flowOf(true)

        MusicPlayer(context, settingsRepository).startMusic()

        // Плеер создаётся и запускается — именно этого не происходило на чистой установке
        verify(exactly = 1) { MediaPlayer.create(any(), any<Int>()) }
        verify(exactly = 1) { mediaPlayer.start() }
    }

    @Test
    fun `music does not start when it is disabled in settings`() = runTest {
        mockkStatic(MediaPlayer::class)
        every { settingsRepository.isMusicEnabled() } returns flowOf(false)

        MusicPlayer(context, settingsRepository).startMusic()

        verify(exactly = 0) { MediaPlayer.create(any(), any<Int>()) }
    }

    @Test
    fun `repeated start does not create a second player or restart playback`() = runTest {
        var isPlaying = false
        val mediaPlayer = mockk<MediaPlayer>(relaxed = true)

        mockkStatic(MediaPlayer::class)
        every { MediaPlayer.create(any(), any<Int>()) } returns mediaPlayer
        every { mediaPlayer.isPlaying } answers { isPlaying }
        every { mediaPlayer.start() } answers { isPlaying = true }
        every { settingsRepository.isMusicEnabled() } returns flowOf(true)

        val player = MusicPlayer(context, settingsRepository)

        // startMusic() вызывается на каждом onResume
        player.startMusic()
        player.startMusic()

        verify(exactly = 1) { MediaPlayer.create(any(), any<Int>()) }
        verify(exactly = 1) { mediaPlayer.start() }
    }
}
