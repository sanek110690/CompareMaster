package com.abvsoft.compare.presentation.screen.game

import com.abvsoft.compare.domain.model.Achievement
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.domain.model.Rank

data class PhoneFriendAdvice(
    val suggestedOptionIndex: Int,
    val suggestedLetter: String,
    /** 0.0 = неуверен, 1.0 = абсолютно уверен */
    val confidence: Float
)

sealed class GameState {
    data object Loading : GameState()

    data class Active(
        val currentQuestion: Question,
        val questionNumber: Int,
        val totalQuestions: Int,
        val score: Int,
        val correctAnswers: Int,
        val streak: Int = 0,
        val livesRemaining: Int? = null,
        val timeRemaining: Long? = null,
        val skipsRemaining: Int? = null,
        val reviveCount: Int = 0,
        /**
         * «Ва-банк»: сколько банк готов вернуть за «Второй шанс» после
         * неверного ответа (половина сгоревшего). Не null, пока шторка
         * фидбека должна показывать кнопку Rewarded; null в остальных
         * случаях и после использования/закрытия шторки.
         */
        val secondChanceBank: Int? = null,
        /** Звонок другу ещё доступен (один на партию). */
        val phoneFriendAvailable: Boolean = false,
        /** Совет друга (после просмотра рекламы). */
        val phoneFriendAdvice: PhoneFriendAdvice? = null,
        /** Подсказка 50/50 ещё доступна (одна на партию). */
        val hintAvailable: Boolean = false,
        /** Варианты, убранные подсказкой на текущем вопросе (индексы 0..3). */
        val hintHiddenOptions: Set<Int> = emptySet(),
        /** Заморозка времени активна (таймер приостановлен). */
        val isTimeFrozen: Boolean = false
    ) : GameState()

    data class LifeLost(
        val livesRemaining: Int
    ) : GameState()

    data class GameOver(
        val finalScore: Int,
        val correctAnswers: Int,
        val totalQuestions: Int,
        val newAchievements: List<Achievement> = emptyList(),
        val newRank: Rank? = null,
        val scoreDoubled: Boolean = false,
        val canDoubleScore: Boolean = false,
        /** День/ивент можно переиграть ещё раз за рекламу (вторая попытка). */
        val canSecondAttempt: Boolean = false,
        val shouldRequestNotificationPermission: Boolean = false
    ) : GameState()

    data class Countdown(
        val secondsRemaining: Int,  // 3, 2, 1
        val mode: GameMode
    ) : GameState()
}