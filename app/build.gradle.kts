import groovy.json.JsonSlurper
import java.io.File
import java.util.Properties

plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
    alias(libs.plugins.ksp)
    alias(libs.plugins.kotlin.compose)
    alias(libs.plugins.hilt.android)
    alias(libs.plugins.kotlin.serialization)
}

android {
    namespace = "com.abvsoft.compare"

    compileSdk {
        version = release(36)
    }

    // ── Подпись релизных билдов ─────────────────────────────────────────────
    val keystorePropertiesFile = rootProject.file("app/keystore.properties")
    val keystoreProperties = Properties().apply {
        if (keystorePropertiesFile.exists()) {
            keystorePropertiesFile.inputStream().use { load(it) }
        }
    }
    signingConfigs {
        listOf("classic")
            .forEach { flavor ->
                create("${flavor}Release") {
                    storeFile = file("signing/${keystoreProperties.getProperty("${flavor}.storeFile", "")}")
                    storePassword = keystoreProperties.getProperty("storePassword", "")
                    keyAlias = keystoreProperties.getProperty("keyAlias", "")
                    keyPassword = keystoreProperties.getProperty("keyPassword", "")
                }
            }
    }

    defaultConfig {
        applicationId = "com.abvsoft.compare.classic"
        minSdk = 24
        //noinspection OldTargetApi
        targetSdk = 36
        versionCode = 1
        versionName = "1.0"

        testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
    }

    flavorDimensions += "edition"

    productFlavors {
        // Первое издание «Классика»: микс тем (наука, история, география, спорт,
        // животные, космос, еда, технологии). Новые темы = новые flavor'ы здесь.
        create("classic") {
            dimension = "edition"
            applicationId = "com.abvsoft.compare.classic"
            versionName = "1.0"
            versionCode = 1
            signingConfig = signingConfigs.getByName("classicRelease")

            buildConfigField("String", "AD_REWARDED_ID", "\"R-M-20410231-1\"")
            buildConfigField("String", "AD_INTERSTITIAL_ID", "\"R-M-20410231-2\"")
            buildConfigField("String", "DATABASE_NAME", "\"compare.db\"")
            buildConfigField("String", "DATASTORE_SETTINGS_NAME", "\"compare_settings\"")
            buildConfigField("String", "DATASTORE_GLOBAL_STREAK_NAME", "\"compare_global_streak\"")
        }
    }

    buildTypes {
        debug {
            // Демо-реклама для локальных сборок.
            buildConfigField("String", "AD_REWARDED_ID", "\"demo-rewarded-yandex\"")
            buildConfigField("String", "AD_INTERSTITIAL_ID", "\"demo-interstitial-yandex\"")
        }

        release {
            isMinifyEnabled = true
            isShrinkResources = true

            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
        isCoreLibraryDesugaringEnabled = true
    }

    kotlin {
        jvmToolchain(17)
    }

    dependencies {
        coreLibraryDesugaring("com.android.tools:desugar_jdk_libs:2.1.3")
    }

    buildFeatures {
        compose = true
        buildConfig = true
    }

    testOptions {
        // В юнит-тестах android.util.Log и подобные не должны кидать
        // "not mocked" — возвращаем дефолтные значения.
        unitTests {
            isReturnDefaultValues = true
        }
    }

    bundle {
        // Язык переключается внутри приложения (LanguageManager + SharedPreferences),
        // а оба пака вопросов лежат в assets. Если Play нарежет AAB по языковым
        // сплитам, после смены языка на устройстве может не оказаться ресурсов
        // нужной локали — пользователь увидит строки другого языка.
        // Поэтому держим ru и en в базовом модуле.
        language {
            enableSplit = false
        }
    }
}

// Room: экспортируем схему, чтобы будущие миграции (например, история ответов)
// можно было писать по диффу версий. Каталог игнорируется git'ом по умолчанию нет —
// он полезен в репозитории.
ksp {
    arg("room.schemaLocation", "$projectDir/schemas")
}

dependencies {
    // AndroidX Core
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.lifecycle.runtime.ktx)
    implementation(libs.androidx.activity.compose)
    implementation(libs.androidx.core.splashscreen)

    // Compose
    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.bundles.compose)

    // Navigation
    implementation(libs.androidx.navigation.compose)

    // Room Database
    implementation(libs.bundles.room)
    ksp(libs.androidx.room.compiler)

    // Work manager
    implementation(libs.androidx.work.runtime.ktx)

    // Hilt
    implementation(libs.hilt.android)
    ksp(libs.hilt.compiler)
    implementation(libs.hilt.navigation.compose)
    implementation(libs.hilt.lifecycle.viewmodel)
    implementation(libs.androidx.hilt.work)
    ksp(libs.androidx.hilt.compiler)

    // DataStore
    implementation(libs.androidx.datastore.preferences)

    // JSON
    implementation(libs.kotlinx.serialization.json)
    implementation(libs.moshi)
    implementation(libs.moshi.kotlin)
    ksp(libs.moshi.kotlin.codegen)

    // Coroutines
    implementation(libs.kotlinx.coroutines.android)
    implementation(libs.kotlinx.coroutines.core)

    // Lottie
    implementation(libs.lottie.compose)

    // Ads: Яндекс Реклама + VK Ads (ex-myTarget) через медиацию Яндекса.
    // Оба артефакта есть в Maven Central, сторонние репозитории не нужны.
    implementation(libs.yandex.mobile.ads)
    implementation(libs.yandex.mobile.mediation.mytarget)

    // Testing
    testImplementation(libs.junit)
    testImplementation(libs.kotlinx.coroutines.test)
    testImplementation(libs.mockk)

    androidTestImplementation(libs.androidx.junit)
    androidTestImplementation(libs.androidx.espresso.core)
    androidTestImplementation(libs.bundles.compose.test)
}

