package com.abvsoft.compare.data.repository

import com.abvsoft.compare.data.local.datastore.SettingsDataStore
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.runTest
import org.junit.Assert.assertEquals
import org.junit.Before
import org.junit.Test

class SettingsRepositoryImplTest {

    private lateinit var settingsDataStore: SettingsDataStore
    private lateinit var repository: SettingsRepositoryImpl

    @Before
    fun setup() {
        settingsDataStore = mockk()

        every {
            settingsDataStore.isSoundEnabled
        } returns flowOf(true)

        every {
            settingsDataStore.isVibrationEnabled
        } returns flowOf(false)

        every {
            settingsDataStore.isMusicEnabled
        } returns flowOf(true)

        repository = SettingsRepositoryImpl(settingsDataStore)
    }

    @Test
    fun `isSoundEnabled returns data store flow`() = runTest {
        val result = repository.isSoundEnabled()

        assertEquals(true, result.first())
    }

    @Test
    fun `isVibrationEnabled returns data store flow`() = runTest {
        val result = repository.isVibrationEnabled()

        assertEquals(false, result.first())
    }

    @Test
    fun `isMusicEnabled returns data store flow`() = runTest {
        val result = repository.isMusicEnabled()

        assertEquals(true, result.first())
    }

    @Test
    fun `setSoundEnabled delegates value to data store`() = runTest {
        coEvery {
            settingsDataStore.setSoundEnabled(any())
        } returns Unit

        repository.setSoundEnabled(false)

        coVerify(exactly = 1) {
            settingsDataStore.setSoundEnabled(false)
        }
    }

    @Test
    fun `setVibrationEnabled delegates value to data store`() = runTest {
        coEvery {
            settingsDataStore.setVibrationEnabled(any())
        } returns Unit

        repository.setVibrationEnabled(true)

        coVerify(exactly = 1) {
            settingsDataStore.setVibrationEnabled(true)
        }
    }

    @Test
    fun `setMusicEnabled delegates value to data store`() = runTest {
        coEvery {
            settingsDataStore.setMusicEnabled(any())
        } returns Unit

        repository.setMusicEnabled(false)

        coVerify(exactly = 1) {
            settingsDataStore.setMusicEnabled(false)
        }
    }
}