package com.abvsoft.compare.presentation.component

import android.app.Dialog
import android.view.WindowManager
import androidx.activity.compose.BackHandler
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * iOS-style bottom sheet как overlay прямо в дереве Compose.
 *
 * В отличие от Dialog:
 *  - не создаёт отдельное Window → системная навигация не появляется и не мигает;
 *  - работает одинаково на всех прошивках;
 *  - легко переносится на KMP (не зависит от android Dialog).
 *
 * ВАЖНО: размещать в КОРНЕВОМ Box экрана, ПОСЛЕ основного контента,
 * иначе он не перекроет весь экран.
 *
 * @param visible показывать ли оверлей
 * @param onDismissRequest закрытие (клик мимо / кнопка Назад)
 * @param dismissOnClickOutside закрывать ли по клику мимо
 * @param dismissOnBackPress обрабатывать ли системную кнопку Назад
 * @param useDialog когда true — рендерится через Dialog (системный диалог),
 *   затемняет весь экран включая статус-бар. По умолчанию false — лёгкий
 *   in-compose overlay без создания отдельного Window.
 * @param contentScrollable скроллить ли контент целиком, если он выше шторки.
 *   true (по умолчанию) — длинный контент скроллится внутри шторки.
 *   false — контент измеряется в реальных границах шторки (тогда внутри
 *   работает weight), переполнением управляет сам контент.
 * @param content содержимое шторки
 */
@Composable
fun IosBottomSheetOverlay(
    visible: Boolean,
    onDismissRequest: () -> Unit,
    dismissOnClickOutside: Boolean = true,
    dismissOnBackPress: Boolean = true,
    useDialog: Boolean = false,
    contentScrollable: Boolean = true,
    content: @Composable () -> Unit
) {
    if (visible && dismissOnBackPress) {
        BackHandler { onDismissRequest() }
    }

    // Шторка не выше 85% экрана: иначе длинный контент уезжает за верхнюю
    // границу и сжимает последних детей Column (кнопки становятся крошечными).
    val maxSheetHeight = LocalConfiguration.current.screenHeightDp.dp * 0.85f
    val inkColor = AppColors.Ink
    val softDesign = UiDefaults.SoftDesign

    if (useDialog) {
        // Системный Dialog — затемняет весь экран, включая статус-бар.
        if (visible) {
            Dialog(
                onDismissRequest = onDismissRequest,
                properties = DialogProperties(usePlatformDefaultWidth = false)
            ) {
                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .background(AppColors.Ink.copy(alpha = 0.5f))
                        .clickable(
                            interactionSource = remember { MutableInteractionSource() },
                            indication = null,
                            enabled = dismissOnClickOutside
                        ) { onDismissRequest() },
                    contentAlignment = Alignment.BottomCenter
                ) {
                    ScaffoldSheetCard(
                        maxSheetHeight = maxSheetHeight,
                        inkColor = inkColor,
                        softDesign = softDesign,
                        contentScrollable = contentScrollable,
                        content = content
                    )
                }
            }
        }
    } else {
        AnimatedVisibility(
            visible = visible,
            enter = fadeIn(tween(200)) + slideInVertically(
                initialOffsetY = { it },
                animationSpec = tween(300)
            ),
            exit = fadeOut(tween(150)) + slideOutVertically(
                targetOffsetY = { it },
                animationSpec = tween(200)
            )
        ) {
            Box(
                modifier = Modifier
                    .fillMaxSize()
                    .background(AppColors.Ink.copy(alpha = 0.5f))
                    .clickable(
                        interactionSource = remember { MutableInteractionSource() },
                        indication = null,
                        enabled = dismissOnClickOutside
                    ) { onDismissRequest() },
                contentAlignment = Alignment.BottomCenter
            ) {
                ScaffoldSheetCard(
                    maxSheetHeight = maxSheetHeight,
                    inkColor = inkColor,
                    softDesign = softDesign,
                    contentScrollable = contentScrollable,
                    content = content
                )
            }
        }
    }
}

@Composable
private fun ScaffoldSheetCard(
    maxSheetHeight: androidx.compose.ui.unit.Dp,
    inkColor: Color,
    softDesign: Boolean,
    contentScrollable: Boolean,
    content: @Composable () -> Unit
) {
    Card(
        modifier = Modifier
            .fillMaxWidth()
            .padding(horizontal = 20.dp)
            .padding(bottom = 32.dp)
            .heightIn(max = maxSheetHeight)
            // тень: классика — плоская офсет-тень вверх-вправо (у шторки
            // снизу нет места), мягкий профиль — размытая (appShadow)
            .appShadow(
                shape = RoundedCornerShape(24.dp),
                offsetX = UiDefaults.ShadowOffset,
                offsetY = -UiDefaults.ShadowOffset,
                color = inkColor
            )
            // поглощаем клики внутри карточки, чтобы не закрывать по клику снаружи
            .clickable(
                interactionSource = remember { MutableInteractionSource() },
                indication = null,
                enabled = false
            ) { },
        colors = CardDefaults.cardColors(containerColor = AppColors.Card),
        border = if (softDesign) null else BorderStroke(UiDefaults.BorderWidth, inkColor),
        shape = RoundedCornerShape(24.dp),
        elevation = CardDefaults.cardElevation(defaultElevation = 0.dp)
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .then(
                    if (contentScrollable) {
                        Modifier.verticalScroll(rememberScrollState())
                    } else {
                        Modifier
                    }
                )
                .padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            content()
        }
    }
}