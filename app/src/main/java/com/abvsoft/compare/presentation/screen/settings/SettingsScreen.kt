package com.abvsoft.compare.presentation.screen.settings

import android.Manifest
import android.annotation.SuppressLint
import android.app.Activity
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.provider.Settings
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.annotation.DrawableRes
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.KeyboardArrowRight
import androidx.compose.material3.HorizontalDivider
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
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import androidx.core.net.toUri
import androidx.hilt.lifecycle.viewmodel.compose.hiltViewModel
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.compose.LocalLifecycleOwner
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.abvsoft.compare.BuildConfig
import com.abvsoft.compare.R
import com.abvsoft.compare.core.theme.AppColors
import com.abvsoft.compare.core.theme.Nunito
import com.abvsoft.compare.domain.model.SeasonalEvent
import com.abvsoft.compare.presentation.component.DifficultySelector
import com.abvsoft.compare.presentation.component.GenreSelector
import com.abvsoft.compare.presentation.component.IosBottomSheetOverlay
import com.abvsoft.compare.presentation.component.ui.AppBadge
import com.abvsoft.compare.presentation.component.ui.AppButton
import com.abvsoft.compare.presentation.component.ui.AppCard
import com.abvsoft.compare.presentation.component.ui.UiDefaults
import com.abvsoft.compare.presentation.component.ui.AppSwitch
import com.abvsoft.compare.presentation.component.ui.appShadow

/**
 * Настройки — корневой таб. Звук/музыка/вибрация, язык, сложность,
 * напоминания (с полным permission-flow Android 13+), данные и «о приложении».
 */
