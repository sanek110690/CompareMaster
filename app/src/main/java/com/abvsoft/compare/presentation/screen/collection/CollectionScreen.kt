package com.abvsoft.compare.presentation.screen.collection

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.res.colorResource
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.CollectionCardData
import com.abvsoft.compare.presentation.component.IosBottomSheetOverlay
import com.abvsoft.compare.presentation.component.ui.AppBackButton
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * Коллекция карточек — витрина сезонных ивентов. Сетка 2×N: собранные
 * карточки (ивент пройден полностью) — цветные стикеры, несобранные —
 * тусклый силуэт «Вопрос»; вход — иконка в шапке «Достижений».
 */
@Composable
fun CollectionScreen(
    onBackPressed: () -> Unit,
    viewModel: CollectionViewModel = hiltViewModel()
) {
    val state by viewModel.state.collectAsStateWithLifecycle()
    var selectedCard by remember { mutableStateOf<CollectionCardData?>(null) }

    // Перезагрузка при каждом появлении экрана.
    val lifecycleOwner = LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_RESUME) {
                viewModel.loadCollection()
            }
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose { lifecycleOwner.lifecycle.removeObserver(observer) }
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        when (val currentState = state) {
            is CollectionState.Loading -> Unit

            is CollectionState.Content -> {
                Column(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(horizontal = 20.dp)
                ) {
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(top = 24.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        com.abvsoft.compare.presentation.component.ui.AppBackButton(
                            onClick = onBackPressed
                        )

                        Spacer(modifier = Modifier.width(12.dp))

                        Text(
                            text = stringResource(R.string.collection_title),
                            style = MaterialTheme.typography.headlineLarge,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.ExtraBold,
                            color = AppColors.Ink,
                            modifier = Modifier.weight(1f)
                        )
                    }

                    Spacer(modifier = Modifier.height(8.dp))

                    Text(
                        text = stringResource(
                            R.string.collection_subtitle,
                            currentState.collectedCount
                        ),
                        style = MaterialTheme.typography.bodyMedium,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.Bold,
                        color = AppColors.InkSoft,
                        modifier = Modifier.padding(bottom = 16.dp)
                    )

                    LazyColumn(
                        modifier = Modifier.weight(1f),
                        contentPadding = PaddingValues(bottom = 24.dp),
                        verticalArrangement = Arrangement.spacedBy(12.dp)
                    ) {
                        items(currentState.cards.chunked(2)) { rowCards ->
                            Row(
                                modifier = Modifier.fillMaxWidth(),
                                horizontalArrangement = Arrangement.spacedBy(12.dp)
                            ) {
                                rowCards.forEach { card ->
                                    CollectionCard(
                                        card = card,
                                        onClick = {
                                            viewModel.playClickSound()
                                            selectedCard = card
                                        },
                                        modifier = Modifier.weight(1f)
                                    )
                                }
                                if (rowCards.size == 1) {
                                    Spacer(modifier = Modifier.weight(1f))
                                }
                            }
                        }
                    }
                }
            }
        }

        // Шторка деталей карточки
        selectedCard?.let { card ->
            IosBottomSheetOverlay(
                visible = true,
                onDismissRequest = {
                    viewModel.playClickSound()
                    selectedCard = null
                },
                useDialog = true
            ) {
                CollectionCardDetail(
                    card = card,
                    onClose = {
                        viewModel.playClickSound()
                        selectedCard = null
                    }
                )
            }
        }
    }
}

