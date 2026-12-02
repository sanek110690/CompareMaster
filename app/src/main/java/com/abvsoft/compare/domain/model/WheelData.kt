package com.abvsoft.compare.domain.model

import kotlin.random.Random

/**
 * Приз колеса фортуны (одна прокрутка в день).
 * Очки (+N) суммируются в отдельный бонусный счёт и репозиторием
 * статистики добавляются к totalScore — ранг растёт без фейковых партий.
 */
sealed class WheelReward {

    /** Очки в общий счёт (ранг/статистика). */
    data class PointsBonus(val amount: Int) : WheelReward()

    /** ×2 очки на [Wheel.DOUBLE_SCORE_MILLIS] — кроме «Ва-банка» (там свой банк). */
    data object DoubleScore : WheelReward()

    /** Заряд бесплатной подсказки «50/50»: спишется вместо rewarded-рекламы. */
    data object FreeFifty : WheelReward()

    /** Заряд бесплатной заморозки таймера (режимы с таймером). */
    data object FreeFreeze : WheelReward()

    /** Заряд бесплатного «Звонка другу» (Классика, «Ва-банк»). */
    data object FreeFriend : WheelReward()

    /** Заряд бесплатного скипа вопроса (режим «Без ошибок»). */
    data object FreeSkip : WheelReward()

    /** Стабильный id для аналитики. */
    val id: String
        get() = when (this) {
            is PointsBonus -> "points_$amount"
            DoubleScore -> "double_score"
            FreeFifty -> "free_fifty"
            FreeFreeze -> "free_freeze"
            FreeFriend -> "free_friend"
            FreeSkip -> "free_skip"
        }
}

/**
 * Состояние колеса из хранилища настроек.
 * [lastSpinDay] — номер локального дня последней прокрутки
 * (см. [com.abvsoft.compare.core.util.localEpochDay]); 0 — ещё не крутили.
 * [doubleScoreUntil] — epoch ms, до которого действует ×2 очков; 0 — не активен.
 * Счётчики free* — неиспользованные заряды бесплатных подсказок
 * (выиграны на колесе, списываются в партии вместо рекламы).
 */
data class WheelData(
    val lastSpinDay: Long = 0L,
    val doubleScoreUntil: Long = 0L,
    val freeFifty: Int = 0,
    val freeFreeze: Int = 0,
    val freeFriend: Int = 0,
    val freeSkip: Int = 0,
    /** Дополнительные вращения, заработанные квестом; тратятся после дневного. */
    val extraSpins: Int = 0
)

/** Каталог секторов колеса и правила выбора приза. */
object Wheel {

    /** Сколько минут действует приз «×2 очки». */
    const val DOUBLE_SCORE_MILLIS: Long = 30 * 60 * 1000L

    /** Секторы с весами (сумма произвольная — берётся относительная доля). */
    val rewards: List<Pair<WheelReward, Int>> = listOf(
        WheelReward.PointsBonus(50) to 30,
        WheelReward.PointsBonus(100) to 25,
        WheelReward.PointsBonus(500) to 5,
        WheelReward.DoubleScore to 15,
        WheelReward.FreeFifty to 15,
        WheelReward.FreeFreeze to 15,
        WheelReward.FreeFriend to 15,
        WheelReward.FreeSkip to 15
    )

    /** Индекс сектора для приза (для позиционирования стрелки). */
    fun indexOf(reward: WheelReward): Int = rewards.indexOfFirst { it.first == reward }

    /** Взвешенный выбор приза по готовому роллу [0..1) — удобно в тестах. */
    fun pickWeighted(roll: Double): WheelReward {
        val total = rewards.sumOf { it.second }
        var acc = roll * total
        for ((reward, weight) in rewards) {
            acc -= weight
            if (acc < 0) return reward
        }
        return rewards.last().first
    }

    /** Взвешенный выбор приза. */
    fun pickWeighted(random: Random = Random): WheelReward =
        pickWeighted(random.nextDouble())
}
