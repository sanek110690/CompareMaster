package com.abvsoft.compare.core.navigation

import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Modifier
import androidx.navigation.NavHostController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.toRoute
import com.abvsoft.compare.core.notifications.NotificationHelper
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.presentation.screen.achievements.AchievementsScreen
import com.abvsoft.compare.presentation.screen.collection.CollectionScreen
import com.abvsoft.compare.presentation.screen.duel.DuelScreen
import com.abvsoft.compare.presentation.screen.duel.DuelSetupScreen
import com.abvsoft.compare.presentation.screen.game.CompareGameScreen
import com.abvsoft.compare.presentation.screen.home.HomeScreen
import com.abvsoft.compare.presentation.screen.journey.JourneyScreen
import com.abvsoft.compare.presentation.screen.menu.ModeSelectionScreen
import com.abvsoft.compare.presentation.screen.settings.SettingsScreen
import com.abvsoft.compare.presentation.screen.statistics.StatisticsScreen
import com.abvsoft.compare.presentation.screen.wheel.WheelScreen

/** Табы нижней панели: корневые экраны приложения. */
private val TAB_ROUTES = listOf(
    Screen.Home,
    Screen.Statistics,
    Screen.Achievements,
    Screen.Settings
)

@Composable
fun NavGraph(
    navController: NavHostController,
    modifier: Modifier = Modifier,
    notificationDestination: String? = null,
    onNotificationNavigationHandled: () -> Unit = {},
    playTabClickSound: () -> Unit = {}
) {
    Box(modifier = modifier.fillMaxSize()) {
        NavHost(
            navController = navController,
            startDestination = Screen.Home,
            modifier = Modifier.fillMaxSize()
        ) {
            // Главная: заголовок, испытание дня, ИГРАТЬ, колесо фортуны.
            composable<Screen.Home> {
                HomeScreen(
                    onPlayClick = {
                        navController.navigate(Screen.ModeSelection)
                    },
                    onDailyClick = {
                        navController.navigate(Screen.Game(GameMode.Daily.id))
                    },
                    onWheelClick = {
                        navController.navigate(Screen.Wheel)
                    },
                    onHolidayClick = {
                        navController.navigate(Screen.Game(GameMode.Holiday.id))
                    },
                    onHalloweenClick = {
                        navController.navigate(Screen.Game(GameMode.Halloween.id))
                    },
                    onSpaceWeekClick = {
                        navController.navigate(Screen.Game(GameMode.SpaceWeek.id))
                    },
                    onValentinesClick = {
                        navController.navigate(Screen.Game(GameMode.Valentines.id))
                    },
                    onWomensDayClick = {
                        navController.navigate(Screen.Game(GameMode.WomensDay.id))
                    },
                    onVictoryDayClick = {
                        navController.navigate(Screen.Game(GameMode.VictoryDay.id))
                    },
                    onSettingsClick = {
                        navController.navigate(Screen.Settings)
                    },
                    onStatisticsClick = {
                        navController.navigate(Screen.Statistics)
                    },
                    onAchievementsClick = {
                        navController.navigate(Screen.Achievements)
                    },
                    onSecondAttemptClick = { modeId ->
                        navController.navigate(
                            Screen.Game(modeId = modeId, secondAttempt = true)
                        )
                    }
                )
            }

            composable<Screen.ModeSelection> {
                ModeSelectionScreen(
                    onGameModeSelected = { modeId ->
                        navController.navigate(Screen.Game(modeId))
                    },
                    onJourneyClick = {
                        navController.navigate(Screen.Journey)
                    },
                    onDuelClick = {
                        navController.navigate(Screen.DuelSetup)
                    },
                    onSettingsClick = {
                        navController.navigate(Screen.Settings)
                    },
                    onBackPressed = {
                        navController.popBackStack()
                    }
                )
            }

            // Дуэль: настройка матча, затем партия
            composable<Screen.DuelSetup> {
                DuelSetupScreen(
                    onStart = { player1, player2, botDifficulty ->
                        navController.navigate(
                            Screen.Duel(player1 = player1, player2 = player2, botDifficulty = botDifficulty)
                        )
                    },
                    onBackPressed = {
                        navController.popBackStack()
                    }
                )
            }

            composable<Screen.Duel> {
                DuelScreen(
                    // «В меню» и выход из партии — на экран режимов,
                    // минуя настройку дуэли.
                    onBackPressed = {
                        navController.popBackStack(Screen.ModeSelection, inclusive = false)
                    }
                )
            }

            // Колесо фортуны: одна прокрутка в день
            composable<Screen.Wheel> {
                WheelScreen(
                    onBackPressed = {
                        navController.popBackStack()
                    }
                )
            }

            // Игровой экран
            composable<Screen.Game>(
                enterTransition = {
                    fadeIn(animationSpec = tween(300)) +
                            slideInHorizontally(initialOffsetX = { it }, animationSpec = tween(300))
                },
                exitTransition = {
                    fadeOut(animationSpec = tween(300)) +
                            slideOutHorizontally(targetOffsetX = { -it }, animationSpec = tween(300))
                },
                popEnterTransition = {
                    fadeIn(animationSpec = tween(300)) +
                            slideInHorizontally(initialOffsetX = { -it }, animationSpec = tween(300))
                },
                popExitTransition = {
                    fadeOut(animationSpec = tween(300)) +
                            slideOutHorizontally(targetOffsetX = { it }, animationSpec = tween(300))
                }
            ) { backStackEntry ->
                // val args = backStackEntry.toRoute<Screen.Game>()
                CompareGameScreen(
                    onGameComplete = {
                        // Выход с экрана результата: выталкиваем завершённую
                        // После игры — возвращаемся на Home.
                        navController.navigate(Screen.Home) {
                            // Reified-оверлоуд: голое имя «Screen.Game» разрешалось
                            // бы в компаньон класса (его генерирует плагин
                            // сериализации) и падало с SerializationException.
                            popUpTo<Screen.Game> { inclusive = true }
                            launchSingleTop = true
                        }
                    },
                    onBackPressed = {
                        navController.popBackStack()
                    }
                )
            }

            composable<Screen.Journey> {
                JourneyScreen(
                    onBackPressed = { navController.popBackStack() }
                )
            }

            composable<Screen.Statistics> {
                StatisticsScreen()
            }

            composable<Screen.Achievements> {
                AchievementsScreen(
                    onOpenCollection = {
                        navController.navigate(Screen.Collection)
                    }
                )
            }

            composable<Screen.Collection> {
                CollectionScreen(
                    onBackPressed = {
                        navController.popBackStack()
                    }
                )
            }

            composable<Screen.Settings> {
                SettingsScreen()
            }
        }

        LaunchedEffect(notificationDestination) {
        val destination = when (notificationDestination) {
            NotificationHelper.DESTINATION_JOURNEY -> Screen.Journey
            NotificationHelper.DESTINATION_MODE_SELECTION, NotificationHelper.DESTINATION_GENERAL -> Screen.ModeSelection
            NotificationHelper.DESTINATION_ACHIEVEMENTS -> Screen.Achievements
            NotificationHelper.DESTINATION_STATISTICS -> Screen.Statistics
            else -> null
        }

        if (destination != null) {
            navController.navigate(destination) {
                popUpTo<Screen.Home> {
                    inclusive = false
                }
                launchSingleTop = true
            }
        }

        if (notificationDestination != null) {
            onNotificationNavigationHandled()
        }
    }
    }
}
