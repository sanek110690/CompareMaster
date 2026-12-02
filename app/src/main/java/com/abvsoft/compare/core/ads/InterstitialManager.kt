package com.abvsoft.compare.core.ads

import android.app.Activity
import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.longPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.flow.first
import javax.inject.Inject
import javax.inject.Singleton

private val Context.interstitialDataStore: DataStore<Preferences> by preferencesDataStore(
    name = "interstitial"
)

@Singleton
class InterstitialManager @Inject constructor(
    @param:ApplicationContext private val context: Context,
    private val adManager: AdManager
) {
    companion object {
        private const val COOLDOWN_MS = 5 * 60 * 1000L   // 5 минут
        private val LAST_SHOWN_KEY = longPreferencesKey("last_interstitial_shown_at")
    }

    /**
     * Можно ли показать Interstitial.
     * Условия: реклама загружена + прошло >= 5 минут с последнего показа
     * (или с последнего Rewarded — см. markRewardedShown()).
     */
    suspend fun canShow(): Boolean {
        if (!adManager.isInterstitialLoaded()) return false

        val lastShown = context.interstitialDataStore.data.first()[LAST_SHOWN_KEY] ?: 0L
        return System.currentTimeMillis() - lastShown >= COOLDOWN_MS
    }

    /**
     * Показывает Interstitial. Время последнего показа записывается
     * сразу — чтобы cooldown работал даже при ошибке показа.
     *
     * Если реклама не загружена — onDismissed вызывается сразу.
     * [placement] — где вызван показ (play_again / game_over_menu / game_exit),
     * попадает в параметр `placement` событий ad_shown/ad_dismissed.
     */
    suspend fun show(
        activity: Activity,
        onDismissed: () -> Unit,
        placement: String = ""
    ) {
        // Записываем время сразу
        context.interstitialDataStore.edit { prefs ->
            prefs[LAST_SHOWN_KEY] = System.currentTimeMillis()
        }

        if (!adManager.isInterstitialLoaded()) {
            onDismissed()
            return
        }

        adManager.showInterstitial(
            activity = activity,
            onDismissed = onDismissed,
            onFailedToShow = { onDismissed() },
            placement = placement
        )
    }

    /**
     * Вызывается после показа Rewarded.
     * Сбрасывает cooldown Interstitial — как будто показали Interstitial.
     * Чтобы не показывать две рекламы подряд.
     */
    suspend fun markRewardedShown() {
        context.interstitialDataStore.edit { prefs ->
            prefs[LAST_SHOWN_KEY] = System.currentTimeMillis()
        }
    }
}