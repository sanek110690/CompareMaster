package com.abvsoft.compare.data.repository

import com.abvsoft.compare.core.util.LanguageManager
import com.abvsoft.compare.data.local.assets.AssetsQuestionLoader
import com.abvsoft.compare.data.local.database.dao.QuestionDao
import com.abvsoft.compare.data.local.database.dao.QuestionPackVersionDao
import com.abvsoft.compare.data.local.database.entity.QuestionEntity
import com.abvsoft.compare.data.local.database.entity.QuestionPackVersionEntity
import com.abvsoft.compare.domain.model.Difficulty
import com.abvsoft.compare.domain.model.QuestionJson
import com.abvsoft.compare.domain.model.QuestionPackJson
import io.mockk.Runs
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.every
import io.mockk.just
import io.mockk.mockk
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class QuestionRepositoryImplTest {

    private val testDispatcher = StandardTestDispatcher()

    private val assetsLoader: AssetsQuestionLoader = mockk()
    private val questionDao: QuestionDao = mockk()
    private val questionPackVersionDao: QuestionPackVersionDao = mockk()
    private val languageManager: LanguageManager = mockk()

    @Before
    fun setUp() {
        Dispatchers.setMain(testDispatcher)
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    private fun createRepository(): QuestionRepositoryImpl {
        return QuestionRepositoryImpl(
            assetsLoader = assetsLoader,
            questionDao = questionDao,
            languageManager = languageManager,
            questionPackVersionDao = questionPackVersionDao,
            coroutineContext = testDispatcher
        )
    }

    private fun createPack(
        language: String = "en",
        packId: String = "general",
        version: Int = 1,
        questions: List<QuestionJson> = listOf(
            QuestionJson(
                id = "q1",
                text = "Which planet is the largest?",
                options = listOf("Jupiter", "Saturn", "Neptune", "Earth"),
                correctIndex = 0,
                explanation = "Jupiter is the largest planet in the Solar System.",
                difficulty = 1,
                imageUrl = "images/earth.jpg"
            )
        )
    ): QuestionPackJson {
        return QuestionPackJson(
            packId = packId,
            name = "Test Questions",
            version = version,
            language = language,
            questions = questions
        )
    }

    private fun createVersion(
        language: String = "en",
        packId: String = "general",
        version: Int = 1
    ): QuestionPackVersionEntity {
        return QuestionPackVersionEntity(
            language = language,
            packId = packId,
            version = version
        )
    }

    /**
     * Компактный JSON вариантов — ровно в том виде, в каком его пишет
     * Moshi-адаптер внутри репозитория, чтобы сработало сравнение entities.
     */
    private fun optionsJson(options: List<String>): String =
        "[" + options.joinToString(",") { "\"$it\"" } + "]"

    private fun createEntity(
        id: String,
        text: String,
        options: List<String> = listOf("A", "B", "C", "D"),
        correctIndex: Int = 0,
        explanation: String,
        difficulty: Int,
        language: String = "en",
        imageUrl: String? = null,
        imagePosition: String = "ANSWER"
    ): QuestionEntity {
        return QuestionEntity(
            id = id,
            text = text,
            optionsJson = optionsJson(options),
            correctIndex = correctIndex,
            explanation = explanation,
            difficulty = difficulty,
            language = language,
            imageUrl = imageUrl,
            imagePosition = imagePosition
        )
    }

    private fun mockExistingPack(
        language: String,
        pack: QuestionPackJson,
        savedVersion: QuestionPackVersionEntity,
        databaseCount: Int
    ) {
        every {
            languageManager.getCurrentLanguage()
        } returns language

        coEvery {
            assetsLoader.loadQuestions(language)
        } returns pack

        coEvery {
            questionPackVersionDao.getVersion(language)
        } returns savedVersion

        coEvery {
            questionDao.getCount(language)
        } returns databaseCount
    }

    @Test
    fun `getQuestions returns database questions when pack version is unchanged`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"
            val pack = createPack(language = language)

            val entities = listOf(
                createEntity(
                    id = "q1",
                    text = "Question 1",
                    correctIndex = 1,
                    explanation = "Explanation 1",
                    difficulty = 1
                ),
                createEntity(
                    id = "q2",
                    text = "Question 2",
                    options = listOf("Paris", "London", "Berlin", "Madrid"),
                    correctIndex = 2,
                    explanation = "Explanation 2",
                    difficulty = 2,
                    imageUrl = "images/q2.jpg"
                )
            )

            mockExistingPack(
                language = language,
                pack = pack,
                savedVersion = createVersion(),
                databaseCount = 2
            )

            coEvery {
                questionDao.getRandomQuestions(language, 2)
            } returns entities

            val repository = createRepository()

            // When
            val result = repository.getQuestions(2)

            // Then
            assertEquals(2, result.size)

            assertEquals("q1", result[0].id)
            assertEquals("Question 1", result[0].text)
            assertEquals(1, result[0].correctIndex)
            assertEquals(listOf("A", "B", "C", "D"), result[0].options)

            assertEquals("q2", result[1].id)
            assertEquals("Question 2", result[1].text)
            assertEquals(2, result[1].correctIndex)
            assertEquals(listOf("Paris", "London", "Berlin", "Madrid"), result[1].options)
            assertEquals("images/q2.jpg", result[1].imageUrl)

            coVerify(exactly = 1) {
                assetsLoader.loadQuestions(language)
            }

            coVerify(exactly = 1) {
                questionDao.getRandomQuestions(language, 2)
            }

            coVerify(exactly = 0) {
                questionDao.replaceLanguageQuestions(any(), any())
            }

            coVerify(exactly = 0) {
                questionPackVersionDao.saveVersion(any())
            }
        }

    @Test
    fun `getQuestions loads and caches pack when database is empty`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"
            val pack = createPack(
                language = language,
                questions = listOf(
                    QuestionJson(
                        id = "q1",
                        text = "Question 1",
                        options = listOf("Jupiter", "Saturn", "Neptune", "Earth"),
                        correctIndex = 0,
                        explanation = "Explanation 1",
                        difficulty = 1,
                        imageUrl = null
                    ),
                    QuestionJson(
                        id = "q2",
                        text = "Question 2",
                        options = listOf("Paris", "London", "Berlin", "Madrid"),
                        correctIndex = 2,
                        explanation = "Explanation 2",
                        difficulty = 2,
                        imageUrl = "images/q2.jpg"
                    )
                )
            )

            val entities = pack.questions.map { json ->
                createEntity(
                    id = json.id,
                    text = json.text,
                    options = json.options,
                    correctIndex = json.correctIndex,
                    explanation = json.explanation,
                    difficulty = json.difficulty,
                    language = language,
                    imageUrl = json.imageUrl
                )
            }

            every {
                languageManager.getCurrentLanguage()
            } returns language

            coEvery {
                assetsLoader.loadQuestions(language)
            } returns pack

            coEvery {
                questionPackVersionDao.getVersion(language)
            } returns null

            coEvery {
                questionDao.replaceLanguageQuestions(language, entities)
            } just Runs

            coEvery {
                questionPackVersionDao.saveVersion(createVersion())
            } just Runs

            coEvery {
                questionDao.getRandomQuestions(language, 2)
            } returns entities

            val repository = createRepository()

            // When
            val result = repository.getQuestions(2)

            // Then
            assertEquals(2, result.size)
            assertEquals("q1", result[0].id)
            assertEquals("Question 1", result[0].text)
            assertEquals(0, result[0].correctIndex)

            assertEquals("q2", result[1].id)
            assertEquals("Question 2", result[1].text)
            assertEquals(2, result[1].correctIndex)
            assertEquals("images/q2.jpg", result[1].imageUrl)

            coVerify(exactly = 1) {
                assetsLoader.loadQuestions(language)
            }

            coVerify(exactly = 1) {
                questionDao.replaceLanguageQuestions(language, entities)
            }

            coVerify(exactly = 1) {
                questionPackVersionDao.saveVersion(createVersion())
            }

            coVerify(exactly = 1) {
                questionDao.getRandomQuestions(language, 2)
            }
        }

    @Test
    fun `getQuestions updates cached pack when version changes`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"
            val pack = createPack(
                language = language,
                packId = "general",
                version = 2
            )

            val oldVersion = createVersion(
                language = language,
                packId = "general",
                version = 1
            )

            val entities = pack.questions.map { json ->
                createEntity(
                    id = json.id,
                    text = json.text,
                    options = json.options,
                    correctIndex = json.correctIndex,
                    explanation = json.explanation,
                    difficulty = json.difficulty,
                    language = language,
                    imageUrl = json.imageUrl
                )
            }

            every {
                languageManager.getCurrentLanguage()
            } returns language

            coEvery {
                assetsLoader.loadQuestions(language)
            } returns pack

            coEvery {
                questionPackVersionDao.getVersion(language)
            } returns oldVersion

            coEvery {
                questionDao.getCount(language)
            } returns 10

            coEvery {
                questionDao.replaceLanguageQuestions(language, entities)
            } just Runs

            coEvery {
                questionPackVersionDao.saveVersion(createVersion(version = 2))
            } just Runs

            coEvery {
                questionDao.getRandomQuestions(language, 1)
            } returns entities.take(1)

            val repository = createRepository()

            // When
            val result = repository.getQuestions(1)

            // Then
            assertEquals(1, result.size)
            assertEquals("q1", result[0].id)

            coVerify(exactly = 1) {
                questionDao.replaceLanguageQuestions(language, entities)
            }

            coVerify(exactly = 1) {
                questionPackVersionDao.saveVersion(createVersion(version = 2))
            }
        }

    @Test
    fun `getQuestions does not save Russian fallback pack under another language`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"
            val russianPack = createPack(
                language = "ru",
                packId = "general"
            )

            every {
                languageManager.getCurrentLanguage()
            } returns language

            coEvery {
                assetsLoader.loadQuestions(language)
            } returns russianPack

            coEvery {
                questionDao.getRandomQuestions(language, 1)
            } returns emptyList()

            val repository = createRepository()

            // When
            val result = repository.getQuestions(1)

            // Then
            assertTrue(result.isEmpty())

            coVerify(exactly = 0) {
                questionPackVersionDao.getVersion(language)
            }

            coVerify(exactly = 0) {
                questionDao.replaceLanguageQuestions(any(), any())
            }

            coVerify(exactly = 0) {
                questionPackVersionDao.saveVersion(any())
            }
        }

    @Test
    fun `getQuestions returns database questions when no pack can be loaded`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"

            val entities = listOf(
                createEntity(
                    id = "q1",
                    text = "Which planet is the largest?",
                    correctIndex = 3,
                    explanation = "Jupiter is the largest planet.",
                    difficulty = 1,
                    language = language
                )
            )

            every {
                languageManager.getCurrentLanguage()
            } returns language

            coEvery {
                assetsLoader.loadQuestions(language)
            } returns null

            coEvery {
                questionDao.getRandomQuestions(language, 1)
            } returns entities

            val repository = createRepository()

            // When
            val result = repository.getQuestions(1)

            // Then
            assertEquals(1, result.size)
            assertEquals("q1", result[0].id)
            assertEquals(3, result[0].correctIndex)

            coVerify(exactly = 0) {
                questionPackVersionDao.getVersion(language)
            }

            coVerify(exactly = 0) {
                questionDao.replaceLanguageQuestions(any(), any())
            }
        }

    @Test
    fun `getQuestionsByDifficulty returns matching questions`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"
            val difficulty = 2
            val pack = createPack(language = language)

            val entities = listOf(
                createEntity(
                    id = "q2",
                    text = "Question 2",
                    correctIndex = 1,
                    explanation = "Explanation 2",
                    difficulty = difficulty,
                    language = language,
                    imageUrl = "images/q2.jpg"
                ),
                createEntity(
                    id = "q3",
                    text = "Question 3",
                    correctIndex = 3,
                    explanation = "Explanation 3",
                    difficulty = difficulty,
                    language = language
                )
            )

            mockExistingPack(
                language = language,
                pack = pack,
                savedVersion = createVersion(),
                databaseCount = 10
            )

            coEvery {
                questionDao.getQuestionsByDifficulty(language, difficulty, 2)
            } returns entities

            val repository = createRepository()

            // When
            val result = repository.getQuestionsByDifficulty(difficulty, 2)

            // Then
            assertEquals(2, result.size)

            assertEquals("q2", result[0].id)
            assertEquals(Difficulty.MEDIUM, result[0].difficulty)
            assertEquals(1, result[0].correctIndex)

            assertEquals("q3", result[1].id)
            assertEquals(Difficulty.MEDIUM, result[1].difficulty)
            assertEquals(3, result[1].correctIndex)

            coVerify(exactly = 1) {
                questionDao.getQuestionsByDifficulty(language, difficulty, 2)
            }

            coVerify(exactly = 0) {
                questionDao.replaceLanguageQuestions(any(), any())
            }
        }

    @Test
    fun `getDailyChallengeQuestions is deterministic for the same seed`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"
            val pack = createPack(language = language)
            val entities = listOf(
                createEntity("q1", "Question 1", explanation = "Explanation 1", difficulty = 1, language = language),
                createEntity("q2", "Question 2", correctIndex = 2, explanation = "Explanation 2", difficulty = 2, language = language),
                createEntity("q3", "Question 3", correctIndex = 1, explanation = "Explanation 3", difficulty = 3, language = language),
                createEntity("q4", "Question 4", correctIndex = 3, explanation = "Explanation 4", difficulty = 1, language = language)
            )

            mockExistingPack(
                language = language,
                pack = pack,
                savedVersion = createVersion(),
                databaseCount = 4
            )

            // Специально неотсортированный список: сортировка внутри репозитория —
            // часть контракта детерминированности.
            coEvery {
                questionDao.getAllIds(language)
            } returns listOf("q3", "q1", "q4", "q2")

            coEvery {
                questionDao.getByIds(language, any())
            } returns entities

            val repository = createRepository()

            // When: одно и то же зерно дважды
            val first = repository.getDailyChallengeQuestions(dayNumber = 20435, count = 2)
            val second = repository.getDailyChallengeQuestions(dayNumber = 20435, count = 2)

            // Then: то же зерно = та же выдача (у всех игроков сегодня одинаковые вопросы)
            assertEquals(first.map { it.id }, second.map { it.id })
            assertEquals(2, first.size)
            assertTrue(first.all { it.id in listOf("q1", "q2", "q3", "q4") })
        }

    @Test
    fun `getRandomFact excludes the last shown question`() =
        runTest(testDispatcher) {
            // Given
            val language = "en"
            val pack = createPack(language = language)
            val entity = createEntity(
                id = "q7",
                text = "Which planet is the largest?",
                correctIndex = 0,
                explanation = "Explanation",
                difficulty = 1,
                language = language
            )

            mockExistingPack(
                language = language,
                pack = pack,
                savedVersion = createVersion(),
                databaseCount = 10
            )

            coEvery {
                questionDao.getRandomFact(language, "q6")
            } returns entity

            val repository = createRepository()

            // When
            val fact = repository.getRandomFact(excludeId = "q6")

            // Then: варианты и correctIndex пробрасываются в доменную модель
            assertEquals("q7", fact?.id)
            assertEquals(listOf("A", "B", "C", "D"), fact?.options)
            assertEquals(0, fact?.correctIndex)
        }
}
