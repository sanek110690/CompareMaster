package com.abvsoft.compare.presentation.component

import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.StartOffset
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.size
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.TransformOrigin
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.R

/**
 * Логотип издания: знак вопроса с «живым» акцентом (точка / подушка лапки /
 * звезда искрится, весь знак дышит). Два вектора из flavor'а: `logo_home`
 * (знак) и `logo_home_accent` (акцентная деталь в родных координатах общей
 * 108-сетки). Анимация — в Compose, не в ассете (AnimatedVectorDrawable
 * капризен и не масштабируется по частям): весь знак «дышит» (+4.5%),
 * акцент искрит (+22%) с отставанием по фазе — два бесконечных перехода
 * одного `rememberInfiniteTransition`. Точка масштабирования акцента —
 * float-ресурсы flavor'а `logo_accent_origin_*`.
 *
 * Используется на главном экране и в онбординге первого запуска
 * (без акцентного слоя знак «висит без точки» — см. animals).
 */
@Composable
fun BrandLogo(
    size: Dp = 120.dp,
    modifier: Modifier = Modifier
) {
    val transition = rememberInfiniteTransition(label = "brand_logo")

    // Дыхание всего знака: медленный, мягкий пульс.
    val breathe by transition.animateFloat(
        initialValue = 0.97f,
        targetValue = 1.1f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 1200, easing = FastOutSlowInEasing),
            repeatMode = RepeatMode.Reverse
        ),
        label = "breathe"
    )

    // Акцент (сердцевина точки / подушка лапки / звезда) — быстрее и ярче,
    // с полфазы отставания, чтобы движение не выглядело механическим.
    // Точка масштабирования — из ресурсов flavor'а (центр детали в долях
    // 108-сетки): деталь искрится «на месте», без смещения.
    val context = LocalContext.current
    val accentOrigin = TransformOrigin(
        // Ресурсы объявлены <item format="float" type="dimen"> — это TYPE_FLOAT,
        // поэтому читаются getFloat(); getDimension() на них крэшится
        // Resources$NotFoundException ("type #0x4 is not valid").
        pivotFractionX = context.resources.getFloat(R.dimen.logo_accent_origin_x),
        pivotFractionY = context.resources.getFloat(R.dimen.logo_accent_origin_y),
    )
    val twinkle by transition.animateFloat(
        initialValue = 1f,
        targetValue = 1.3f,
        animationSpec = infiniteRepeatable(
            animation = tween(durationMillis = 750, easing = FastOutSlowInEasing),
            repeatMode = RepeatMode.Reverse,
            initialStartOffset = StartOffset(300)
        ),
        label = "twinkle"
    )

    Box(
        modifier = modifier.size(size),
        contentAlignment = Alignment.Center
    ) {
        Box(
            modifier = Modifier
                .fillMaxSize()
                .graphicsLayer {
                    scaleX = breathe
                    scaleY = breathe
                }
        ) {
            Image(
                painter = painterResource(R.drawable.logo_home),
                contentDescription = null,
                contentScale = ContentScale.Fit,
                modifier = Modifier.fillMaxSize()
            )
            // Акцентный слой масштабируется вокруг ресурсной точки
            // (центра детали) — искрится «на месте», без смещения.
            Image(
                painter = painterResource(R.drawable.logo_home_accent),
                contentDescription = null,
                contentScale = ContentScale.Fit,
                modifier = Modifier
                    .fillMaxSize()
                    .graphicsLayer {
                        scaleX = twinkle
                        scaleY = twinkle
                        transformOrigin = accentOrigin
                    }
            )
        }
    }
}
