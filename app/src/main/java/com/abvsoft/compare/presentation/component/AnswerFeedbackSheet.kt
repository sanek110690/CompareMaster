package com.abvsoft.compare.presentation.component

import android.graphics.BitmapFactory
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.spring
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.ImagePosition
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.domain.score.ScoreCalculator
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.util.Locale

/**
 * Фидбек ответа: белый стикер в шторке. Цветная иконка-штамп
 * (галочка/крест), комбо-плашка, картинка вопроса, объяснение и кнопки.
 */
@Composable
fun AnswerFeedbackSheet(
    question: Question,
    isCorrect: Boolean,
    visible: Boolean,
    onDismiss: () -> Unit,
    streak: Int = 0,
    secondChanceAmount: Int? = null,
    onSecondChance: (() -> Unit)? = null
) {
    val context = LocalContext.current
    val resultColor = if (isCorrect) AppColors.Correct else AppColors.Wrong

    // Загрузка картинки из assets
    var imageBitmap by remember(question.imageUrl, question.imagePosition) {
        mutableStateOf<ImageBitmap?>(null)
    }

    LaunchedEffect(question.imageUrl, question.imagePosition) {
        imageBitmap = null

        if (question.imagePosition == ImagePosition.ANSWER) {
            imageBitmap = question.imageUrl?.let { imagePath ->
                withContext(Dispatchers.IO) {
                    try {
                        context.assets.open(imagePath).use { inputStream ->
                            BitmapFactory.decodeStream(inputStream)?.asImageBitmap()
                        }
                    } catch (_: Exception) {
                        null
                    }
                }
            }
        }
    }

    IosBottomSheetOverlay(
        visible = visible,
        onDismissRequest = onDismiss,
        dismissOnClickOutside = false,  // нельзя закрыть кликом мимо
        dismissOnBackPress = false,     // нельзя закрыть кнопкой "Назад"
        contentScrollable = false       // шторка целиком НЕ скроллится: картинка
        // берёт ровно остаток реального места (weight), скролл — только у объяснения
    ,
        useDialog = true) {
        val iconScale = remember { Animatable(0.5f) }
        LaunchedEffect(visible, isCorrect, question.id) {
            if (!visible) return@LaunchedEffect
            iconScale.snapTo(0.5f)
            iconScale.animateTo(
                targetValue = 1f,
                animationSpec = spring(
                    dampingRatio = Spring.DampingRatioMediumBouncy,
                    stiffness = Spring.StiffnessMedium
                )
            )
        }

        // Ошибка: содержимое шторки коротко вздрагивает. Верный ответ — покой.
        val shakeTrigger = if (!isCorrect && visible) question.id.hashCode() else 0
        val comboStreak = if (isCorrect) streak + 1 else 0

        // Без своего потолка высоты: оверлей с contentScrollable = false отдаёт
        // реальные границы шторки (85% экрана минус его отступы), поэтому
        // weight(1f) у картинки делит именно их, и кнопка «Продолжить»
        // всегда видна целиком.
        AppCard(
            modifier = Modifier
                .fillMaxWidth()
                .shake(shakeTrigger),
            contentPadding = PaddingValues(16.dp)
        ) {
            Column(
                modifier = Modifier.fillMaxWidth(),
                horizontalAlignment = Alignment.CenterHorizontally
            ) {
                // Иконка-штамп результата: кислотный квадрат с чернильной обводкой
                val stampShape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
                Box(
                    modifier = Modifier
                        .size(56.dp)
                        .scale(iconScale.value)
                        .appShadow(stampShape, 3.dp, 3.dp, AppColors.Ink)
                        .border(UiDefaults.BorderWidth, AppColors.Ink, stampShape)
                        .background(resultColor, stampShape),
                    contentAlignment = Alignment.Center
                ) {
                    Icon(
                        painter = painterResource(
                            if (isCorrect) R.drawable.ic_check else R.drawable.ic_cross
                        ),
                        contentDescription = null,
                        tint = AppColors.Ink,
                        modifier = Modifier.size(32.dp)
                    )
                }

                Spacer(modifier = Modifier.height(10.dp))

                // Заголовок
                Text(
                    text = if (isCorrect) {
                        stringResource(R.string.correct_answer)
                    } else {
                        stringResource(R.string.wrong_answer)
                    },
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                // Combo-плашка: видно, сколько серия даёт множителя
                if (isCorrect && comboStreak >= 2) {
                    Spacer(modifier = Modifier.height(10.dp))

                    val comboShape = RoundedCornerShape(10.dp)
                    Row(
                        modifier = Modifier
                            .border(UiDefaults.BorderWidth, AppColors.Ink, comboShape)
                            .background(AppColors.AccentOrange, comboShape)
                            .padding(horizontal = 10.dp, vertical = 5.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.Center
                    ) {
                        Icon(
                            painter = painterResource(R.drawable.ic_combo_flame),
                            contentDescription = null,
                            tint = AppColors.Ink,
                            modifier = Modifier.size(14.dp)
                        )
                        Spacer(modifier = Modifier.width(5.dp))
                        Text(
                            text = String.format(
                                Locale.US,
                                "×%.1f",
                                ScoreCalculator.streakMultiplier(comboStreak)
                            ),
                            fontSize = 12.sp,
                            fontWeight = FontWeight.ExtraBold,
                            fontFamily = Nunito,
                            color = AppColors.Ink
                        )
                        Spacer(modifier = Modifier.width(7.dp))
                        Text(
                            text = stringResource(R.string.combo_streak, comboStreak),
                            fontSize = 11.sp,
                            fontWeight = FontWeight.ExtraBold,
                            fontFamily = Nunito,
                            color = AppColors.Ink.copy(alpha = 0.75f)
                        )
                    }
                }

                Spacer(modifier = Modifier.height(14.dp))

                // Картинка (если есть): на всю ширину и всё ОСТАВШЕЕСЯ место —
                // заголовок, комбо, объяснение и кнопка всегда влезают в шторку,
                // картинка никогда не обрезается об её края.
                imageBitmap?.let { bitmap ->
                    Image(
                        bitmap = bitmap,
                        contentDescription = question.text,
                        modifier = Modifier
                            .fillMaxWidth()
                            .weight(1f)
                            .clip(RoundedCornerShape(12.dp))
                            .border(UiDefaults.BorderWidth, AppColors.Ink, RoundedCornerShape(12.dp)),
                        contentScale = ContentScale.Crop
                    )
                    Spacer(modifier = Modifier.height(14.dp))
                }

                // Объяснение: редкие длинные факты (classic — до 193 символов)
                // скроллятся в своём окне ~5 строк, не выталкивая кнопку из шторки.
                Text(
                    text = question.explanation,
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center,
                    modifier = Modifier
                        .heightIn(max = 120.dp)
                        .verticalScroll(rememberScrollState())
                )

                Spacer(modifier = Modifier.height(20.dp))

                // Кнопка "Продолжить"
                AppButton(
                    text = stringResource(R.string.continue_button),
                    onClick = onDismiss,
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = resultColor,
                    minHeight = 50.dp
                )

                // «Второй шанс» (Ва-банк): Rewarded — вернуть половину сгоревшего
                // банка и продолжить партию. null — кнопки нет (не тот режим
                // или шанс недоступен). Кнопка двухстрочная — заголовок + сумма:
                // длинные банки («продолжить с 25600») не обрезаются на узких
                // экранах, heightIn вместо height даёт кнопке подрасти при
                // увеличенном системном шрифте.
                if (secondChanceAmount != null && onSecondChance != null) {
                    Spacer(modifier = Modifier.height(12.dp))

                    SecondChanceButton(
                        amount = secondChanceAmount,
                        onClick = onSecondChance
                    )
                }
            }
        }
    }
}

/** Двухстрочная кнопка «Второй шанс» (Ва-банк): заголовок + сумма банка. */
@Composable
private fun SecondChanceButton(
    amount: Int,
    onClick: () -> Unit
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    val interactionSource = remember { MutableInteractionSource() }

    Column(
        modifier = Modifier
            .fillMaxWidth()
            .appShadow(shape, UiDefaults.ShadowOffset, UiDefaults.ShadowOffset, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(AppColors.AccentOrange, shape)
            .clickable(
                interactionSource = interactionSource,
                indication = null
            ) { onClick() }
            .padding(horizontal = 16.dp, vertical = 10.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text(
            text = stringResource(R.string.all_in_second_chance_title),
            style = MaterialTheme.typography.titleSmall,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            color = AppColors.Ink
        )
        Text(
            text = stringResource(
                R.string.all_in_second_chance_detail,
                amount
            ),
            fontSize = 11.sp,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.Ink.copy(alpha = 0.75f)
        )
    }
}
