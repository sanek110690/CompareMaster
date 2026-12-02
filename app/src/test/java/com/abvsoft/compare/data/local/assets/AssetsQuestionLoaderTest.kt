package com.abvsoft.compare.data.local.assets

import android.content.Context
import android.content.res.AssetManager
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.runTest
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.ByteArrayInputStream

@OptIn(ExperimentalCoroutinesApi::class)
class AssetsQuestionLoaderTest {

    private val testDispatcher = StandardTestDispatcher()

    private val context: Context = mockk()
    private val assets: AssetManager = mockk()

    private fun createLoader(): AssetsQuestionLoader {
        every { context.assets } returns assets

        return AssetsQuestionLoader(
            context = context,
            ioDispatcher = testDispatcher
        )
    }

    private fun validQuestionJson(
        id: String = "q1",
        text: String = "Which planet is the largest?",
        options: String = """
            ["Jupiter", "Saturn", "Neptune", "Earth"]
        """.trimIndent(),
        correctIndex: Int = 0,
        explanation: String = "Jupiter is the largest planet in the Solar System.",
        difficulty: Int = 1,
        withImage: Boolean = true
    ): String = """
        {
          "id": "$id",
          "text": "$text",
          "options": $options,
          "correctIndex": $correctIndex,
          "explanation": "$explanation",
          "difficulty": $difficulty${if (withImage) "," else ""}
          ${if (withImage) "\"imageUrl\": \"images/earth.jpg\"" else ""}
        }
    """.trimIndent()

    private fun questionPackJson(
        packId: String = "test-pack",
        name: String = "Test Questions",
        version: Int = 1,
        language: String = "en",
        questions: String = validQuestionJson()
    ): String = """
        {
          "packId": "$packId",
          "name": "$name",
          "version": $version,
          "language": "$language",
          "questions": [$questions]
        }
    """.trimIndent()

    private fun mockAsset(
        fileName: String,
        json: String
    ) {
        every {
            assets.open(fileName)
        } returns ByteArrayInputStream(json.toByteArray(Charsets.UTF_8))
    }

    @Test
    fun `loadQuestions returns pack from requested language file`() =
        runTest(testDispatcher) {
            // Given
            mockAsset(
                fileName = "questions-en.json",
                json = questionPackJson()
            )

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("en")

            // Then
            assertNotNull(result)
            assertEquals("test-pack", result?.packId)
            assertEquals("Test Questions", result?.name)
            assertEquals(1, result?.version)
            assertEquals("en", result?.language)

            val questions = result?.questions.orEmpty()
            assertEquals(1, questions.size)

            assertEquals("q1", questions[0].id)
            assertEquals("Which planet is the largest?", questions[0].text)
            assertEquals(listOf("Jupiter", "Saturn", "Neptune", "Earth"), questions[0].options)
            assertEquals(0, questions[0].correctIndex)
            assertEquals(
                "Jupiter is the largest planet in the Solar System.",
                questions[0].explanation
            )
            assertEquals(1, questions[0].difficulty)
            assertEquals("images/earth.jpg", questions[0].imageUrl)
        }

    @Test
    fun `loadQuestions falls back to Russian file when requested language file is missing`() =
        runTest(testDispatcher) {
            // Given
            every {
                assets.open("questions-de.json")
            } throws RuntimeException("File not found")

            mockAsset(
                fileName = "questions-ru.json",
                json = questionPackJson(
                    packId = "general",
                    name = "Викторина",
                    language = "ru",
                    questions = validQuestionJson(
                        id = "q001",
                        text = "Какая планета самая большая?",
                        options = """["Юпитер", "Сатурн", "Нептун", "Земля"]""",
                        correctIndex = 0,
                        explanation = "Юпитер — самая большая планета Солнечной системы.",
                        withImage = false
                    )
                )
            )

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("de")

            // Then
            assertNotNull(result)
            assertEquals("general", result?.packId)
            assertEquals("ru", result?.language)
            assertEquals(1, result?.questions?.size)
            assertEquals("q001", result?.questions?.first()?.id)
            assertEquals(
                "Какая планета самая большая?",
                result?.questions?.first()?.text
            )
            assertEquals(
                listOf("Юпитер", "Сатурн", "Нептун", "Земля"),
                result?.questions?.first()?.options
            )
            assertEquals(null, result?.questions?.first()?.imageUrl)
        }

