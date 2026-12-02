package com.abvsoft.compare.data.local.datastore

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.core.handlers.ReplaceFileCorruptionHandler
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.emptyPreferences
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import com.abvsoft.compare.BuildConfig
import dagger.hilt.android.qualifiers.ApplicationContext
import jakarta.inject.Inject
import jakarta.inject.Singleton
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map

// Повреждённый файл заменяем пустым: иначе CorruptionException улетает
// в корутину игрового экрана и приложение падает на старте ответа
private val Context.globalStreakDataStore: DataStore<Preferences> by preferencesDataStore(
    name = BuildConfig.DATASTORE_GLOBAL_STREAK_NAME,
    corruptionHandler = ReplaceFileCorruptionHandler { emptyPreferences() }
)

@Singleton
class GlobalStreakDataStore @Inject constructor(
    @param:ApplicationContext private val context: Context
) {

    companion object {
        private val CURRENT_STREAK = intPreferencesKey("current_streak")
    }

    /**
     * Увеличивает серию.
     *
     * Вызывается на каждый правильный ответ, поэтому сбой записи не должен
     * ронять игру: серия просто останется прежней.
     */
    suspend fun increment(): Int {
        var newStreak = 0

        try {
            context.globalStreakDataStore.edit { preferences ->
                val current = preferences[CURRENT_STREAK] ?: 0
                newStreak = current + 1
                preferences[CURRENT_STREAK] = newStreak
            }
        } catch (_: Exception) {
            // записать не удалось — возвращаем 0, серия не изменилась
        }

        return newStreak
    }

    suspend fun reset() {
        try {
            context.globalStreakDataStore.edit { preferences ->
                preferences[CURRENT_STREAK] = 0
            }
        } catch (_: Exception) {
            // записать не удалось — оставляем как есть
        }
    }

    suspend fun getCurrentStreak(): Int {
        return try {
            context.globalStreakDataStore.data
                .map { preferences ->
                    preferences[CURRENT_STREAK] ?: 0
                }
                .first()
        } catch (_: Exception) {
            0
        }
    }
}