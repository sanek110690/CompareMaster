package com.abvsoft.compare.domain.model

import com.abvsoft.compare.R

sealed class GameMode(
    val id: String,
    val nameResId: Int,
    val descriptionResId: Int,
    /**
     * Аргумент для строки описания, если она параметризована (%1$d).
     * null — описание без параметров. Так константы механики (например,
     * стартовый бонус «Ва-банка») живут в коде и попадают в текст сами.
     */
    val descriptionArg: Int? = null,
    val defaultQuestions: Int = 10,
    val timePerQuestion: Long? = null, // секунды
    val lives: Int? = null,
    val canSkip: Boolean = false,
    val maxSkips: Int = 0,
    /** Для сезонных ивентов (Новый год, Хэллоуин…) — id из [GameEvent]. */
    val eventId: String? = null
) {

    data object Classic : GameMode(
        id = "classic",
        nameResId = R.string.mode_classic,
        descriptionResId = R.string.mode_classic_desc,
        defaultQuestions = 15
    )

    data object TimeAttack : GameMode(
        id = "time_attack",
        nameResId = R.string.mode_time_attack,
        descriptionResId = R.string.mode_time_attack_desc,
        defaultQuestions = 15,
        timePerQuestion = 15
    )

    /**
     * «Ва-банк»: партия стартует с нулевым банком, первый верный ответ даёт
     * [ALL_IN_FIRST_CORRECT], каждый следующий удваивает банк (25→50→100→…),
     * неверный — обнуляет и завершает партию (после шторки с объяснением).
     * «Забрать» доступно, только когда банк ненулевой. Вопросов бесконечно,
     * таймера нет. Описание режимов берёт [ALL_IN_FIRST_CORRECT] параметром.
     */
    data object AllIn : GameMode(
        id = "all_in",
        nameResId = R.string.mode_all_in,
        descriptionResId = R.string.mode_all_in_desc,
        descriptionArg = ALL_IN_FIRST_CORRECT,
        defaultQuestions = Int.MAX_VALUE
    )

    data object Journey : GameMode(
        id = "journey",
        nameResId = R.string.mode_journey,
        descriptionResId = R.string.mode_journey_desc,
        defaultQuestions = 5
    )

    data object Perfect : GameMode(
        id = "perfect",
        nameResId = R.string.mode_perfect,
        descriptionResId = R.string.mode_perfect_desc,
        defaultQuestions = 20,
        lives = 1,
        canSkip = true,
        maxSkips = 1
    )

    data object Survival : GameMode(
        id = "survival",
        nameResId = R.string.mode_survival,
        descriptionResId = R.string.mode_survival_desc,
        defaultQuestions = Int.MAX_VALUE,
        timePerQuestion = 10,
        lives = 3
    )

    /**
     * Испытание дня: 10 вопросов по зерну от даты — одинаковые у всех игроков.
     * Одна попытка в день, серия дней за подряд. В [allModes] не входит:
     * на экране режимов у него отдельная карточка.
     */
    data object Daily : GameMode(
        id = "daily",
        nameResId = R.string.mode_daily,
        descriptionResId = R.string.mode_daily_desc,
        defaultQuestions = 10
    )

    /**
     * Новогодний ивент: 10 вопросов из праздничного пула (440 уникальных),
     * один раз в день, окно 1 декабря — 13 января. В [allModes] не входит:
     * карточка на главной появляется только в сезон.
     *
     * Механика как у Испытания дня: серия дней подряд, результат в общую
     * статистику. Сид от [com.abvsoft.compare.core.util.holidaySeasonDay].
     */
    data object Holiday : GameMode(
        id = "holiday",
        nameResId = R.string.mode_holiday,
        descriptionResId = R.string.mode_holiday_desc,
        defaultQuestions = 10,
        eventId = "holiday"
    )

    /**
     * Хэллоуин: 10 вопросов из пула questions-halloween-<lang>.json,
     * один раз в день, окно 25–31 октября. В [allModes] не входит:
     * карточка на главной появляется только в сезон.
     *
     * Механика как у Испытания дня и Новогоднего ивента.
     */
    data object Halloween : GameMode(
        id = "halloween",
        nameResId = R.string.mode_halloween,
        descriptionResId = R.string.mode_halloween_desc,
        defaultQuestions = 10,
        eventId = "halloween"
    )

    /**
     * Космическая неделя: 10 вопросов из пула questions-space_week-<lang>.json,
     * один раз в день, окно 1–12 апреля. В [allModes] не входит.
     */
    data object SpaceWeek : GameMode(
        id = "space_week",
        nameResId = R.string.mode_space_week,
        descriptionResId = R.string.mode_space_week_desc,
        defaultQuestions = 10,
        eventId = "space_week"
    )

    /**
     * День всех влюблённых: 10 вопросов из пула questions-valentines-<lang>.json,
     * один раз в день, окно 1–14 февраля. В [allModes] не входит.
     */
    data object Valentines : GameMode(
        id = "valentines",
        nameResId = R.string.mode_valentines,
        descriptionResId = R.string.mode_valentines_desc,
        defaultQuestions = 10,
        eventId = "valentines"
    )

    /**
     * Весна и женщины: 10 вопросов из пула questions-womens_day-<lang>.json,
     * один раз в день, окно 1–8 марта. В [allModes] не входит.
     */
    data object WomensDay : GameMode(
        id = "womens_day",
        nameResId = R.string.mode_womens_day,
        descriptionResId = R.string.mode_womens_day_desc,
        defaultQuestions = 10,
        eventId = "womens_day"
    )

    /**
     * День Победы: 10 вопросов из пула questions-victory_day-<lang>.json,
     * один раз в день, окно 1–9 мая. В [allModes] не входит.
     */
    data object VictoryDay : GameMode(
        id = "victory_day",
        nameResId = R.string.mode_victory_day,
        descriptionResId = R.string.mode_victory_day_desc,
        defaultQuestions = 10,
        eventId = "victory_day"
    )

    /**
     * «Дуэль»: двое за одним устройством (или против бота) отвечают на один
     * и тот же вопрос; первый верный ответ приносит очко, неверный выбивает
     * игрока до конца раунда. Партия до [DUEL_TARGET_SCORE] очков, вопросы
     * бесконечны (подгружаются пачками), таймер вопроса — свой в
     * DuelViewModel (20 сек: четыре варианта читать дольше, чем «правда/ложь»).
     *
     * В [allModes] не входит, и результаты матча НЕ пишутся в общую
     * статистику и ранг: иначе играя сам с собой, можно накачать ачивку
     * «Все режимы опробованы», графики и ранг. У дуэли своя пара экранов
     * и свой ViewModel — как у родителя.
     */
    data object Duel : GameMode(
        id = "duel",
        nameResId = R.string.mode_duel,
        descriptionResId = R.string.mode_duel_desc,
        descriptionArg = DUEL_TARGET_SCORE,
        defaultQuestions = Int.MAX_VALUE
    )

    companion object {
        /** «Ва-банк»: сколько даёт первый верный ответ; далее банк удваивается. */
        const val ALL_IN_FIRST_CORRECT = 25

        /** «Дуэль»: до скольких очков играется матч. */
        const val DUEL_TARGET_SCORE = 7

        fun fromId(id: String): GameMode = when (id) {
            Classic.id -> Classic
            TimeAttack.id -> TimeAttack
            AllIn.id -> AllIn
            Journey.id -> Journey
            Perfect.id -> Perfect
            Survival.id -> Survival
            Daily.id -> Daily
            Duel.id -> Duel
            Holiday.id -> Holiday
            Halloween.id -> Halloween
            SpaceWeek.id -> SpaceWeek
            Valentines.id -> Valentines
            WomensDay.id -> WomensDay
            VictoryDay.id -> VictoryDay
            else -> Classic
        }

        val allModes: List<GameMode> by lazy {
            listOf(Classic, TimeAttack, AllIn, Journey, Perfect, Survival)
        }
    }
}