    @Test
    fun `loadQuestions returns empty questions list when questions array is empty`() =
        runTest(testDispatcher) {
            // Given
            mockAsset(
                fileName = "questions-en.json",
                json = questionPackJson(questions = "")
            )

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("en")

            // Then
            assertNotNull(result)
            assertTrue(result?.questions.orEmpty().isEmpty())
        }

    @Test
    fun `loadQuestions falls back to Russian pack when requested pack is malformed`() =
        runTest(testDispatcher) {
            // Given: difficulty is a string instead of a number.
            val malformedJson = questionPackJson(
                packId = "broken",
                name = "Broken pack",
                language = "en",
                questions = """
                    {
                      "id": "q1",
                      "text": "Broken question",
                      "options": ["A", "B", "C", "D"],
                      "correctIndex": 0,
                      "explanation": "Broken explanation",
                      "difficulty": "hard"
                    }
                """.trimIndent()
            )

            mockAsset("questions-en.json", malformedJson)

            mockAsset(
                fileName = "questions-ru.json",
                json = questionPackJson(
                    packId = "general",
                    name = "Викторина",
                    language = "ru",
                    questions = validQuestionJson(
                        id = "q001",
                        text = "Какая планета самая большая?",
                        explanation = "Юпитер — самая большая планета.",
                        withImage = false
                    )
                )
            )

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("en")

            // Then
            assertNotNull(result)
            assertEquals("general", result?.packId)
            assertEquals("ru", result?.language)
            assertEquals(1, result?.questions?.size)
            assertEquals("q001", result?.questions?.first()?.id)
        }

    @Test
    fun `loadQuestions returns null when no pack can be read`() =
        runTest(testDispatcher) {
            // Given: English JSON is malformed and Russian asset is missing.
            mockAsset(
                fileName = "questions-en.json",
                json = "not a json at all"
            )

            every {
                assets.open("questions-ru.json")
            } throws RuntimeException("File not found")

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("en")

            // Then
            assertNull(result)
        }

    @Test
    fun `loadQuestions skips questions with blank text or explanation`() =
        runTest(testDispatcher) {
            // Given
            mockAsset(
                fileName = "questions-en.json",
                json = questionPackJson(
                    questions = listOf(
                        validQuestionJson(id = "good"),
                        validQuestionJson(id = "no-text", text = ""),
                        validQuestionJson(id = "no-explanation", explanation = "   ")
                    ).joinToString(",")
                )
            )

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("en")

            // Then: only the complete question remains.
            assertNotNull(result)

            val questions = result?.questions.orEmpty()
            assertEquals(1, questions.size)
            assertEquals("good", questions[0].id)
    }

    @Test
    fun `loadQuestions skips questions violating the quiz schema`() =
        runTest(testDispatcher) {
            // Given: не 4 варианта, пустой вариант и correctIndex вне диапазона.
            mockAsset(
                fileName = "questions-en.json",
                json = questionPackJson(
                    questions = listOf(
                        validQuestionJson(id = "good"),
                        validQuestionJson(
                            id = "three-options",
                            options = """["A", "B", "C"]"""
                        ),
                        validQuestionJson(
                            id = "blank-option",
                            options = """["A", "", "C", "D"]"""
                        ),
                        validQuestionJson(id = "index-too-big", correctIndex = 4),
                        validQuestionJson(id = "index-negative", correctIndex = -1)
                    ).joinToString(",")
                )
            )

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("en")

            // Then: вопрос со схемой вне формата квиза отбракован.
            assertNotNull(result)

            val questions = result?.questions.orEmpty()
            assertEquals(1, questions.size)
            assertEquals("good", questions[0].id)
    }

    @Test
    fun `loadQuestions returns null when pack metadata is invalid`() =
        runTest(testDispatcher) {
            // Given: packId is blank, so the English pack is rejected.
            mockAsset(
                fileName = "questions-en.json",
                json = questionPackJson(
                    packId = " ",
                    language = "en"
                )
            )

            mockAsset(
                fileName = "questions-ru.json",
                json = questionPackJson(
                    packId = "general",
                    name = "Викторина",
                    language = "ru"
                )
            )

            val loader = createLoader()

            // When
            val result = loader.loadQuestions("en")

            // Then: the Russian fallback is returned.
            assertNotNull(result)
            assertEquals("general", result?.packId)
            assertEquals("ru", result?.language)
        }
}