@SuppressLint("ObsoleteSdkInt", "InlinedApi")
@Composable
fun SettingsScreen(
    viewModel: SettingsViewModel = hiltViewModel()
) {
    val state by viewModel.state.collectAsStateWithLifecycle()
    val context = LocalContext.current
    val showGenreSelector = context.resources.getBoolean(R.bool.show_genre_selector)

    var hasRequestedPermission by remember { mutableStateOf(false) }

    val systemSettingsLauncher = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.StartActivityForResult()
    ) { _ ->
        // При возврате из настроек — либо включаем напоминания, либо сверяем состояние
        viewModel.onReturnedFromNotificationSettings()
    }

    val lifecycleOwner = LocalLifecycleOwner.current
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_RESUME) {
                viewModel.refreshRemindersState()
            }
        }
        lifecycleOwner.lifecycle.addObserver(observer)
        onDispose {
            lifecycleOwner.lifecycle.removeObserver(observer)
        }
    }

    val notificationPermissionLauncher = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.RequestPermission()
    ) { isGranted ->
        if (isGranted) {
            // Разрешили — включаем напоминания и планируем работу
            viewModel.onNotificationPermissionGranted()
        } else {
            // Отказали — проверяем, можно ли спросить ещё
            val activity = context as? Activity
            val canAskAgain = activity != null &&
                    ActivityCompat.shouldShowRequestPermissionRationale(
                        activity,
                        Manifest.permission.POST_NOTIFICATIONS
                    )

            if (!canAskAgain) {
                // Отказали навсегда — открываем настройки
                val intent = Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).apply {
                    putExtra(Settings.EXTRA_APP_PACKAGE, context.packageName)
                }
                systemSettingsLauncher.launch(intent)
            }
            // Иначе — просто отказали один раз, тумблер остаётся OFF
        }
    }

    var showResetDialog by remember { mutableStateOf(false) }
    var showAboutDialog by remember { mutableStateOf(false) }
    var pendingLanguageCode by remember { mutableStateOf<String?>(null) }

    val versionName = try {
        context.packageManager.getPackageInfo(context.packageName, 0).versionName
    } catch (_: PackageManager.NameNotFoundException) {
        "1.0"
    }

    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(AppColors.Paper)
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 20.dp)
                .verticalScroll(rememberScrollState())
                .padding(bottom = 24.dp)
        ) {
            Text(
                text = stringResource(R.string.settings_title),
                style = MaterialTheme.typography.headlineLarge,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink,
                modifier = Modifier.padding(top = 24.dp, bottom = 16.dp)
            )

            SettingsSection(title = stringResource(R.string.settings_section_sound)) {
                SettingsToggleRow(
                    iconRes = R.drawable.ic_sound,
                    label = stringResource(R.string.settings_sound),
                    isChecked = state.isSoundEnabled,
                    onCheckedChange = { viewModel.onEvent(SettingsEvent.ToggleSound) }
                )
                SettingsDivider()
                SettingsToggleRow(
                    iconRes = R.drawable.ic_music,
                    label = stringResource(R.string.settings_music),
                    isChecked = state.isMusicEnabled,
                    onCheckedChange = { viewModel.onEvent(SettingsEvent.ToggleMusic) }
                )
                SettingsDivider()
                SettingsToggleRow(
                    iconRes = R.drawable.ic_vibration,
                    label = stringResource(R.string.settings_vibration),
                    isChecked = state.isVibrationEnabled,
                    onCheckedChange = { viewModel.onEvent(SettingsEvent.ToggleVibration) }
                )
            }

            Spacer(modifier = Modifier.height(16.dp))

            SettingsSection(title = stringResource(R.string.settings_section_appearance)) {
                SettingsLanguageRow(
                    currentLanguage = state.currentLanguage,
                    onLanguageSelected = { code ->
                        viewModel.playClickSound()
                        pendingLanguageCode = code
                    }
                )
            }

            Spacer(modifier = Modifier.height(16.dp))

            SettingsSection(title = stringResource(R.string.settings_section_difficulty)) {
                DifficultySelector(
                    selectedDifficulty = state.selectedDifficulty,
                    onDifficultySelected = { difficulty ->
                        viewModel.playClickSound()
                        viewModel.onEvent(SettingsEvent.SelectDifficulty(difficulty))
                    },
                    modifier = Modifier.padding(vertical = 12.dp)
                )
            }

            // Секция «Стили» — только для издания music.
            if (showGenreSelector) {
                Spacer(modifier = Modifier.height(16.dp))
                SettingsSection(title = stringResource(R.string.genres_label)) {
                    GenreSelector(
                        selectedGenres = if (state.selectedGenres.isBlank()) {
                            emptyList()
                        } else {
                            state.selectedGenres.split("|")
                        },
                        onGenresChanged = { genres ->
                            viewModel.playClickSound()
                            viewModel.onEvent(
                                SettingsEvent.SelectGenres(genres.joinToString("|"))
                            )
                        },
                        modifier = Modifier.padding(vertical = 12.dp)
                    )
                }
            }

            Spacer(modifier = Modifier.height(16.dp))

            SettingsSection(title = stringResource(R.string.settings_section_notifications)) {
                SettingsToggleRow(
                    iconRes = R.drawable.ic_push_notification,
                    label = stringResource(R.string.settings_reminders),
                    isChecked = state.isRemindersEnabled,
                    onCheckedChange = { enabled ->
                        viewModel.playClickSound()

                        if (!enabled) {
                            // Выключение — всегда
                            viewModel.onEvent(SettingsEvent.ToggleReminders)
                            return@SettingsToggleRow
                        }

                        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                            val isGranted = ContextCompat.checkSelfPermission(
                                context,
                                Manifest.permission.POST_NOTIFICATIONS
                            ) == PackageManager.PERMISSION_GRANTED

                            if (isGranted) {
                                viewModel.onEvent(SettingsEvent.ToggleReminders)
                            } else {
                                val activity = context as? Activity
                                val canAskAgain = activity != null &&
                                        ActivityCompat.shouldShowRequestPermissionRationale(
                                            activity,
                                            Manifest.permission.POST_NOTIFICATIONS
                                        )

                                // Если уже спрашивали И canAskAgain = false → настройки.
                                // Иначе → системный диалог разрешения.
                                if (hasRequestedPermission && !canAskAgain) {
                                    val intent = Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).apply {
                                        putExtra(Settings.EXTRA_APP_PACKAGE, context.packageName)
                                    }
                                    systemSettingsLauncher.launch(intent)
                                } else {
                                    hasRequestedPermission = true
                                    notificationPermissionLauncher.launch(
                                        Manifest.permission.POST_NOTIFICATIONS
                                    )
                                }
                            }
                        } else {
                            viewModel.onEvent(SettingsEvent.ToggleReminders)
                        }
                    }
                )

                if (BuildConfig.DEBUG) {
                    SettingsDivider()
                    SettingsArrowRow(
                        iconRes = R.drawable.ic_push_notification,
                        label = stringResource(R.string.settings_test_notification),
                        onClick = {
                            viewModel.playClickSound()
                            viewModel.showTestNotification()
                        }
                    )
                    SettingsDivider()
                    SettingsArrowRow(
                        iconRes = R.drawable.ic_push_notification,
                        label = stringResource(R.string.settings_test_fact),
                        onClick = {
                            viewModel.playClickSound()
                            viewModel.showTestFactNotification()
                        }
                    )

                    // ── Debug: переопределение ивента ──
                    val debugEventId by viewModel.debugEventId.collectAsStateWithLifecycle()
                    val debugEventDay by viewModel.debugEventDay.collectAsStateWithLifecycle()
                    val currentOverrideId = debugEventId
                    val currentOverrideDay = debugEventDay

                    SettingsDivider()
                    Text(
                        text = "DEBUG: " + stringResource(R.string.settings_debug_event_override),
                        style = MaterialTheme.typography.labelMedium,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.ExtraBold,
                        color = AppColors.AccentPink,
                        modifier = Modifier.padding(top = 8.dp, bottom = 4.dp)
                    )

                    // Текущее состояние
                    val statusText = if (currentOverrideId != null) {
                        val event = SeasonalEvent.fromId(currentOverrideId)
                        val name = event?.let { stringResource(it.nameResId) } ?: currentOverrideId
                            val status = event?.let { " / ${it.maxDay}" } ?: ""
                            "$name day $currentOverrideDay$status"
                    } else {
                        stringResource(R.string.settings_debug_override_none)
                    }
                    Text(
                        text = statusText,
                        style = MaterialTheme.typography.bodySmall,
                        fontFamily = Nunito,
                        fontWeight = FontWeight.Bold,
                        color = AppColors.InkSoft,
                        modifier = Modifier.padding(bottom = 4.dp)
                    )

                    // Ряд кнопок ивентов
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.spacedBy(6.dp)
                    ) {
                        SeasonalEvent.entries.forEach { event ->
                            val isSelected = currentOverrideId == event.id
                            val name = stringResource(event.nameResId).take(8)
                            Box(
                                modifier = Modifier
                                    .clip(RoundedCornerShape(8.dp))
                                    .clickable {
                                        viewModel.playClickSound()
                                        if (isSelected) {
                                            viewModel.clearDebugOverride()
                                        } else {
                                            viewModel.setDebugEvent(event.id, 2)
                                        }
                                    }
                            ) {
                                AppBadge(
                                    text = name,
                                    backgroundColor = if (isSelected) AppColors.AccentYellow else AppColors.Card
                                )
                            }
                        }
                    }

                    // День ивента (если выбран)
                    if (currentOverrideId != null) {
                        Spacer(modifier = Modifier.height(4.dp))
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            horizontalArrangement = Arrangement.spacedBy(4.dp)
                        ) {
                            val maxDay = viewModel.getDebugEventMaxDay(currentOverrideId)
                            val dayOptions = listOf(1, (maxDay / 4).coerceAtLeast(1),
                                (maxDay / 2).coerceAtLeast(1),
                                (maxDay * 3 / 4).coerceAtLeast(1), maxDay).distinct().sorted()
                            dayOptions.forEach { day ->
                                val isDaySelected = currentOverrideDay == day
                                Box(
                                    modifier = Modifier
                                        .clip(RoundedCornerShape(8.dp))
                                        .clickable {
                                            viewModel.playClickSound()
                                            viewModel.setDebugEvent(currentOverrideId, day)
                                        }
                                ) {
                                    AppBadge(
                                        text = "D$day",
                                        backgroundColor = if (isDaySelected) AppColors.AccentYellow else AppColors.Card
                                    )
                                }
                            }
                        }
                    }

                    // Кнопка «Сбросить» всегда видна, если есть переопределение
                    if (currentOverrideId != null) {
                        Spacer(modifier = Modifier.height(4.dp))
                        Text(
                            text = stringResource(R.string.settings_debug_clear),
                            style = MaterialTheme.typography.bodySmall,
                            fontFamily = Nunito,
                            fontWeight = FontWeight.Bold,
                            color = AppColors.Wrong,
                            modifier = Modifier
                                .clip(RoundedCornerShape(8.dp))
                                .clickable {
                                    viewModel.playClickSound()
                                    viewModel.clearDebugOverride()
                                }
                                .padding(vertical = 6.dp)
                        )
                    }
                }
            }

            Spacer(modifier = Modifier.height(16.dp))

            SettingsSection(title = stringResource(R.string.settings_section_data)) {
                SettingsToggleRow(
                    iconRes = R.drawable.ic_target,
                    label = stringResource(R.string.settings_personalized_ads),
                    isChecked = state.isPersonalizedAdsEnabled,
                    onCheckedChange = { enabled ->
                        viewModel.onEvent(SettingsEvent.SetPersonalizedAds(enabled))
                    }
                )
                SettingsDivider()
                SettingsButtonRow(
                    iconRes = R.drawable.ic_trash,
                    label = stringResource(R.string.settings_reset_stats),
                    buttonText = stringResource(R.string.settings_reset),
                    buttonColor = AppColors.Wrong,
                    onClick = {
                        viewModel.playClickSound()
                        showResetDialog = true
                    }
                )
                SettingsDivider()
                SettingsArrowRow(
                    iconRes = R.drawable.ic_info,
                    label = stringResource(R.string.settings_about),
                    onClick = {
                        viewModel.playClickSound()
                        showAboutDialog = true
                    }
                )
                SettingsDivider()
                SettingsArrowRow(
                    iconRes = R.drawable.ic_stats_games,
                    label = stringResource(R.string.settings_more_games),
                    onClick = {
                        viewModel.playClickSound()
                        val moreGamesUrl = context.getString(R.string.more_games_url)
                        val intent = Intent(
                            Intent.ACTION_VIEW,
                            moreGamesUrl.toUri()
                        )

                        context.startActivity(intent)
                    }
                )
            }
        }

        // 1. Диалог сброса статистики
        IosBottomSheetOverlay(
            visible = showResetDialog,
            onDismissRequest = { showResetDialog = false },
            useDialog = true
        ) {
            AppSheetCard {
                Text(
                    text = stringResource(R.string.reset_stats_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(12.dp))

                Text(
                    text = stringResource(R.string.reset_stats_message),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(24.dp))

                AppButton(
                    text = stringResource(R.string.settings_reset),
                    onClick = {
                        viewModel.playClickSound()
                        viewModel.onEvent(SettingsEvent.ResetStatistics)
                        showResetDialog = false
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.Wrong
                )

                Spacer(modifier = Modifier.height(8.dp))

                AppButton(
                    text = stringResource(R.string.settings_cancel),
                    onClick = {
                        viewModel.playClickSound()
                        showResetDialog = false
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.Card
                )
            }
        }

        // 2. Диалог «О приложении»
        IosBottomSheetOverlay(
            visible = showAboutDialog,
            onDismissRequest = { showAboutDialog = false },
            useDialog = true
        ) {
            AppSheetCard {
                SheetIconBox(iconRes = R.drawable.ic_info)

                Text(
                    text = stringResource(R.string.about_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(16.dp))

                Text(
                    text = stringResource(R.string.about_app_name),
                    style = MaterialTheme.typography.titleMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink
                )
                Text(
                    text = "${stringResource(R.string.about_version)}: $versionName",
                    style = MaterialTheme.typography.bodySmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft
                )

                Spacer(modifier = Modifier.height(16.dp))

                Text(
                    text = stringResource(R.string.about_modes),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(8.dp))

                Column(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalAlignment = Alignment.Start,
                    verticalArrangement = Arrangement.spacedBy(4.dp)
                ) {
                    AboutModeLine(R.string.about_mode_classic)
                    AboutModeLine(R.string.about_mode_time)
                    AboutModeLine(R.string.about_mode_survival)
                    AboutModeLine(R.string.about_mode_perfect)
                    AboutModeLine(R.string.about_mode_all_in)
                    AboutModeLine(R.string.about_mode_duel)
                    AboutModeLine(R.string.about_mode_journey)
                }

                Spacer(modifier = Modifier.height(16.dp))

                Text(
                    text = stringResource(R.string.about_copyright),
                    style = MaterialTheme.typography.labelSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkFaint,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(20.dp))

                SheetLink(
                    text = stringResource(R.string.ads_consent_privacy_policy),
                    onClick = {
                        viewModel.playClickSound()
                        viewModel.openPrivacyPolicy()
                    }
                )

                Spacer(modifier = Modifier.height(8.dp))

                SheetLink(
                    text = stringResource(R.string.about_app),
                    onClick = {
                        viewModel.playClickSound()
                        viewModel.openAboutProject()
                    }
                )

                Spacer(modifier = Modifier.height(12.dp))

                AppButton(
                    text = stringResource(R.string.settings_close),
                    onClick = {
                        viewModel.playClickSound()
                        showAboutDialog = false
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.AccentYellow
                )
            }
        }

        // 3. Диалог подтверждения смены языка
        IosBottomSheetOverlay(
            visible = pendingLanguageCode != null,
            onDismissRequest = { pendingLanguageCode = null },
            useDialog = true
        ) {
            AppSheetCard {
                SheetIconBox(iconRes = R.drawable.ic_globe)

                Text(
                    text = stringResource(R.string.change_language_title),
                    style = MaterialTheme.typography.headlineSmall,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.ExtraBold,
                    color = AppColors.Ink,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(12.dp))

                Text(
                    text = stringResource(R.string.change_language_message),
                    style = MaterialTheme.typography.bodyMedium,
                    fontFamily = Nunito,
                    fontWeight = FontWeight.Bold,
                    color = AppColors.InkSoft,
                    textAlign = TextAlign.Center
                )

                Spacer(modifier = Modifier.height(24.dp))

                AppButton(
                    text = stringResource(R.string.apply),
                    onClick = {
                        viewModel.playClickSound()
                        pendingLanguageCode?.let { viewModel.onEvent(SettingsEvent.ChangeLanguage(it)) }
                        pendingLanguageCode = null
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.Correct
                )

                Spacer(modifier = Modifier.height(8.dp))

                AppButton(
                    text = stringResource(R.string.settings_cancel),
                    onClick = {
                        viewModel.playClickSound()
                        pendingLanguageCode = null
                    },
                    modifier = Modifier.fillMaxWidth(),
                    backgroundColor = AppColors.Card
                )
            }
        }
    }
}

/** Белая карточка внутри тёмной шторки. */
@Composable
private fun AppSheetCard(
    content: @Composable () -> Unit
) {
    AppCard(
        modifier = Modifier.fillMaxWidth(),
        contentPadding = PaddingValues(20.dp)
    ) {
        Column(
            modifier = Modifier.fillMaxWidth(),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            content()
        }
    }
}

/** Иконка-стикер в шапке шторки. */
@Composable
private fun SheetIconBox(@DrawableRes iconRes: Int) {
    val shape = RoundedCornerShape(UiDefaults.SmallCornerRadius)
    Box(
        modifier = Modifier
            .size(56.dp)
            .appShadow(shape, 3.dp, 3.dp, AppColors.Ink)
            .background(AppColors.AccentCyan, shape)
            .clip(shape),
        contentAlignment = Alignment.Center
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = AppColors.Ink,
            modifier = Modifier.size(30.dp)
        )
    }
}

@Composable
private fun AboutModeLine(textRes: Int) {
    Text(
        text = stringResource(textRes),
        style = MaterialTheme.typography.bodyMedium,
        fontFamily = Nunito,
        fontWeight = FontWeight.Bold,
        color = AppColors.Ink
    )
}

/** Ссылка внутри шторки: кислотный текст без обводки. */
@Composable
private fun SheetLink(
    text: String,
    onClick: () -> Unit
) {
    Box(
        modifier = Modifier.fillMaxWidth(),
        contentAlignment = Alignment.Center
    ) {
        Text(
            text = text,
            fontSize = 14.sp,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            textAlign = TextAlign.Center,
            color = AppColors.AccentPurple,
            modifier = Modifier
                .clip(RoundedCornerShape(8.dp))
                .clickable { onClick() }
                .padding(horizontal = 12.dp, vertical = 6.dp)
        )
    }
}

@Composable
private fun SettingsSection(
    title: String,
    content: @Composable () -> Unit
) {
    Column {
        Text(
            text = title.uppercase(),
            style = MaterialTheme.typography.labelMedium,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            letterSpacing = 0.5.sp,
            color = AppColors.InkSoft,
            modifier = Modifier.padding(start = 4.dp, bottom = 8.dp)
        )
        AppCard(
            modifier = Modifier.fillMaxWidth(),
            contentPadding = PaddingValues(horizontal = 16.dp)
        ) {
            Column(modifier = Modifier.fillMaxWidth()) {
                content()
            }
        }
    }
}

@Composable
private fun SettingsToggleRow(
    @DrawableRes iconRes: Int,
    label: String,
    isChecked: Boolean,
    onCheckedChange: (Boolean) -> Unit
) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = AppColors.Ink,
            modifier = Modifier.size(24.dp)
        )
        Spacer(modifier = Modifier.width(12.dp))
        Text(
            text = label,
            modifier = Modifier.weight(1f),
            style = MaterialTheme.typography.bodyMedium,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.Ink,
            maxLines = 2,
            overflow = TextOverflow.Ellipsis
        )
        Spacer(modifier = Modifier.width(12.dp))
        AppSwitch(
            checked = isChecked,
            onCheckedChange = onCheckedChange
        )
    }
}

