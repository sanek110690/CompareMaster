package com.abvsoft.compare.data.repository

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.emptyPreferences
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import com.abvsoft.compare.core.di.IoDispatcher
import com.abvsoft.compare.domain.model.JourneyProgress
import com.abvsoft.compare.domain.model.JourneyStatistics
import com.abvsoft.compare.domain.model.LevelConfig
import com.abvsoft.compare.domain.model.LevelResult
import com.abvsoft.compare.domain.repository.JourneyRepository
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.catch
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.withContext
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json
import javax.inject.Inject
import javax.inject.Singleton

// Повреждённый файл прогресса заменяем пустым: иначе CorruptionException
// улетает в корутину init() у JourneyViewModel и экран не открывается вообще
private val Context.dataStore: DataStore<Preferences> by preferencesDataStore(
    name = "journey",
    corruptionHandler = ReplaceFileCorruptionHandler { emptyPreferences() }
)

@Singleton
class JourneyRepositoryImpl @Inject constructor(
    @param:ApplicationContext private val context: Context,
    @param:IoDispatcher private val ioDispatcher: CoroutineDispatcher
) : JourneyRepository {

    private val json = Json { ignoreUnknownKeys = true }

    private object Keys {
        val CURRENT_LEVEL = intPreferencesKey("current_level")
        val MAX_UNLOCKED_LEVEL = intPreferencesKey("max_unlocked_level")
        val STARS_DATA = stringPreferencesKey("stars_data")
        val COMPLETED_LEVELS = stringPreferencesKey("completed_levels")
    }

    override suspend fun getProgress(): JourneyProgress = withContext(ioDispatcher) {
        val preferences = try {
            context.dataStore.data.first()
        } catch (_: Exception) {
            // Файл повреждён или недоступен — отдаём начальный прогресс
            return@withContext JourneyProgress()
        }

        val currentLevel = preferences[Keys.CURRENT_LEVEL] ?: 1
        val maxUnlockedLevel = preferences[Keys.MAX_UNLOCKED_LEVEL] ?: 1

        val starsData = preferences[Keys.STARS_DATA] ?: "{}"
        val starsPerLevel = try {
            json.decodeFromString<Map<Int, Int>>(starsData)
        } catch (_: Exception) {
            emptyMap()
        }

        val completedData = preferences[Keys.COMPLETED_LEVELS] ?: "[]"
        val completedLevels = try {
            json.decodeFromString<Set<Int>>(completedData)
        } catch (_: Exception) {
            emptySet()
        }

        JourneyProgress(
            currentLevel = currentLevel,
            maxUnlockedLevel = maxUnlockedLevel,
            starsPerLevel = starsPerLevel,
            completedLevels = completedLevels
        )
    }

    override fun getProgressFlow(): Flow<JourneyProgress> {
        return context.dataStore.data.map { preferences ->
            val currentLevel = preferences[Keys.CURRENT_LEVEL] ?: 1
            val maxUnlockedLevel = preferences[Keys.MAX_UNLOCKED_LEVEL] ?: 1

            val starsData = preferences[Keys.STARS_DATA] ?: "{}"
            val starsPerLevel = try {
                json.decodeFromString<Map<Int, Int>>(starsData)
            } catch (_: Exception) {
                emptyMap()
            }

            val completedData = preferences[Keys.COMPLETED_LEVELS] ?: "[]"
            val completedLevels = try {
                json.decodeFromString<Set<Int>>(completedData)
            } catch (_: Exception) {
                emptySet()
            }

            JourneyProgress(
                currentLevel = currentLevel,
                maxUnlockedLevel = maxUnlockedLevel,
                starsPerLevel = starsPerLevel,
                completedLevels = completedLevels
            )
        }.catch {
            // Ошибка чтения — показываем начальный прогресс вместо краша экрана
            emit(JourneyProgress())
        }
    }

    override suspend fun saveLevelResult(result: LevelResult): Unit = withContext(ioDispatcher) {
        // Если уровень не пройден — не сохраняем ничего
        if (result.stars == 0) {
            return@withContext
        }

        val progress = getProgress()

        val currentStars = progress.starsPerLevel[result.levelNumber] ?: 0
        val newStars = maxOf(currentStars, result.stars)

        val newStarsPerLevel = progress.starsPerLevel.toMutableMap()
        newStarsPerLevel[result.levelNumber] = newStars

        val newCompletedLevels = progress.completedLevels.toMutableSet()
        newCompletedLevels.add(result.levelNumber)

        // Разблокируем следующий уровень только при первом прохождении
        val isFirstCompletion = result.levelNumber !in progress.completedLevels
        val newMaxUnlockedLevel = if (isFirstCompletion) {
            maxOf(progress.maxUnlockedLevel, result.levelNumber + 1).coerceAtMost(30)
        } else {
            progress.maxUnlockedLevel
        }

        context.dataStore.edit { preferences ->
            // Не трогаем CURRENT_LEVEL при повторном прохождении
            if (isFirstCompletion) {
                preferences[Keys.CURRENT_LEVEL] = result.levelNumber + 1
            }
            preferences[Keys.MAX_UNLOCKED_LEVEL] = newMaxUnlockedLevel
            preferences[Keys.STARS_DATA] = json.encodeToString(newStarsPerLevel)
            preferences[Keys.COMPLETED_LEVELS] = json.encodeToString(newCompletedLevels)
        }
    }

    override suspend fun unlockLevel(level: Int) = withContext(ioDispatcher) {
        val progress = getProgress()
        if (level > progress.maxUnlockedLevel) {
            context.dataStore.edit { preferences ->
                preferences[Keys.MAX_UNLOCKED_LEVEL] = level
            }
        }
    }

    override suspend fun resetProgress(): Unit = withContext(ioDispatcher) {
        context.dataStore.edit { preferences ->
            preferences.clear()
        }
    }

    override suspend fun getJourneyStatistics(): JourneyStatistics = withContext(ioDispatcher) {
        val progress = getProgress()

        val levelsCompleted = progress.completedLevels.size
        val starsEarned = progress.totalStars

        // Всего уровней — из LevelConfig (30)
        val totalLevels = LevelConfig.getAllLevels().size
        val totalStars = totalLevels * 3

        // Лучший результат на одном уровне (0–3)
        val bestStars = progress.starsPerLevel.values.maxOrNull() ?: 0

        // Новое: вычисляем миры и идеальные уровни
        val worldsCompleted = calculateWorldsCompleted(progress.completedLevels)
        val perfectLevels = progress.starsPerLevel.count { (_, stars) -> stars == 3 }

        JourneyStatistics(
            levelsCompleted = levelsCompleted,
            totalLevels = totalLevels,
            starsEarned = starsEarned,
            totalStars = totalStars,
            bestStars = bestStars,
            worldsCompleted = worldsCompleted,
            perfectLevels = perfectLevels
        )
    }

    /**
    * Мир считается пройденным, если ВСЕ его уровни в completedLevels.
    * Уровни 1–6 = мир 0, 7–12 = мир 1, и т.д.
    */
    private fun calculateWorldsCompleted(completedLevels: Set<Int>): Int {
        val worlds = listOf(
            1..6,    // Мир 1: Новичок
            7..12,   // Мир 2: Любитель
            13..18,  // Мир 3: Знаток
            19..24,  // Мир 4: Эксперт
            25..30   // Мир 5: Легенда
        )
        return worlds.count { world -> world.all { it in completedLevels } }
    }
}