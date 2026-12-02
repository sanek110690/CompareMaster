package com.abvsoft.compare.presentation.component

import androidx.annotation.DrawableRes
import androidx.compose.runtime.Composable
import androidx.compose.runtime.Immutable
import androidx.compose.ui.graphics.Color
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.domain.model.GameMode

/**
 * Визуальные характеристики режима: цвет + drawable иконка.
 * Используется везде, где нужно показать иконку режима (выбор режима, статистика,
 * достижения, результаты). Цвета — кислотная палитра приложения.
 *
 * @param color      кислотная заливка иконки-стикера
 * @param textColor  цвет иконки/подписи на заливке (чернила; резолвится в [getModeVisuals])
 */
@Immutable
data class ModeVisuals(
    val color: Color,
    @param:DrawableRes val iconResId: Int,
    val textColor: Color
) {
    /** Подложка иконки-стикера — сама кислотная заливка (квадрат с чернильной обводкой). */
    val background: Color get() = color
}

@Composable
fun getModeVisuals(modeId: String): ModeVisuals {
    val ink = AppColors.Ink
    return when (modeId) {
        GameMode.Classic.id -> ModeVisuals(AppColors.ModeClassic, R.drawable.ic_mode_classic, ink)
        GameMode.TimeAttack.id -> ModeVisuals(AppColors.ModeTime, R.drawable.ic_mode_time, ink)
        GameMode.AllIn.id -> ModeVisuals(AppColors.ModeAllIn, R.drawable.ic_mode_all_in, ink)
        GameMode.Survival.id -> ModeVisuals(AppColors.ModeSurvival, R.drawable.ic_mode_survival, ink)
        GameMode.Perfect.id -> ModeVisuals(AppColors.ModePerfect, R.drawable.ic_mode_perfect, ink)
        GameMode.Journey.id -> ModeVisuals(AppColors.ModeJourney, R.drawable.ic_mode_journey, ink)
        GameMode.Duel.id -> ModeVisuals(AppColors.ModeDuel, R.drawable.ic_mode_duel, ink)
        else -> ModeVisuals(AppColors.ModeClassic, R.drawable.ic_mode_classic, ink)
    }
}
