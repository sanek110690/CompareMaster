package com.abvsoft.compare.data.repository

import com.abvsoft.compare.core.di.IoDispatcher
import com.abvsoft.compare.core.util.LanguageManager
import com.abvsoft.compare.core.util.localEpochDay
import com.abvsoft.compare.data.local.assets.AssetsQuestionLoader
import com.abvsoft.compare.data.local.database.dao.QuestionDao
import com.abvsoft.compare.data.local.database.dao.QuestionPackVersionDao
import com.abvsoft.compare.data.local.database.entity.QuestionEntity
import com.abvsoft.compare.data.local.database.entity.QuestionPackVersionEntity
import com.abvsoft.compare.domain.model.Question
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.squareup.moshi.Moshi
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.withContext
import java.lang.reflect.Type
import kotlin.random.Random
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class QuestionRepositoryImpl @Inject constructor(
    private val assetsLoader: AssetsQuestionLoader,
    private val questionDao: QuestionDao,
    private val languageManager: LanguageManager,
    private val questionPackVersionDao: QuestionPackVersionDao,
    @param:IoDispatcher private val coroutineContext: CoroutineDispatcher
) : QuestionRepository {

    private val moshi = Moshi.Builder().build()
    private val optionsAdapter = moshi.adapter<List<String>>(OPTIONS_TYPE)

    /** Кэш вопросов сезонных ивентов: Map<eventId, List<Question>>. */
    private val eventQuestions: MutableMap<String, List<Question>> = mutableMapOf()
    private var eventLanguage: String? = null

    override suspend fun getQuestions(count: Int?): List<Question> {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()

            ensureQuestionsLoaded(language)

            val limit = count ?: questionDao.getCount(language)
            questionDao.getRandomQuestions(language, limit)
                .map { it.toQuestion(decodeOptions(it.optionsJson)) }
        }
    }

    override suspend fun getQuestionsByDifficulty(
        difficulty: Int,
        count: Int
    ): List<Question> {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()

            ensureQuestionsLoaded(language)

            questionDao.getQuestionsByDifficulty(language, difficulty, count)
                .map { it.toQuestion(decodeOptions(it.optionsJson)) }
        }
    }

    override suspend fun getQuestionsByGenres(
        genres: List<String>,
        count: Int
    ): List<Question> {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()
            ensureQuestionsLoaded(language)
            if (genres.isEmpty()) {
                questionDao.getRandomQuestions(language, count)
                    .map { it.toQuestion(decodeOptions(it.optionsJson)) }
            } else {
                questionDao.getQuestionsByGenres(language, genres, count)
                    .map { it.toQuestion(decodeOptions(it.optionsJson)) }
            }
        }
    }

    override suspend fun getQuestionsByGenresAndDifficulty(
        genres: List<String>,
        difficulty: Int,
        count: Int
    ): List<Question> {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()
            ensureQuestionsLoaded(language)
            if (genres.isEmpty()) {
                questionDao.getQuestionsByDifficulty(language, difficulty, count)
                    .map { it.toQuestion(decodeOptions(it.optionsJson)) }
            } else {
                questionDao.getQuestionsByGenresAndDifficulty(language, genres, difficulty, count)
                    .map { it.toQuestion(decodeOptions(it.optionsJson)) }
            }
        }
    }

    override suspend fun getRandomQuestions(count: Int): List<Question> {
        return getQuestions(count)
    }

    override suspend fun getTotalQuestionsCount(): Int {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()
            ensureQuestionsLoaded(language)
            questionDao.getCount(language)
        }
    }

    override suspend fun getRandomFact(excludeId: String): Question? {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()
            ensureQuestionsLoaded(language)
            questionDao.getRandomFact(language, excludeId)
                ?.let { entity -> entity.toQuestion(decodeOptions(entity.optionsJson)) }
        }
    }

    override suspend fun getDailyChallengeQuestions(
        dayNumber: Long,
        count: Int
    ): List<Question> {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()
            ensureQuestionsLoaded(language)

            // Порядок входа зафиксирован сортировкой по id — перемешивание с одним
            // зерном даёт одинаковый результат на любом устройстве.
            val allIds = questionDao.getAllIds(language).sorted()
            if (allIds.isEmpty()) return@withContext emptyList()

            val selectedIds = allIds.shuffled(Random(dayNumber)).take(count)
            val byId = questionDao.getByIds(language, selectedIds).associateBy { it.id }

            selectedIds.mapNotNull { byId[it] }
                .map { it.toQuestion(decodeOptions(it.optionsJson)) }
        }
    }

    override suspend fun getEventChallengeQuestions(
        eventId: String,
        seasonDay: Int,
        count: Int
    ): List<Question> {
        return withContext(coroutineContext) {
            val language = languageManager.getCurrentLanguage()
            ensureEventQuestionsLoaded(eventId, language)

            val all = eventQuestions[eventId] ?: return@withContext emptyList()
            val allIds = all.map { it.id }.sorted()
            if (allIds.isEmpty()) return@withContext emptyList()

            // Зерно от дня сезона + годовой сдвиг, чтобы каждый год вопросы
            // перемешивались заново, но внутри дня сезона — одинаково у всех.
            val seed = seasonDay.toLong() xor (localEpochDay() / 365L)
            val selectedIds = allIds.shuffled(Random(seed)).take(count)
            val byId = all.associateBy { it.id }

            selectedIds.mapNotNull { byId[it] }
        }
    }

    /** Загружает пул ивента [eventId] из отдельного JSON в кэш (не Room). */
    private suspend fun ensureEventQuestionsLoaded(eventId: String, language: String) {
        if (eventQuestions.containsKey(eventId) && eventLanguage == language) return

        val pack = assetsLoader.loadEventQuestions(eventId, language) ?: return
        if (pack.questions.isEmpty()) return

        eventQuestions[eventId] = pack.questions.map { it.toQuestion() }
        eventLanguage = language
    }

    private fun decodeOptions(json: String): List<String> =
        try {
            optionsAdapter.fromJson(json).orEmpty()
        } catch (_: Exception) {
            emptyList()
        }

    private suspend fun ensureQuestionsLoaded(language: String) {
        val pack = assetsLoader.loadQuestions(language) ?: return

        // Не записываем русский резервный пакет под языком en.
        if (pack.language != language) return
        if (pack.questions.isEmpty()) return

        val savedVersion = questionPackVersionDao.getVersion(language)

        // Если пакет уже загружен и его версия не изменилась, ничего не делаем.
        if (
            savedVersion?.packId == pack.packId &&
            savedVersion.version == pack.version &&
            questionDao.getCount(language) > 0
        ) {
            return
        }

        val entities = pack.questions.map { json ->
            QuestionEntity.fromQuestion(
                question = json.toQuestion(),
                optionsJson = optionsAdapter.toJson(json.options),
                language = pack.language
            )
        }

        questionDao.replaceLanguageQuestions(pack.language, entities)

        questionPackVersionDao.saveVersion(
            QuestionPackVersionEntity(
                language = pack.language,
                packId = pack.packId,
                version = pack.version
            )
        )
    }

    private companion object {
        val OPTIONS_TYPE: Type =
            com.squareup.moshi.Types.newParameterizedType(List::class.java, String::class.java)
    }
}