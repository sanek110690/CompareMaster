package com.abvsoft.compare.core.ads

import android.content.Context
import androidx.core.content.edit
import com.abvsoft.compare.R
import com.abvsoft.compare.core.util.openExternalUrl
import com.yandex.mobile.ads.common.YandexAds
import com.abvsoft.compare.core.analytics.AppEvents
import dagger.hilt.android.qualifiers.ApplicationContext
import javax.inject.Inject
import javax.inject.Singleton

/**
 * Согласие на обработку персональных данных для рекламы и инициализация Yandex Mobile Ads.
 *
 * Порядок важен: согласие передаётся в SDK ДО инициализации (требование документации),
 * и при каждом запуске приложения. Поэтому [initializeYandexAds] вызывается из MainActivity
 * на каждом старте, а не только при первом выборе пользователя.
 */
@Singleton
class AdsConsentManager @Inject constructor(
    @param:ApplicationContext private val context: Context,
    private val adManager: AdManager
) {

    private val preferences = context.getSharedPreferences(
        PREFS_NAME,
        Context.MODE_PRIVATE
    )

    /**
     * Аналитика тоже не должна собирать данные до согласия.
     * По умолчанию сбор выключен в манифесте
     * (`firebase_analytics_collection_enabled=false`) и включается здесь.
     */
    private val firebaseAnalytics = AppEvents

    /** Инициализация SDK выполняется один раз за процесс. */
    private var isInitialized = false

    /**
     * Был ли уже выбор пользователя.
     *
     * Проверяем именно наличие ключа: отказ — это тоже выбор,
     * и повторно спрашивать пользователя нельзя.
     */
    fun hasConsentChoice(): Boolean = preferences.contains(KEY_CONSENT)

    /** Сохранённое согласие; если выбора ещё не было — false. */
    fun getConsent(): Boolean = preferences.getBoolean(KEY_CONSENT, false)

    /**
     * Применяет согласие и при необходимости инициализирует SDK.
     *
     * Вызывается при каждом запуске приложения и при первом выборе в диалоге.
     */
    fun initializeYandexAds(consent: Boolean) {
        setConsent(consent)
        ensureInitialized()
    }

    /**
     * Меняет согласие без повторной инициализации.
     *
     * Нужен, когда пользователь меняет или отзывает согласие в настройках уже после старта:
     * SDK инициализирован, новое значение применится к последующим запросам рекламы.
     * Уже загруженное объявление при этом сбрасывается — оно получено под старым согласием
     * и не должно быть показано после смены решения.
     */
    fun setConsent(consent: Boolean) {
        val previous = getConsent()

        saveConsent(consent)
        YandexAds.setUserConsent(consent)
        firebaseAnalytics.setAnalyticsCollectionEnabled(consent)

        if (isInitialized && previous != consent) {
            adManager.invalidateAds()
        }
    }

    /**
     * Ссылка на политику конфиденциальности.
     *
     * @return null, если ссылка ещё не заполнена — тогда кнопка политики не показывается.
     */
    fun privacyPolicyUrl(): String? {
        return context.getString(R.string.privacy_policy_url)
            .trim()
            .takeIf { it.isNotEmpty() }
    }

    fun aboutUrl(): String? {
        return context.getString(R.string.about_url)
            .trim()
            .takeIf { it.isNotEmpty() }
    }

    fun openPrivacyPolicy() {
        openExternalUrl(context, privacyPolicyUrl())
    }

    fun openAboutApp() {
        openExternalUrl(context, aboutUrl())
    }

    private fun ensureInitialized() {
        if (isInitialized) return
        isInitialized = true

        // Приложение не детское по умолчанию; детские издания переопределяют
        // `res/values/bools.xml` → `age_restricted = true`.
        YandexAds.setAgeRestricted(context.resources.getBoolean(R.bool.age_restricted))

        YandexAds.initialize(context) {
            // Yandex Mobile Ads SDK initialized
        }
    }

    private fun saveConsent(consent: Boolean) {
        preferences.edit {
            putBoolean(KEY_CONSENT, consent)
        }
    }

    companion object {
        private const val PREFS_NAME = "ads_consent"
        private const val KEY_CONSENT = "user_consent"
    }
}
