package com.abvsoft.compare.presentation.screen.game

sealed class GameEvent {
    data class Answer(val optionIndex: Int) : GameEvent()
    object NextQuestion : GameEvent()
    object Restart : GameEvent()
    object ExitToMenu : GameEvent()
    object DismissFeedback : GameEvent()
    object Skip : GameEvent()
    object UseHint : GameEvent()          // Подсказка 50/50: убрать два неверных варианта (после rewarded)
    object Timeout : GameEvent()
    // Новые события для LifeLostSheet
    object AcceptLifeLost : GameEvent()   // «Продолжить» — списать жизнь
    object SaveLifeWithAd : GameEvent()   // «Реклама» — не списывать
    object SkipWithAd : GameEvent()
    object CashOut : GameEvent()          // «Ва-банк»: забрать банк и закончить партию
    object SecondChanceWithAd : GameEvent()  // «Ва-банк»: восстановить половину банка за рекламу
}