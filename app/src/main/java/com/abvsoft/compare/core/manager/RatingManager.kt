package com.abvsoft.compare.core.manager

import android.content.Context
import android.content.Intent
import androidx.core.content.edit
import androidx.core.net.toUri
import dagger.hilt.android.qualifiers.ApplicationContext
import javax.inject.Inject
import javax.inject.Singleton
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.asSharedFlow

@Singleton
class RatingManager @Inject constructor(
    @param:ApplicationContext private val context: Context
) {

    private val prefs = context.getSharedPreferences(
        PREFS_NAME,
        Context.MODE_PRIVATE
    )

    private val _showRatingDialog = MutableSharedFlow<Unit>(
        extraBufferCapacity = 1
    )

    val showRatingDialog: SharedFlow<Unit> =
        _showRatingDialog.asSharedFlow()

    fun incrementGamesPlayed() {
        val currentGames = prefs.getInt(KEY_GAMES_PLAYED, 0) + 1

        prefs.edit {
            putInt(KEY_GAMES_PLAYED, currentGames)
        }

        if (shouldShowRatingDialog(currentGames)) {
            _showRatingDialog.tryEmit(Unit)
        }
    }

    private fun shouldShowRatingDialog(gamesPlayed: Int): Boolean {
        if (prefs.getBoolean(KEY_NEVER_SHOW, false)) {
            return false
        }

        if (prefs.getBoolean(KEY_RATED, false)) {
            return false
        }

        return showAfter.contains(gamesPlayed)
    }

    fun onRated() {
        prefs.edit {
            putBoolean(KEY_RATED, true)
        }
    }

    fun onNeverShow() {
        prefs.edit {
            putBoolean(KEY_NEVER_SHOW, true)
        }
    }

    fun openGooglePlay() {
        val packageName = context.packageName

        try {
            context.startActivity(
                Intent(
                    Intent.ACTION_VIEW,
                    "market://details?id=$packageName".toUri()
                ).apply {
                    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                }
            )
        } catch (_: Exception) {
            context.startActivity(
                Intent(
                    Intent.ACTION_VIEW,
                    "https://play.google.com/store/apps/details?id=$packageName"
                        .toUri()
                ).apply {
                    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                }
            )
        }
    }

    companion object {
        private const val PREFS_NAME = "rating_prefs"

        private const val KEY_GAMES_PLAYED = "games_played"
        private const val KEY_NEVER_SHOW = "never_show"
        private const val KEY_RATED = "rated"

        private val showAfter = listOf(
            3,
            8,
            15,
            25,
            40,
            60,
            100
        )
    }
}