@Composable
private fun SettingsLanguageRow(
    currentLanguage: String,
    onLanguageSelected: (String) -> Unit
) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(
            painter = painterResource(R.drawable.ic_globe),
            contentDescription = null,
            tint = AppColors.Ink,
            modifier = Modifier.size(24.dp)
        )
        Spacer(modifier = Modifier.width(12.dp))
        Text(
            text = stringResource(R.string.settings_language),
            modifier = Modifier.weight(1f),
            style = MaterialTheme.typography.bodyMedium,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.Ink,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis
        )
        Spacer(modifier = Modifier.width(8.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            LanguageChip(
                title = "RU",
                isSelected = currentLanguage == "ru",
                onClick = { onLanguageSelected("ru") }
            )
            LanguageChip(
                title = "EN",
                isSelected = currentLanguage == "en",
                onClick = { onLanguageSelected("en") }
            )
        }
    }
}

@Composable
private fun LanguageChip(
    title: String,
    isSelected: Boolean,
    onClick: () -> Unit
) {
    val shape = RoundedCornerShape(8.dp)
    Box(
        modifier = Modifier
            .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
            .border(UiDefaults.BorderWidth, AppColors.Ink, shape)
            .background(if (isSelected) AppColors.AccentYellow else AppColors.Card, shape)
            .clickable { onClick() }
            .padding(horizontal = 12.dp, vertical = 6.dp)
    ) {
        Text(
            text = title,
            fontSize = 12.sp,
            fontFamily = Nunito,
            fontWeight = FontWeight.ExtraBold,
            color = AppColors.Ink
        )
    }
}

