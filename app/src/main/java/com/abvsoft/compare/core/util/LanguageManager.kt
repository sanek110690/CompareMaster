package com.abvsoft.compare.core.util

import android.content.Context
import android.content.Intent
import android.content.SharedPreferences
import android.content.res.Configuration
import androidx.core.content.edit
import com.abvsoft.compare.presentation.screen.main.MainActivity
import dagger.hilt.android.qualifiers.ApplicationContext
import java.util.Locale
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class LanguageManager @Inject constructor(
    @param:ApplicationContext private val context: Context
) {

    private val prefs: SharedPreferences = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)

    /**
     * Язык, который реально применяется в приложении.
     *
     * Всегда одно из значений [SUPPORTED_LANGUAGES]: неизвестное значение из prefs
     * (например, после восстановления правленого бэкапа) игнорируется, потому что
     * результат подставляется в имя файла ассета "questions-<language>.json"
     * и в колонку language таблицы questions.
     */
    fun getCurrentLanguage(): String {
        return sanitize(prefs.getString(SELECTED_LANGUAGE, null)) ?: getSystemLanguage()
    }

    // Получить имя файла с вопросами для текущего языка
    fun getQuestionsFileName(): String = "questions-${getCurrentLanguage()}.json"

    /**
     * Сменить язык в приложении.
     *
     * @return язык, который будет применён: неподдерживаемые коды игнорируются.
     */
    fun setLanguage(languageCode: String): String {
        val sanitized = sanitize(languageCode) ?: return getCurrentLanguage()

        prefs.edit { putString(SELECTED_LANGUAGE, sanitized) }
        return sanitized
    }

    /**
     * Сбросить на язык системы.
     *
     * @return язык, который будет применён после перезапуска.
     */
    fun resetToSystemLanguage(): String {
        prefs.edit { remove(SELECTED_LANGUAGE) }
        return getSystemLanguage()
    }

    /**
     * Перезапускает приложение, чтобы новый язык применился в attachBaseContext.
     *
     * resources.updateConfiguration() и Locale.setDefault() здесь сознательно
     * не используются: первый не работает начиная с API 25, второй меняет локаль
     * всего процесса и не откатывается. Локаль применяется ровно в одном месте —
     * в MainActivity.attachBaseContext() через createConfigurationContext().
     */
    fun restartApp() {
        val intent = Intent(context, MainActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or
                    Intent.FLAG_ACTIVITY_CLEAR_TASK
        }

        context.startActivity(intent)
    }

    // Получить язык системы
    private fun getSystemLanguage(): String = getSystemLanguageStatic(context)

    companion object {
        private const val PREFS_NAME = "app_prefs"
        private const val SELECTED_LANGUAGE = "selected_language"

        /** Языки, для которых в assets есть пак вопросов. */
        val SUPPORTED_LANGUAGES = setOf("ru", "en")

        private const val DEFAULT_LANGUAGE = "en"

        // Статический метод для использования в attachBaseContext (до инициализации Hilt)
        fun getSavedLanguage(context: Context): String {
            val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
            return sanitize(prefs.getString(SELECTED_LANGUAGE, null))
                ?: getSystemLanguageStatic(context)
        }

        /**
         * Приводит код языка к поддерживаемому виду.
         *
         * "ru-RU" -> "ru", "EN" -> "en", "xx" -> null.
         */
        private fun sanitize(languageCode: String?): String? {
            return languageCode
                ?.trim()
                ?.lowercase()
                ?.substringBefore('-')
                ?.takeIf { it in SUPPORTED_LANGUAGES }
        }

        private fun getSystemLanguageStatic(context: Context): String {
            val systemLanguage = context.resources.configuration.locales[0].language
            return sanitize(systemLanguage) ?: DEFAULT_LANGUAGE
        }

        /**
         * Контекст с локалью, выбранной в приложении (не системной).
         *
         * Язык применяется ровно в MainActivity.attachBaseContext(), поэтому
         * application context (воркер пушей, Application) знает только
         * системную локаль. Оборачивать контекст нужно везде, где строки
         * разрешаются вне UI: тексты пушей, имена/описания каналов
         * уведомлений.
         */
        fun localizedContext(context: Context): Context {
            val locale = Locale.forLanguageTag(getSavedLanguage(context))
            val config = Configuration(context.resources.configuration)
            config.setLocale(locale)
            return context.createConfigurationContext(config)
        }
    }
}
