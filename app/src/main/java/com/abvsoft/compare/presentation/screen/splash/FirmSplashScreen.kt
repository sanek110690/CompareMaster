package com.abvsoft.compare.presentation.screen.splash

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.unit.dp
import com.abvsoft.compare.R
import androidx.compose.ui.res.colorResource
import kotlinx.coroutines.delay

@Composable
fun FirmSplashScreen(
    onComplete: () -> Unit
) {
    LaunchedEffect(Unit) {
        delay(2500)
        onComplete()
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(colorResource(R.color.splash_logo_background)),
        contentAlignment = Alignment.Center
    ) {
        Image(
            painter = painterResource(R.drawable.ic_logo_firm),
            contentDescription = "Firm Logo",
            modifier = Modifier
                .fillMaxSize()
                .padding(32.dp)
        )
    }
}