/** Детали карточки коллекции — шторка с крупным артом и описанием. */
@Composable
private fun CollectionCardDetail(
    card: CollectionCardData,
    onClose: () -> Unit
) {
    val accentColor = colorResource(card.accentColorRes)
    val shape = RoundedCornerShape(UiDefaults.CornerRadius)

    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(20.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            // Крупная иконка ивента в цветном стикере
            Box(
                modifier = Modifier
                    .size(120.dp)
                    .appShadow(shape, 3.dp, 3.dp, AppColors.Ink)
                    .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
                    .background(accentColor, shape),
                contentAlignment = Alignment.Center
            ) {
                Icon(
                    painter = painterResource(card.iconRes),
                    contentDescription = null,
                    tint = AppColors.Ink,
                    modifier = Modifier.size(64.dp)
                )
            }

            Spacer(modifier = Modifier.height(16.dp))

            // Название ивента
            Text(
                text = stringResource(card.titleRes),
                style = MaterialTheme.typography.headlineSmall,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(8.dp))

            // Описание
            Text(
                text = stringResource(card.descriptionRes),
                style = MaterialTheme.typography.bodyMedium,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = AppColors.InkSoft,
                textAlign = TextAlign.Center
            )

            Spacer(modifier = Modifier.height(12.dp))

            // Бейдж статуса
            if (card.unlocked) {
                com.abvsoft.compare.presentation.component.ui.AppBadge(
                    text = stringResource(R.string.collection_collected),
                    backgroundColor = AppColors.Correct
                )
            } else {
                com.abvsoft.compare.presentation.component.ui.AppBadge(
                    text = stringResource(R.string.collection_locked_hint),
                    backgroundColor = AppColors.PaperDark
                )
            }

            Spacer(modifier = Modifier.height(20.dp))

            AppButton(
                text = stringResource(R.string.close),
                onClick = onClose,
                modifier = Modifier.fillMaxWidth(),
                backgroundColor = AppColors.AccentYellow
            )
        }
    }
}

/** Карточка ивента в витрине: тап → шторка с деталями. */
@Composable
private fun CollectionCard(
    card: CollectionCardData,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val shape = RoundedCornerShape(UiDefaults.CornerRadius)
    val accentColor = colorResource(card.accentColorRes)

    AppCard(
        modifier = modifier,
        onClick = onClick,
    ) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .heightIn(min = 150.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.SpaceBetween
        ) {
            // Стикер с иконкой: цветной для собранных, тусклый для закрытых.
            EventIconBox(
                iconRes = card.iconRes,
                accentColor = accentColor,
                unlocked = card.unlocked,
                size = 72.dp,
                iconSize = 40.dp
            )

            Spacer(modifier = Modifier.height(10.dp))

            Text(
                text = if (card.unlocked) {
                    stringResource(card.titleRes)
                } else {
                    stringResource(R.string.collection_locked_title)
                },
                style = MaterialTheme.typography.titleSmall,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = if (card.unlocked) AppColors.Ink else AppColors.InkFaint,
                textAlign = TextAlign.Center,
                maxLines = 2
            )

            Spacer(modifier = Modifier.height(4.dp))

            Text(
                text = if (card.unlocked) {
                    stringResource(card.descriptionRes)
                } else {
                    stringResource(R.string.collection_locked_hint)
                },
                style = MaterialTheme.typography.labelSmall,
                fontFamily = Nunito,
                fontWeight = FontWeight.Bold,
                color = if (card.unlocked) AppColors.InkSoft else AppColors.InkFaint,
                textAlign = TextAlign.Center,
                maxLines = 3
            )

            Spacer(modifier = Modifier.height(8.dp))

            if (card.unlocked) {
                Text(
                    text = "✓ ${stringResource(R.string.collection_collected)}",
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Correct
                )
            }
        }
    }
}

/** Квадрат-стикер с иконкой ивента: цветная заливка или серый силуэт. */
@Composable
private fun EventIconBox(
    @androidx.annotation.DrawableRes iconRes: Int,
    accentColor: androidx.compose.ui.graphics.Color,
    unlocked: Boolean,
    size: Dp,
    iconSize: Dp
) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    Box(
        modifier = Modifier
            .size(size)
            .appShadow(shape, 2.dp, 2.dp, if (unlocked) AppColors.Ink else AppColors.InkFaint)
            .then(
                if (unlocked) {
                    Modifier
                        .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
                        .background(accentColor, shape)
                } else {
                    Modifier
                        .border(1.dp, AppColors.InkFaint.copy(alpha = 0.5f), shape)
                        .background(AppColors.PaperDark, shape)
                }
            )
            .clip(shape),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = if (unlocked) AppColors.Ink else AppColors.InkFaint,
            modifier = Modifier.size(iconSize)
        )
    }
}