// ─────────────────────────────────────────────────────────────────────────────
// Валидация контента изданий (assets)
//
// Только читает файлы, ничего не удаляет и не переписывает. Проверяет для каждого
// издания (flavor'а):
//   1) схему вопросов: ровно 4 непустых варианта и целочисленный correctIndex 0..3 —
//      и во flavor/assets, и в main/assets (общие для изданий паки ивентов);
//   2) что в assets нет лишних картинок, на которые не ссылается ни один вопрос;
//   3) что один и тот же путь не лежит одновременно в main/assets и во flavor/assets;
//   4) что в assets есть хотя бы один questions-*.json.
//
// Картинки НЕ обязательны: издания могут вообще не поставлять изображения (сейчас
// так и есть — imageUrl в JSON остаётся заделом на будущее). Поэтому наличие файлов
// по imageUrl не проверяется; вопрос без картинки просто показывается без неё.
//
// Режим задаётся свойством -PassetsValidation=...:
//   не задано — debug пишет предупреждения, release падает при любой проблеме;
//   strict    — падать в любом build type;
//   off       — не проверять.
// ─────────────────────────────────────────────────────────────────────────────

fun registerAssetsValidation(flavor: String, buildType: String) {
    // Всё, что нужно задаче, вычисляется здесь, на этапе конфигурации, и передаётся
    // в действие локальными значениями — иначе Gradle не сможет сохранить configuration cache.
    val mode = (project.findProperty("assetsValidation") as? String)?.lowercase() ?: "off"
    val imageExtensions = setOf("jpg", "jpeg", "png", "webp")
    val appDir = layout.projectDirectory.asFile

    val capitalizedFlavor = flavor.replaceFirstChar { it.uppercase() }
    val capitalizedBuildType = buildType.replaceFirstChar { it.uppercase() }
    val taskName = "validate${capitalizedFlavor}${capitalizedBuildType}Assets"
    val strict = mode == "strict" || buildType == "release"

    val validationTask = tasks.register(taskName) {
        group = "verification"
        description = "Проверяет $flavor/$buildType: схему вопросов, лишние картинки, дубли с main."

        onlyIf { mode != "off" }

        doLast {
            val flavorAssetsDir = File(appDir, "src/$flavor/assets")
            val mainAssetsDir = File(appDir, "src/main/assets")

            fun filesIn(root: File): List<String> =
                if (!root.isDirectory) {
                    emptyList()
                } else {
                    root.walkTopDown()
                        .filter { it.isFile }
                        .map { it.relativeTo(root).invariantSeparatorsPath }
                        .sorted()
                        .toList()
                }

            val flavorFiles = filesIn(flavorAssetsDir)
            val mainFiles = filesIn(mainAssetsDir)

            val errors = mutableListOf<String>()
            val warnings = mutableListOf<String>()

            val questionFiles = flavorFiles
                .filter { it.matches(Regex("questions-[^/]+\\.json")) }
                .map { File(flavorAssetsDir, it) }

            if (questionFiles.isEmpty()) {
                errors += "в src/$flavor/assets нет questions-*.json — издание останется без вопросов"
            }

            val refs = sortedSetOf<String>()

            // Схема квиза: ровно 4 варианта, correctIndex в диапазоне.
            // Возвращает число битых вопросов; JSON-ошибки добавляет в errors сама.
            fun countBadQuestions(questionFiles: List<File>): Int {
                var bad = 0
                questionFiles.forEach questionFileLoop@ { questionFile ->
                    val root = try {
                        JsonSlurper().parse(questionFile)
                    } catch (e: Exception) {
                        errors += "${questionFile.name}: невалидный JSON (${e.message})"
                        return@questionFileLoop
                    }

                    val questions = (root as? Map<*, *>)?.get("questions") as? List<*>
                        ?: emptyList<Any?>()

                    questions.forEach questionLoop@ { question ->
                        val q = question as? Map<*, *> ?: return@questionLoop

                        val options = q["options"] as? List<*>
                        val correctIndex = q["correctIndex"] as? Number
                        if (options == null || options.size != 4) {
                            bad++
                        } else if (options.any { (it as? String).isNullOrBlank() }) {
                            bad++
                        } else if (correctIndex == null ||
                            correctIndex.toInt() !in 0..3 ||
                            correctIndex != correctIndex.toInt()
                        ) {
                            bad++
                        }

                        val url = q["imageUrl"] as? String
                        if (!url.isNullOrBlank()) refs += url.replace('\\', '/')
                    }
                }
                return bad
            }

            // Паки ивентов (например, questions-holiday-*.json) лежат в main/assets
            // и раздаются всем изданиям — проверяем их схемой здесь же.
            val mainQuestionFiles = mainFiles
                .filter { it.matches(Regex("questions-[^/]+\\.json")) }
                .map { File(mainAssetsDir, it) }

            val badQuestions = countBadQuestions(questionFiles)
            if (badQuestions > 0) {
                errors += buildString {
                    append("вопросов со схемой не по формату квиза: $badQuestions")
                    append(" (нужно options из ровно 4 непустых строк и целочисленный correctIndex 0..3)")
                }
            }

            val badMainQuestions = countBadQuestions(mainQuestionFiles)
            if (badMainQuestions > 0) {
                errors += buildString {
                    append("в src/main/assets вопросов со схемой не по формату квиза: $badMainQuestions")
                    append(" (нужно options из ровно 4 непустых строк и целочисленный correctIndex 0..3)")
                }
            }

            // Наличие файлов по imageUrl не проверяем: картинки опциональны.
            // Проверяем только обратную сторону — чтобы в assets не лежали
            // картинки, на которые не ссылается ни один вопрос.
            val images = flavorFiles.filter { it.substringAfterLast('.', "").lowercase() in imageExtensions }
            val unused = images.filter { it !in refs }
            if (unused.isNotEmpty()) {
                warnings += buildString {
                    append("лишние картинки (${unused.size}), на них не ссылается ни один вопрос: ")
                    append(unused.take(10).joinToString(", "))
                    if (unused.size > 10) append(", … (ещё ${unused.size - 10})")
                }
            }

            val duplicated = flavorFiles.filter { it in mainFiles }
            // questions-*.json по определению есть в каждом flavor'е + main — это не дубль,
            // а необходимые разные файлы. Исключаем их.
            // Картинки тоже могут лежать в main как общий пул — flavour'ы могут переопределять
            // их одноимёнными файлами, поэтому дубли картинок не считаем ошибкой.
            val duplicatedFiltered = duplicated.filter {
                !it.matches(Regex("questions-[^/]+\\.json")) &&
                it.substringAfterLast('.', "").lowercase() !in imageExtensions
            }
            if (duplicatedFiltered.isNotEmpty()) {
                errors += buildString {
                    append("файлы есть и в main/assets, и в src/$flavor/assets: ")
                    append(duplicatedFiltered.take(10).joinToString(", "))
                    if (duplicatedFiltered.size > 10) append(", … (ещё ${duplicatedFiltered.size - 10})")
                }
            }

            logger.lifecycle(
                "assets/$flavor ($buildType): ссылок imageUrl ${refs.size}, " +
                    "файлов в assets ${flavorFiles.size}, картинок ${images.size}"
            )

            warnings.forEach { logger.warn("⚠ $it") }

            val failures = if (strict) errors + warnings else errors
            if (failures.isNotEmpty()) {
                throw GradleException(
                    buildString {
                        appendLine("Издание «${flavor}» ($buildType): проблемы с assets")
                        failures.forEach { appendLine("  • $it") }
                        appendLine("Повторить проверку: .\\gradlew.bat :app:$taskName")
                        append("Отключить проверку: -PassetsValidation=off")
                    }
                )
            }
        }
    }

    tasks.matching { it.name == "merge${capitalizedFlavor}${capitalizedBuildType}Assets" }
        .configureEach { dependsOn(validationTask) }
}

android.productFlavors.map { it.name }.forEach { flavor ->
    android.buildTypes.map { it.name }.forEach { buildType ->
        registerAssetsValidation(flavor, buildType)
    }
}
