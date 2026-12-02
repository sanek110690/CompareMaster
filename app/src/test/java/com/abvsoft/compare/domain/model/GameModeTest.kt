package com.abvsoft.compare.domain.model

import junit.framework.TestCase.assertEquals
import org.junit.Test

class GameModeTest {

    @Test
    fun `fromId returns correct game mode`() {
        assertEquals(GameMode.Classic, GameMode.fromId("classic"))
        assertEquals(GameMode.TimeAttack, GameMode.fromId("time_attack"))
        assertEquals(GameMode.AllIn, GameMode.fromId("all_in"))
        assertEquals(GameMode.Journey, GameMode.fromId("journey"))
        assertEquals(GameMode.Perfect, GameMode.fromId("perfect"))
        assertEquals(GameMode.Survival, GameMode.fromId("survival"))
        assertEquals(GameMode.Daily, GameMode.fromId("daily"))
        assertEquals(GameMode.Duel, GameMode.fromId("duel"))
    }

    @Test
    fun `binary true-or-false modes are gone in the quiz`() {
        // Режимы, механически завязанные на «правда/ложь», в квизе удалены.
        // «Дуэль» при этом жива: она переезхала на формат с 4 вариантами.
        assertEquals(GameMode.Classic, GameMode.fromId("pick_truth"))
        assertEquals(GameMode.Classic, GameMode.fromId("duel_old_true_or_false"))
    }

    @Test
    fun `memory mode is gone in the quiz`() {
        // «Наизусть» удалён; старый id на всякий случай падает в Classic.
        assertEquals(GameMode.Classic, GameMode.fromId("memory"))
    }

    @Test
    fun `daily challenge is not part of regular modes list`() {
        // У Испытания дня своя карточка на экране режимов — в общем списке его быть не должно.
        assertEquals(false, GameMode.allModes.contains(GameMode.Daily))
        assertEquals(6, GameMode.allModes.size)
    }

    @Test
    fun `duel is not part of regular modes list`() {
        // У Дуэли своя пара экранов и свой ViewModel, результаты матча
        // не пишутся в статистику — значит, в общем списке режимов ей не место
        // (иначе ломались бы ачивка «Все режимы опробованы» и графики).
        assertEquals(false, GameMode.allModes.contains(GameMode.Duel))
        assertEquals(GameMode.DUEL_TARGET_SCORE, GameMode.Duel.descriptionArg)
        assertEquals(7, GameMode.DUEL_TARGET_SCORE)
        assertEquals(Int.MAX_VALUE, GameMode.Duel.defaultQuestions)
        assertEquals(null, GameMode.Duel.timePerQuestion)
    }

    @Test
    fun `all in mode has correct configuration`() {
        // Бесконечный пул (подгрузка пачками), без таймера, жизней и скипов.
        assertEquals(Int.MAX_VALUE, GameMode.AllIn.defaultQuestions)
        assertEquals(null, GameMode.AllIn.timePerQuestion)
        assertEquals(null, GameMode.AllIn.lives)
        assertEquals(false, GameMode.AllIn.canSkip)
        assertEquals(0, GameMode.AllIn.maxSkips)
    }

    @Test
    fun `all in mode description takes the first-correct bonus as argument`() {
        // Описание режима параметризовано (%1$d): в карточку режима сама
        // подставляется константа механики из GameMode.
        assertEquals(GameMode.ALL_IN_FIRST_CORRECT, GameMode.AllIn.descriptionArg)
        assertEquals(25, GameMode.ALL_IN_FIRST_CORRECT)
        // У остальных режимов описания без параметров.
        assertEquals(null, GameMode.Classic.descriptionArg)
        assertEquals(null, GameMode.Survival.descriptionArg)
    }

    @Test
    fun `daily challenge has correct configuration`() {
        assertEquals(10, GameMode.Daily.defaultQuestions)
        assertEquals(null, GameMode.Daily.timePerQuestion)
        assertEquals(null, GameMode.Daily.lives)
        assertEquals(false, GameMode.Daily.canSkip)
        assertEquals(0, GameMode.Daily.maxSkips)
    }

    @Test
    fun `all game modes have correct configuration`() {
        assertEquals(15, GameMode.Classic.defaultQuestions)
        assertEquals(null, GameMode.Classic.timePerQuestion)
        assertEquals(null, GameMode.Classic.lives)
        assertEquals(false, GameMode.Classic.canSkip)
        assertEquals(0, GameMode.Classic.maxSkips)

        assertEquals(15, GameMode.TimeAttack.defaultQuestions)
        assertEquals(15L, GameMode.TimeAttack.timePerQuestion)
        assertEquals(null, GameMode.TimeAttack.lives)

        assertEquals(5, GameMode.Journey.defaultQuestions)
        assertEquals(null, GameMode.Journey.timePerQuestion)

        assertEquals(20, GameMode.Perfect.defaultQuestions)
        assertEquals(null, GameMode.Perfect.timePerQuestion)
        assertEquals(1, GameMode.Perfect.lives)
        assertEquals(true, GameMode.Perfect.canSkip)
        assertEquals(1, GameMode.Perfect.maxSkips)

        assertEquals(Int.MAX_VALUE, GameMode.Survival.defaultQuestions)
        assertEquals(10L, GameMode.Survival.timePerQuestion)
        assertEquals(3, GameMode.Survival.lives)
        assertEquals(false, GameMode.Survival.canSkip)
        assertEquals(0, GameMode.Survival.maxSkips)
    }
}