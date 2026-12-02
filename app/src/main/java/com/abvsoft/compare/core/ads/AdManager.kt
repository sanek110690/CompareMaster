package com.abvsoft.compare.core.ads

import android.app.Activity
import android.content.Context
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.util.Log
import com.abvsoft.compare.BuildConfig
import com.yandex.mobile.ads.common.AdError
import com.yandex.mobile.ads.common.AdRequest
import com.yandex.mobile.ads.common.AdRequestError
import com.yandex.mobile.ads.common.ImpressionData
import com.yandex.mobile.ads.interstitial.InterstitialAd
import com.yandex.mobile.ads.interstitial.InterstitialAdEventListener
import com.yandex.mobile.ads.interstitial.InterstitialAdLoadListener
import com.yandex.mobile.ads.interstitial.InterstitialAdLoader
import com.yandex.mobile.ads.rewarded.Reward
import com.yandex.mobile.ads.rewarded.RewardedAd
import com.yandex.mobile.ads.rewarded.RewardedAdEventListener
import com.yandex.mobile.ads.rewarded.RewardedAdLoadListener
import com.yandex.mobile.ads.rewarded.RewardedAdLoader
import com.abvsoft.compare.core.analytics.AppEvents
import dagger.hilt.android.qualifiers.ApplicationContext
import javax.inject.Inject
import javax.inject.Singleton


