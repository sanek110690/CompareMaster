package com.abvsoft.compare.core.navigation

import kotlinx.serialization.Serializable

@Serializable
sealed class Screen {

    /** Корневой таб «Главная» — нижняя панель навигации. */
    @Serializable
    data object Home : Screen()

    @Serializable
    data object ModeSelection : Screen()

    @Serializable
    data class Game(
        val modeId: String = "classic",
        /** Бонусная (вторая) попытка дня/ивента, открытая за рекламу. */
        val secondAttempt: Boolean = false
    ) : Screen()

    @Serializable
    data object Statistics : Screen()

    @Serializable
    data object Settings : Screen()

    @Serializable
    data object Journey : Screen()

    /** Колесо фортуны: одна прокрутка в день. */
    @Serializable
    data object Wheel : Screen()

    /** Настройка «Дуэли»: вариант (вдвоём / против бота), имена, сложность бота. */
    @Serializable
    data object DuelSetup : Screen()

    /**
     * Матч «Дуэли». Имена едут аргументами маршрута (пустые заменяются
     * дефолтными в ViewModel). [botDifficulty]: 0 — вдвоём за одним экраном,
     * 1..3 — против бота соответствующей сложности (см. DuelBot).
     */
    @Serializable
    data class Duel(
        val player1: String = "",
        val player2: String = "",
        val botDifficulty: Int = 0
    ) : Screen()

    @Serializable
    data object Achievements : Screen()

    /**
     * Коллекция карточек — витрина сезонных ивентов: карточка открывается,
     * когда ачивка ивента получена (ивент пройден полностью).
     */
    @Serializable
    data object Collection : Screen()
}