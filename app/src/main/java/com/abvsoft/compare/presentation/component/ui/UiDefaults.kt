package com.abvsoft.compare.presentation.component.ui

import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Outline
import androidx.compose.ui.graphics.Paint
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.drawscope.translate
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.res.booleanResource
import androidx.compose.ui.res.dimensionResource
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.R

/** Базовые размеры приложения: обводки, офсет-тени, радиусы.
 *  Значения читаются из ресурсов, поэтому flavor может переопределить
 *  дизайн-язык целиком (см. animals: ui_soft_design = true — «мягкий»
 *  экспериментальный профиль без обводок и плоских теней). */
object UiDefaults {

    /** Толщина чернильной обводки. */
    val BorderWidth: Dp
        @Composable get() = dimensionResource(R.dimen.ui_border_width)

    /** Офсет плоской тени (сдвиг вправо-вниз). */
    val ShadowOffset: Dp
        @Composable get() = dimensionResource(R.dimen.ui_shadow_offset)

    /** Радиус карточек. */
    val CornerRadius: Dp
        @Composable get() = dimensionResource(R.dimen.ui_corner_radius)

    /** Радиус кнопок и мелких элементов. */
    val SmallCornerRadius: Dp
        @Composable get() = dimensionResource(R.dimen.ui_corner_radius_small)

    /** Мягкий дизайн-профиль: размытые тени, лёгкое scale-нажатие, без обводок. */
    val SoftDesign: Boolean
        @Composable get() = booleanResource(R.bool.ui_soft_design)
}

/**
 * Тень приложения.
 * Классика (нео-брутализм): плоская офсет-тень — сплошной силуэт той же формы,
 * сдвинутый вправо-вниз, рисуется за контентом без размытия. Рисование идёт
 * за пределами границ — контейнер не должен клипаться.
 * Мягкий профиль: силуэт рисуется с размытием и лёгким смещением вниз —
 * обычная «бумажная» тень; offset-параметры игнорируются.
 */
@Composable
fun Modifier.appShadow(
    shape: Shape,
    offsetX: Dp,
    offsetY: Dp,
    color: Color
): Modifier =
    if (UiDefaults.SoftDesign) {
        softShadowBehind(shape, color)
    } else {
        drawBehind {
            if (color == Color.Transparent) return@drawBehind
            val outline = shape.createOutline(size, layoutDirection, this)
            translate(offsetX.toPx(), offsetY.toPx()) {
                when (outline) {
                    is Outline.Rectangle -> drawRect(color, topLeft = outline.rect.topLeft, size = outline.rect.size)
                    is Outline.Rounded -> drawPath(Path().apply { addRoundRect(outline.roundRect) }, color)
                    is Outline.Generic -> drawPath(outline.path, color)
                }
            }
        }
    }

/** Мягкая размытая тень под формой (профиль animals). */
private fun Modifier.softShadowBehind(shape: Shape, color: Color): Modifier = drawBehind {
    if (color == Color.Transparent) return@drawBehind
    drawIntoCanvas { canvas ->
        val paint = Paint()
        paint.asFrameworkPaint().apply {
            isAntiAlias = true
            this.color = color.copy(alpha = 0.22f).toArgb()
            maskFilter = android.graphics.BlurMaskFilter(14f, android.graphics.BlurMaskFilter.Blur.NORMAL)
        }
        val outline = shape.createOutline(size, layoutDirection, this)
        val path = Path()
        when (outline) {
            is Outline.Rectangle -> path.addRect(outline.rect)
            is Outline.Rounded -> path.addRoundRect(outline.roundRect)
            is Outline.Generic -> path.addPath(outline.path)
        }
        val dy = 4.dp.toPx()
        canvas.save()
        canvas.translate(0f, dy)
        canvas.drawPath(path, paint)
        canvas.restore()
    }
}

/**
 * Реакция на нажатие: в классике карточка «вдавливается» в офсет-тень
 * (это делает offset на месте вызова), в мягком профиле — слегка
 * уменьшается в масштабе.
 */
@Composable
fun Modifier.appPressScale(pressFraction: Float): Modifier =
    if (UiDefaults.SoftDesign) {
        graphicsLayer {
            val scale = 1f - pressFraction * 0.04f
            scaleX = scale
            scaleY = scale
        }
    } else {
        this
    }
