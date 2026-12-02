package com.abvsoft.compare.presentation.screen.main

import android.content.Context
import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.Surface
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.core.splashscreen.SplashScreen.Companion.installSplashScreen
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
import androidx.lifecycle.lifecycleScope
import androidx.navigation.compose.rememberNavController
import com.abvsoft.compare.core.ads.AdsConsentManager
import com.abvsoft.compare.core.manager.RatingManager
import com.abvsoft.compare.core.navigation.NavGraph
import com.abvsoft.compare.core.notifications.NotificationHelper
import com.abvsoft.compare.core.player.MusicPlayer
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.theme.CompareMasterTheme
import com.abvsoft.compare.core.util.LanguageManager
import com.abvsoft.compare.domain.repository.SettingsRepository
import com.abvsoft.compare.presentation.component.AdsConsentDialog
import com.abvsoft.compare.presentation.component.RatingDialog
import com.abvsoft.compare.presentation.screen.splash.FirmSplashScreen
import dagger.hilt.android.AndroidEntryPoint
import jakarta.inject.Inject
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.collectLatest
import kotlinx.coroutines.launch

@AndroidEntryPoint
class MainActivity : ComponentActivity() {

    @Inject
    lateinit var musicPlayer: MusicPlayer

    @Inject
    lateinit var soundPlayer: SoundPlayer

    @Inject
    lateinit var ratingManager: RatingManager

    @Inject
    lateinit var adsConsentManager: AdsConsentManager

    @Inject
    lateinit var settingsRepository: SettingsRepository

    private var keepSplashScreen = true

    private var notificationDestination by mutableStateOf<String?>(null)

    override fun onCreate(savedInstanceState: Bundle?) {
        val splashScreen = installSplashScreen()

        splashScreen.setKeepOnScreenCondition {
            keepSplashScreen
        }

        super.onCreate(savedInstanceState)

        notificationDestination =
            intent?.getStringExtra(NotificationHelper.EXTRA_DESTINATION)

        setContent {
            var showFirmSplash by remember {
                mutableStateOf(true)
            }

            var showRatingDialog by remember {
                mutableStateOf(false)
            }

            var showAdsConsentDialog by remember {
                mutableStateOf(false)
            }

            val privacyPolicyUrl = remember {
                adsConsentManager.privacyPolicyUrl()
            }

            // После фирменного сплэша — инициализация рекламы / consent.
            LaunchedEffect(showFirmSplash) {
                if (!showFirmSplash) {
                    if (adsConsentManager.hasConsentChoice()) {
                        adsConsentManager.initializeYandexAds(
                            adsConsentManager.getConsent()
                        )
                    } else {
                        showAdsConsentDialog = true
                    }
                }
            }

            // Слушаем событие от RatingManager
            LaunchedEffect(Unit) {
                ratingManager.showRatingDialog.collectLatest {
                    showRatingDialog = true
                }
            }

            CompareMasterTheme {
                Surface(
                    modifier = Modifier.fillMaxSize()
                ) {
                    if (showFirmSplash) {
                        FirmSplashScreen {
                            showFirmSplash = false
                        }
                    } else {
                        TrueOrFalseApp(
                            notificationDestination = notificationDestination,
                            onNotificationNavigationHandled = {
                                notificationDestination = null
                            },
                            playTabClickSound = soundPlayer::playClick
                        )
                    }

                    AdsConsentDialog(
                        visible = showAdsConsentDialog,
                        showPrivacyPolicy = privacyPolicyUrl != null,
                        onConsent = { consent ->
                            showAdsConsentDialog = false
                            adsConsentManager.initializeYandexAds(consent)
                        },
                        onOpenPrivacyPolicy = {
                            adsConsentManager.openPrivacyPolicy()
                        }
                    )

                    RatingDialog(
                        visible = showRatingDialog,
                        onRate = {
                            showRatingDialog = false
                            ratingManager.onRated()
                            ratingManager.openGooglePlay()
                        },
                        onRemind = {
                            showRatingDialog = false
                        },
                        onNeverShow = {
                            showRatingDialog = false
                            ratingManager.onNeverShow()
                        }
                    )
                }
            }
        }

        lifecycleScope.launch {
            delay(1500)
            keepSplashScreen = false
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)

        notificationDestination =
            intent.getStringExtra(NotificationHelper.EXTRA_DESTINATION)
    }

    override fun attachBaseContext(newBase: Context) {
        super.attachBaseContext(LanguageManager.localizedContext(newBase))
    }

    override fun onPause() {
        super.onPause()
        musicPlayer.pauseMusic()
    }

    override fun onResume() {
        super.onResume()

        lifecycleScope.launch {
            musicPlayer.startMusic()
            settingsRepository.updateLastPlayedTimestamp()
        }

        hideSystemBars()
    }

    private fun hideSystemBars() {
        WindowCompat.setDecorFitsSystemWindows(window, false)

        val insetsController = WindowCompat.getInsetsController(
            window,
            window.decorView
        )

        insetsController.hide(
            WindowInsetsCompat.Type.systemBars()
        )

        insetsController.systemBarsBehavior =
            WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
    }

    override fun onWindowFocusChanged(hasFocus: Boolean) {
        super.onWindowFocusChanged(hasFocus)

        if (hasFocus) {
            hideSystemBars()
        }
    }
}

@Composable
fun TrueOrFalseApp(
    notificationDestination: String?,
    onNotificationNavigationHandled: () -> Unit,
    playTabClickSound: () -> Unit = {}
) {
    val navController = rememberNavController()

    NavGraph(
        navController = navController,
        modifier = Modifier.fillMaxSize(),
        notificationDestination = notificationDestination,
        onNotificationNavigationHandled = onNotificationNavigationHandled,
        playTabClickSound = playTabClickSound
    )
}