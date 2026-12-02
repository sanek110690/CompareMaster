package com.abvsoft.compare.presentation.component.ui

import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.abvsoft.compare.core.theme.*

data class AppTabItem(
    @param:DrawableRes val iconRes: Int,
    val label: String
)

/**
 * Нижняя панель в стиле цирка:
 * тёмный зал, золотая арена, огоньки подсветки.
 */
@Composable
fun AppTabBar(
    items: List<AppTabItem>,
    selectedIndex: Int,
    onSelect: (Int) -> Unit,
    modifier: Modifier = Modifier,
    playClickSound: () -> Unit = {}
) {
    Column(modifier = modifier.fillMaxWidth()) {
        // Золотая линия арены
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .height(3.dp)
                .background(GoldCircus)
        )

        Row(
            modifier = Modifier
                .fillMaxWidth()
                .background(TentSide)
                .height(68.dp)
                .padding(horizontal = 8.dp, vertical = 6.dp),
            verticalAlignment = Alignment.CenterVertically
        ) {
            items.forEachIndexed { index, item ->
                TabCell(
                    item = item,
                    selected = index == selectedIndex,
                    onClick = {
                        playClickSound()
                        onSelect(index)
                    },
                    modifier = Modifier.weight(1f)
                )
            }
        }
    }
}

@Composable
private fun TabCell(
    item: AppTabItem,
    selected: Boolean,
    onClick: () -> Unit,
    modifier: Modifier = Modifier
) {
    val shape = RoundedCornerShape(8.dp)
    val interactionSource = remember { MutableInteractionSource() }

    val bgColor = if (selected) CurtainRed else Color.Transparent
    val iconColor = if (selected) TextLight else TextMutedCircus
    val textColor = if (selected) TextLight else TextMutedCircus

    Column(
        modifier = modifier
            .fillMaxHeight()
            .clip(shape)
            .then(
                if (selected) {
                    Modifier
                        .shadow(4.dp, shape)
                        .background(bgColor, shape)
                        .padding(horizontal = 8.dp)
                } else {
                    Modifier
                }
            )
            .clickable(
                interactionSource = interactionSource,
                indication = null
            ) { onClick() }
            .padding(vertical = 4.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Icon(
            painter = painterResource(item.iconRes),
            contentDescription = item.label,
            tint = iconColor,
            modifier = Modifier.size(22.dp)
        )
        Spacer(Modifier.height(2.dp))
        Text(
            text = item.label,
            fontWeight = FontWeight.Bold,
            fontSize = 10.sp,
            color = textColor,
            maxLines = 1
        )
    }
}