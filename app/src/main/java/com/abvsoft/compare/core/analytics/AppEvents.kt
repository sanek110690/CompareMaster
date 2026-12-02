package com.abvsoft.compare.core.analytics

import android.os.Bundle
import android.util.Log

/**
 * Локальный лог событий вместо Firebase Analytics.
 *
 * Форк стартовал без Firebase: на новый пакет ещё нет google-services.json.
 * Когда проект Firebase будет создан — заменить реализацию на
 * FirebaseAnalytics, API (logEvent / setAnalyticsCollectionEnabled)
 * совпадает с ним сознательно, чтобы тронуть только этот файл.
 */
object AppEvents {

    private const val TAG = "QuizEvents"

    fun logEvent(name: String, params: Bundle?) {
        val value = params?.keySet()?.joinToString(", ") { key ->
            val raw: Any? = params.getString(key) ?: params.getInt(key)
            "$key=$raw"
        } ?: ""
        Log.d(TAG, "$name {$value}")
    }

    fun setAnalyticsCollectionEnabled(enabled: Boolean) {
        Log.d(TAG, "analytics_collection_enabled=$enabled")
    }
}
