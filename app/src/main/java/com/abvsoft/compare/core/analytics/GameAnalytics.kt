package com.abvsoft.compare.core.analytics

import android.content.Context
import android.os.Bundle
import dagger.hilt.android.qualifiers.ApplicationContext
import javax.inject.Inject
import javax.inject.Singleton

/**
 * Продуктовая аналитика (Firebase) — дополнение к рекламным событиям
 * из [com.abvsoft.compare.core.ads.AdManager].
 *
 * Логируется то, по чему принимаются продуктовые решения: запуск режимов
 * (нужны ли новые режимы), использование Rewarded-офферов (доходные ли
 * поинты), кэшауты в «Ва-банке» (не жалко ли игрокам рисковать — вводная
 * для внутренней валюты). Имена событий/параметров — snake_case
 * по конвенции Firebase Analytics.
 */
@Singleton
class GameAnalytics @Inject constructor(
    @ApplicationContext context: Context
) {
    private val analytics = AppEvents

    /** Партия начата в режиме [modeId] (см. GameMode.id). */
    fun logModeStarted(modeId: String) {
        analytics.logEvent(EVENT_MODE_STARTED, Bundle().apply {
            putString(PARAM_MODE_ID, modeId)
        })
    }

    /** «Ва-банк»: оффер «Второй шанс» показан после сгоревшего банка. */
    fun logSecondChanceShown() {
        analytics.logEvent(EVENT_SECOND_CHANCE_SHOWN, null)
    }

    /** «Ва-банк»: рекламу посмотрели — партия продолжена с [bank] (половина сгоревшего). */
    fun logSecondChanceUsed(bank: Int) {
        analytics.logEvent(EVENT_SECOND_CHANCE_USED, Bundle().apply {
            putInt(PARAM_BANK, bank)
        })
    }

    /** «Ва-банк»: банк [bank] забран без ошибки, партия завершена. */
    fun logCashOut(bank: Int) {
        analytics.logEvent(EVENT_CASH_OUT, Bundle().apply {
            putInt(PARAM_BANK, bank)
        })
    }

    /** Колесо фортуны: выпал приз [rewardId] (points_50/double_score/free_fifty/free_freeze/free_friend/free_skip). */
    fun logWheelSpin(rewardId: String) {
        analytics.logEvent(EVENT_WHEEL_SPIN, Bundle().apply {
            putString(PARAM_REWARD_ID, rewardId)
        })
    }

    companion object {
        private const val EVENT_MODE_STARTED = "mode_started"
        private const val EVENT_SECOND_CHANCE_SHOWN = "second_chance_shown"
        private const val EVENT_SECOND_CHANCE_USED = "second_chance_used"
        private const val EVENT_CASH_OUT = "cash_out"
        private const val EVENT_WHEEL_SPIN = "wheel_spin"

        private const val PARAM_MODE_ID = "mode_id"
        private const val PARAM_BANK = "bank"
        private const val PARAM_REWARD_ID = "reward_id"
    }
}