@Composable
private fun SettingsButtonRow(
    @DrawableRes iconRes: Int,
    label: String,
    buttonText: String,
    buttonColor: Color,
    onClick: () -> Unit
) {
    val shape = RoundedCornerShape(8.dp)
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .padding(vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = AppColors.Ink,
            modifier = Modifier.size(24.dp)
        )
        Spacer(modifier = Modifier.width(12.dp))
        Text(
            text = label,
            modifier = Modifier.weight(1f),
            style = MaterialTheme.typography.bodyMedium,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.Ink,
            maxLines = 2,
            overflow = TextOverflow.Ellipsis
        )
        Spacer(modifier = Modifier.width(12.dp))
        Box(
            modifier = Modifier
                .appShadow(shape, 2.dp, 2.dp, AppColors.Ink)
                .clip(shape)
                .background(buttonColor, shape)
                .clickable { onClick() }
                .padding(horizontal = 16.dp, vertical = 6.dp)
        ) {
            Text(
                text = buttonText,
                fontSize = 12.sp,
                fontFamily = Nunito,
                fontWeight = FontWeight.ExtraBold,
                color = AppColors.Ink
            )
        }
    }
}

@Composable
private fun SettingsArrowRow(
    @DrawableRes iconRes: Int,
    label: String,
    onClick: () -> Unit
) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(8.dp))
            .clickable { onClick() }
            .padding(vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically
    ) {
        Icon(
            painter = painterResource(iconRes),
            contentDescription = null,
            tint = AppColors.Ink,
            modifier = Modifier.size(24.dp)
        )
        Spacer(modifier = Modifier.width(12.dp))
        Text(
            text = label,
            modifier = Modifier.weight(1f),
            style = MaterialTheme.typography.bodyMedium,
            fontFamily = Nunito,
            fontWeight = FontWeight.Bold,
            color = AppColors.Ink,
            maxLines = 2,
            overflow = TextOverflow.Ellipsis
        )
        Spacer(modifier = Modifier.width(8.dp))
        Icon(
            imageVector = Icons.AutoMirrored.Filled.KeyboardArrowRight,
            contentDescription = null,
            tint = AppColors.InkSoft,
            modifier = Modifier.size(20.dp)
        )
    }
}

@Composable
private fun SettingsDivider() {
    HorizontalDivider(
        color = AppColors.PaperDark,
        thickness = 2.dp
    )
}
