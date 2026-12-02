package com.abvsoft.compare.data.local.assets

import android.content.Context
import com.abvsoft.compare.core.di.IoDispatcher
import com.abvsoft.compare.domain.model.QuestionJson
import com.abvsoft.compare.domain.model.QuestionPackJson
import com.squareup.moshi.Moshi
import com.squareup.moshi.kotlin.reflect.KotlinJsonAdapterFactory
import dagger.hilt.android.qualifiers.ApplicationContext
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.withContext
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class AssetsQuestionLoader @Inject constructor(
    @param:ApplicationContext private val context: Context,
    @param:IoDispatcher private val ioDispatcher: CoroutineDispatcher
) {

    private val moshi = Moshi.Builder()
        .add(KotlinJsonAdapterFactory())
        .build()

    private val adapter = moshi.adapter(QuestionPackJson::class.java)

    /**
     * Загружает пакет вопросов для указанного языка.
     *
     * Если нужный ассет отсутствует или повреждён,
     * используется русский пакет.
     *
     * Возвращает null, если ни один пакет загрузить не удалось.
     */
    suspend fun loadQuestions(
        language: String = FALLBACK_LANGUAGE
    ): QuestionPackJson? = withContext(ioDispatcher) {

        val fileName = "questions-$language.json"
        val pack = parsePack(fileName)

        if (pack != null) {
            return@withContext pack
        }

        if (fileName != FALLBACK_FILE_NAME) {
            val fallbackPack = parsePack(FALLBACK_FILE_NAME)

            if (fallbackPack != null) {
                return@withContext fallbackPack
            }
        }

        null
    }

    /**
     * Возвращает пакет или null, если файл не удалось прочитать
     * либо разобрать.
     */
    private fun parsePack(fileName: String): QuestionPackJson? {
        val json = readAsset(fileName) ?: return null

        return try {
            val pack = adapter.fromJson(json) ?: return null

            // Не принимаем пакет без обязательных метаданных.
            if (
                pack.packId.isBlank() ||
                pack.name.isBlank() ||
                pack.language.isBlank() ||
                pack.version < 1
            ) {
                return null
            }

            // Отбрасываем неполные вопросы.
            pack.copy(
                questions = pack.questions.filter { it.isValid() }
            )
        } catch (_: Exception) {
            null
        }
    }

    /**
     * Загружает пакет вопросов для сезонного ивента [eventId].
     * Читает файл questions-{eventId}-<language>.json (лежит в main/assets
     * у всех изданий).
     */
    suspend fun loadEventQuestions(
        eventId: String,
        language: String = FALLBACK_LANGUAGE
    ): QuestionPackJson? = withContext(ioDispatcher) {
        val fileName = "questions-$eventId-$language.json"
        val pack = parsePack(fileName)

        if (pack != null) {
            return@withContext pack
        }

        if (fileName != "questions-$eventId-$FALLBACK_LANGUAGE.json") {
            val fallbackPack = parsePack("questions-$eventId-$FALLBACK_LANGUAGE.json")
            if (fallbackPack != null) {
                return@withContext fallbackPack
            }
        }

        null
    }

    /**
     * Читает ассет с ограничением размера.
     */
    private fun readAsset(fileName: String): String? {
        return try {
            context.assets.open(fileName).use { inputStream ->
                val reader = inputStream.bufferedReader()
                val buffer = CharArray(READ_BUFFER_CHARS)
                val json = StringBuilder()

                while (true) {
                    val read = reader.read(buffer)

                    if (read < 0) break

                    if (json.length + read > MAX_PACK_CHARS) {
                        return null
                    }

                    json.appendRange(buffer, 0, read)
                }

                json.toString()
            }
        } catch (_: Exception) {
            null
        }
    }

    private fun QuestionJson.isValid(): Boolean {
        return id.isNotBlank() &&
                text.isNotBlank() &&
                explanation.isNotBlank() &&
                options.size == OPTIONS_COUNT &&
                options.all { it.isNotBlank() } &&
                correctIndex in 0 until OPTIONS_COUNT
    }

    private companion object {
        const val FALLBACK_LANGUAGE = "ru"
        const val FALLBACK_FILE_NAME = "questions-ru.json"
        const val READ_BUFFER_CHARS = 8 * 1024
        const val MAX_PACK_CHARS = 5 * 1024 * 1024
        const val OPTIONS_COUNT = 4
    }
}