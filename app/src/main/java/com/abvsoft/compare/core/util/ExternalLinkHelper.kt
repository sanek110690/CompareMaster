package com.abvsoft.compare.core.util

import android.content.Context
import android.content.Intent
import androidx.core.net.toUri

fun openExternalUrl(
    context: Context,
    url: String?
) {
    if (url.isNullOrBlank()) return

    val intent = Intent(
        Intent.ACTION_VIEW,
        url.toUri()
    ).apply {
        addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
    }

    try {
        context.startActivity(intent)
    } catch (_: Exception) {
        // На устройстве нет приложения, способного открыть ссылку
    }
}