@Singleton
class AdManager @Inject constructor(
    @param:ApplicationContext private val context: Context
) {

    companion object {
        private const val TAG = "AdManager"

        /**
         * Сколько ждём колбэк загрузки, прежде чем считать флаг «загрузка идёт» залипшим.
         * Без этого один потерянный колбэк SDK выключал рекламу до перезапуска процесса.
         */
        private const val LOAD_TIMEOUT_MS = 60_000L

        private const val EVENT_AD_LOADED = "ad_loaded"
        private const val EVENT_AD_FAILED = "ad_failed"
        private const val EVENT_AD_SHOWN = "ad_shown"
        private const val EVENT_AD_REWARDED = "ad_rewarded"
        private const val EVENT_AD_DISMISSED = "ad_dismissed"
        private const val EVENT_AD_REQUEST_WHEN_NULL = "ad_request_when_null"

        private const val PARAM_AD_TYPE = "ad_type"
        private const val PARAM_AD_UNIT_ID = "ad_unit_id"

        /** Где вызван показ (rewarded/interstitial): см. вызовы show*. */
        private const val PARAM_PLACEMENT = "placement"

        private const val PARAM_ERROR_CODE = "error_code"
        private const val PARAM_ERROR_DESCRIPTION = "error_description"
        private const val PARAM_CONTEXT = "context"

        private const val TYPE_REWARDED = "rewarded"
        private const val TYPE_INTERSTITIAL = "interstitial"

        private const val REASON_LOAD_TIMEOUT = "load_timeout"
        private const val REASON_ACTIVITY_UNAVAILABLE = "activity_unavailable"
        private const val REASON_SHOW_EXCEPTION = "show_exception"
    }

    private val analytics = AppEvents

    private val mainHandler = Handler(Looper.getMainLooper())

    // ─── Rewarded ────────────────────────────────────────
    private var rewardedAd: RewardedAd? = null
    private var rewardedAdLoader: RewardedAdLoader? = null
    private var isRewardedLoading = false
    private var isRewardedShowing = false

    /**
     * Поколение загрузки: позволяет игнорировать колбэки «просроченного» загрузчика
     * после таймаута (иначе старый колбэк мог перезаписать состояние нового).
     */
    private var rewardedLoadGeneration = 0

    // ─── Interstitial ────────────────────────────────────
    private var interstitialAd: InterstitialAd? = null
    private var interstitialAdLoader: InterstitialAdLoader? = null
    private var isInterstitialLoading = false
    private var isInterstitialShowing = false
    private var interstitialLoadGeneration = 0

    private val rewardedLoadTimeout = Runnable {
        if (!isRewardedLoading) return@Runnable

        isRewardedLoading = false
        rewardedLoadGeneration++
        Log.w(TAG, "Rewarded load timed out, flag reset")
        logAdLoadFailure(
            adType = TYPE_REWARDED,
            adUnitId = rewardedAdUnitId,
            errorCode = -1,
            errorDescription = REASON_LOAD_TIMEOUT
        )
    }

    private val interstitialLoadTimeout = Runnable {
        if (!isInterstitialLoading) return@Runnable

        isInterstitialLoading = false
        interstitialLoadGeneration++
        Log.w(TAG, "Interstitial load timed out, flag reset")
        logAdLoadFailure(
            adType = TYPE_INTERSTITIAL,
            adUnitId = interstitialAdUnitId,
            errorCode = -1,
            errorDescription = REASON_LOAD_TIMEOUT
        )
    }

    // ─────────────────────────────────────────────────────
    // Rewarded
    // ─────────────────────────────────────────────────────

    fun isRewardedLoaded(): Boolean = rewardedAd != null

    private var rewardedAdUnitId = BuildConfig.AD_REWARDED_ID
    private var interstitialAdUnitId = BuildConfig.AD_INTERSTITIAL_ID

    fun loadRewarded(
        adUnitId: String = BuildConfig.AD_REWARDED_ID,
        onLoaded: (() -> Unit)? = null,
        onFailed: ((String) -> Unit)? = null
    ) {
        if (rewardedAd != null || isRewardedLoading) return
        rewardedAdUnitId = adUnitId
        isRewardedLoading = true

        val generation = ++rewardedLoadGeneration
        mainHandler.postDelayed(rewardedLoadTimeout, LOAD_TIMEOUT_MS)

        val loader = RewardedAdLoader(context).also { rewardedAdLoader = it }
        val config = AdRequest.Builder(adUnitId).build()

        loader.loadAd(config, object : RewardedAdLoadListener {
            override fun onAdLoaded(rewarded: RewardedAd) {
                if (generation != rewardedLoadGeneration) return

                mainHandler.removeCallbacks(rewardedLoadTimeout)
                isRewardedLoading = false
                rewardedAd = rewarded
                Log.d(TAG, "Rewarded loaded")

                analytics.logEvent(EVENT_AD_LOADED, Bundle().apply {
                    putString(PARAM_AD_TYPE, TYPE_REWARDED)
                    putString(PARAM_AD_UNIT_ID, adUnitId)
                })

                onLoaded?.invoke()
            }

            override fun onAdFailedToLoad(error: AdRequestError) {
                if (generation != rewardedLoadGeneration) return

                mainHandler.removeCallbacks(rewardedLoadTimeout)
                isRewardedLoading = false
                rewardedAd = null
                Log.e(TAG, "Rewarded load failed: code=${error.code}, desc=${error.description}")

                logAdLoadFailure(
                    adType = TYPE_REWARDED,
                    adUnitId = adUnitId,
                    errorCode = error.code,
                    errorDescription = error.description
                )

                onFailed?.invoke("${error.code}: ${error.description}")
            }
        })
    }

    fun showRewarded(
        activity: Activity,
        onRewarded: () -> Unit,
        onDismissed: () -> Unit = {},
        onFailedToShow: (String) -> Unit = {},
        /** Где вызван показ: second_chance / double_score / save_life / skip_question. */
        placement: String = ""
    ) {
        val ad = rewardedAd
        if (ad == null || isRewardedShowing) {
            Log.w(TAG, "showRewarded called, but ad is null or already showing")
            logAdRequestWhenNull(TYPE_REWARDED, "showRewarded_null")
            onFailedToShow("Rewarded not loaded")
            return
        }

        // Показ в момент, когда активити уже умирает, роняет приложение и течёт памятью.
        if (activity.isFinishing || activity.isDestroyed) {
            Log.w(TAG, "showRewarded called, but activity is not available")
            logAdFailedToShow(TYPE_REWARDED, REASON_ACTIVITY_UNAVAILABLE)
            onFailedToShow(REASON_ACTIVITY_UNAVAILABLE)
            return
        }

        // Забираем объект из поля сразу: повторный show() на том же инстансе
        // подменял слушатель и «подвешивал» первый сценарий.
        rewardedAd = null
        isRewardedShowing = true

        var rewarded = false
        var handled = false

        ad.setAdEventListener(object : RewardedAdEventListener {
            override fun onAdShown() {
                Log.d(TAG, "Rewarded shown")
                analytics.logEvent(EVENT_AD_SHOWN, Bundle().apply {
                    putString(PARAM_AD_TYPE, TYPE_REWARDED)
                    putString(PARAM_PLACEMENT, placement)
                })
            }

            override fun onAdFailedToShow(adError: AdError) {
                if (handled) return
                handled = true
                isRewardedShowing = false
                Log.e(TAG, "Rewarded failed to show: ${adError.description}")

                ad.setAdEventListener(null)

                logAdFailedToShow(TYPE_REWARDED, adError.description)
                onFailedToShow(adError.description)

                loadRewarded(adUnitId = rewardedAdUnitId)
            }

            override fun onAdDismissed() {
                if (handled) return
                handled = true
                isRewardedShowing = false
                Log.d(TAG, "Rewarded dismissed, rewarded=$rewarded")

                analytics.logEvent(EVENT_AD_DISMISSED, Bundle().apply {
                    putString(PARAM_AD_TYPE, TYPE_REWARDED)
                    putString(PARAM_PLACEMENT, placement)
                    putString("rewarded", rewarded.toString())
                })

                ad.setAdEventListener(null)

                onDismissed()
                loadRewarded(adUnitId = rewardedAdUnitId)
            }

            override fun onAdClicked() {}
            override fun onAdImpression(impressionData: ImpressionData?) {}

            override fun onRewarded(reward: Reward) {
                if (rewarded) return

                rewarded = true
                analytics.logEvent(EVENT_AD_REWARDED, Bundle().apply {
                    putString(PARAM_AD_TYPE, TYPE_REWARDED)
                    putString(PARAM_PLACEMENT, placement)
                })
                onRewarded()
            }
        })

        try {
            ad.show(activity)
        } catch (e: Exception) {
            // show() может бросить, если активити уже не годится для показа.
            if (handled) return
            handled = true
            isRewardedShowing = false
            ad.setAdEventListener(null)
            Log.e(TAG, "Rewarded show threw", e)

            val reason = e.message ?: REASON_SHOW_EXCEPTION
            logAdFailedToShow(TYPE_REWARDED, reason)
            onFailedToShow(reason)
            loadRewarded(adUnitId = rewardedAdUnitId)
        }
    }

    // ─────────────────────────────────────────────────────
    // Interstitial
    // ─────────────────────────────────────────────────────

    fun isInterstitialLoaded(): Boolean = interstitialAd != null

    fun loadInterstitial(
        adUnitId: String = BuildConfig.AD_INTERSTITIAL_ID,
        onLoaded: (() -> Unit)? = null,
        onFailed: ((String) -> Unit)? = null
    ) {
        if (interstitialAd != null || isInterstitialLoading) return
        interstitialAdUnitId = adUnitId

        isInterstitialLoading = true

        val generation = ++interstitialLoadGeneration
        mainHandler.postDelayed(interstitialLoadTimeout, LOAD_TIMEOUT_MS)

        val loader = InterstitialAdLoader(context).also { interstitialAdLoader = it }
        val config = AdRequest.Builder(adUnitId).build()

        loader.loadAd(config, object : InterstitialAdLoadListener {
            override fun onAdLoaded(interstitialAd: InterstitialAd) {
                if (generation != interstitialLoadGeneration) return

                mainHandler.removeCallbacks(interstitialLoadTimeout)
                isInterstitialLoading = false
                this@AdManager.interstitialAd = interstitialAd
                Log.d(TAG, "Interstitial loaded")

                analytics.logEvent(EVENT_AD_LOADED, Bundle().apply {
                    putString(PARAM_AD_TYPE, TYPE_INTERSTITIAL)
                    putString(PARAM_AD_UNIT_ID, adUnitId)
                })

                onLoaded?.invoke()
            }

            override fun onAdFailedToLoad(error: AdRequestError) {
                if (generation != interstitialLoadGeneration) return

                mainHandler.removeCallbacks(interstitialLoadTimeout)
                isInterstitialLoading = false
                interstitialAd = null
                Log.e(
                    TAG,
                    "Interstitial load failed: code=${error.code}, desc=${error.description}"
                )

                logAdLoadFailure(
                    adType = TYPE_INTERSTITIAL,
                    adUnitId = adUnitId,
                    errorCode = error.code,
                    errorDescription = error.description
                )

                onFailed?.invoke("${error.code}: ${error.description}")
            }
        })
    }

    fun showInterstitial(
        activity: Activity,
        onDismissed: () -> Unit = {},
        onFailedToShow: (String) -> Unit = {},
        /** Где вызван показ: play_again / game_over_menu / game_exit. */
        placement: String = ""
    ) {
        val ad = interstitialAd
        if (ad == null || isInterstitialShowing) {
            Log.w(TAG, "showInterstitial called, but ad is null or already showing")
            logAdRequestWhenNull(TYPE_INTERSTITIAL, "showInterstitial_null")
            onFailedToShow("Interstitial not loaded")
            return
        }

        if (activity.isFinishing || activity.isDestroyed) {
            Log.w(TAG, "showInterstitial called, but activity is not available")
            logAdFailedToShow(TYPE_INTERSTITIAL, REASON_ACTIVITY_UNAVAILABLE)
            onFailedToShow(REASON_ACTIVITY_UNAVAILABLE)
            return
        }

        interstitialAd = null
        isInterstitialShowing = true

        var handled = false

        ad.setAdEventListener(object : InterstitialAdEventListener {
            override fun onAdShown() {
                Log.d(TAG, "Interstitial shown")
                analytics.logEvent(EVENT_AD_SHOWN, Bundle().apply {
                    putString(PARAM_AD_TYPE, TYPE_INTERSTITIAL)
                    putString(PARAM_PLACEMENT, placement)
                })
            }

            override fun onAdFailedToShow(adError: AdError) {
                if (handled) return
                handled = true
                isInterstitialShowing = false
                Log.e(TAG, "Interstitial failed to show: ${adError.description}")

                ad.setAdEventListener(null)

                logAdFailedToShow(TYPE_INTERSTITIAL, adError.description)
                onFailedToShow(adError.description)

                loadInterstitial(adUnitId = interstitialAdUnitId)
            }

            override fun onAdDismissed() {
                if (handled) return
                handled = true
                isInterstitialShowing = false
                Log.d(TAG, "Interstitial dismissed")

                analytics.logEvent(EVENT_AD_DISMISSED, Bundle().apply {
                    putString(PARAM_AD_TYPE, TYPE_INTERSTITIAL)
                    putString(PARAM_PLACEMENT, placement)
                })

                ad.setAdEventListener(null)

                onDismissed()
                loadInterstitial(adUnitId = interstitialAdUnitId)
            }

            override fun onAdClicked() {}
            override fun onAdImpression(impressionData: ImpressionData?) {}
        })

        try {
            ad.show(activity)
        } catch (e: Exception) {
            if (handled) return
            handled = true
            isInterstitialShowing = false
            ad.setAdEventListener(null)
            Log.e(TAG, "Interstitial show threw", e)

            val reason = e.message ?: REASON_SHOW_EXCEPTION
            logAdFailedToShow(TYPE_INTERSTITIAL, reason)
            onFailedToShow(reason)
            loadInterstitial(adUnitId = interstitialAdUnitId)
        }
    }

    /**
     * Сбрасывает уже загруженную рекламу, не трогая ту, что сейчас на экране.
     *
     * Нужен при смене согласия: объявление, загруженное под старым согласием,
     * не должно быть показано после отзыва/выдачи согласия.
     */
    fun invalidateAds() {
        mainHandler.removeCallbacks(rewardedLoadTimeout)
        mainHandler.removeCallbacks(interstitialLoadTimeout)

        rewardedLoadGeneration++
        interstitialLoadGeneration++

        rewardedAd = null
        interstitialAd = null
        isRewardedLoading = false
        isInterstitialLoading = false

        Log.d(TAG, "Loaded ads invalidated (consent changed)")
    }

    // ─────────────────────────────────────────────────────
    // Logging helpers
    // ─────────────────────────────────────────────────────

    private fun logAdLoadFailure(
        adType: String,
        adUnitId: String,
        errorCode: Int,
        errorDescription: String
    ) {
        analytics.logEvent(EVENT_AD_FAILED, Bundle().apply {
            putString(PARAM_AD_TYPE, adType)
            putString(PARAM_AD_UNIT_ID, adUnitId)
            putLong(PARAM_ERROR_CODE, errorCode.toLong())
            putString(PARAM_ERROR_DESCRIPTION, errorDescription)
        })
    }

    private fun logAdFailedToShow(
        adType: String,
        errorDescription: String
    ) {
        analytics.logEvent(EVENT_AD_FAILED, Bundle().apply {
            putString(PARAM_AD_TYPE, adType)
            putString(PARAM_ERROR_DESCRIPTION, errorDescription)
        })
    }

    private fun logAdRequestWhenNull(
        adType: String,
        context: String
    ) {
        analytics.logEvent(EVENT_AD_REQUEST_WHEN_NULL, Bundle().apply {
            putString(PARAM_AD_TYPE, adType)
            putString(PARAM_CONTEXT, context)
        })
    }
}
