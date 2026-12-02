package com.abvsoft.compare.presentation.screen.duel

import com.abvsoft.compare.domain.model.Question

/**
 * Состояния матча «Дуэли». Игроки нумеруются: 0 — нижняя половина экрана
 * (player1), 1 — верхняя, повёрнутая на 180° (player2). Против бота второй
 * игрок — приложение: верхнюю половину заменяет панель бота.
 */
sealed class DuelState {

    object Loading : DuelState()

    /**
     * Отсчёт 3-2-1 перед самым первым вопросом — матч ещё не начался.
     */
    data class Countdown(val secondsRemaining: Int) : DuelState()

    /**
     * Идущий раунд: вопрос на экране, гонка тапов.
     *
     * [player1AnsweredWrong]/[player2AnsweredWrong] — флаг промаха в текущем
     * раунде: промахнувшийся «выбывает», его кнопки гаснут, но раунд
     * продолжается, пока второй не ответит верно или не истечёт таймер.
     * [roundResult] — исход разыгранного раунда (флеш результата); пока
     * идёт пауза до следующего вопроса. [questionStartMillis] — точка старта
     * таймера (epoch ms), для отрисовки прогресса в UI.
     */
    data class Active(
        val question: Question,
        val questionNumber: Int,
        val player1Name: String,
        val player2Name: String,
        val player1Score: Int,
        val player2Score: Int,
        /** Против бота: за второго игрока играет приложение. */
        val player2IsBot: Boolean = false,
        val player1AnsweredWrong: Boolean = false,
        val player2AnsweredWrong: Boolean = false,
        val roundResult: RoundResult? = null,
        val questionStartMillis: Long = 0L
    ) : DuelState() {

        /** Текущий счёт игрока [playerIndex] (0 или 1). */
        fun score(playerIndex: Int): Int =
            if (playerIndex == 0) player1Score else player2Score

        /** Промахнулся ли игрок [playerIndex] в текущем раунде. */
        fun hasAnsweredWrong(playerIndex: Int): Boolean =
            if (playerIndex == 0) player1AnsweredWrong else player2AnsweredWrong
    }

    /**
     * Финал матча: [winnerIndex] — 0 или 1. Ничья невозможна по правилам:
     * матч заканчивается первым достижением целевого счёта; если кончились
     * вопросы — ничья засчитывается в пользу первого игрока.
     */
    data class Finished(
        val player1Name: String,
        val player2Name: String,
        val player1Score: Int,
        val player2Score: Int,
        val winnerIndex: Int
    ) : DuelState()
}

/** Исход раунда: очко игроку либо «никому» (оба промахнулись / тайм-аут). */
sealed class RoundResult {
    data class PlayerPoint(val playerIndex: Int) : RoundResult()
    object NoPoint : RoundResult()
}
