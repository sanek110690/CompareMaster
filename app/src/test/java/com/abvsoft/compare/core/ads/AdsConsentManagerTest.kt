package com.abvsoft.compare.core.ads

import android.content.Context
import android.content.SharedPreferences
import com.abvsoft.compare.R
import com.abvsoft.compare.core.analytics.AppEvents
import com.yandex.mobile.ads.common.YandexAds
import io.mockk.Runs
import io.mockk.every
import io.mockk.just
import io.mockk.mockk
import io.mockk.mockkObject
import io.mockk.mockkStatic
import io.mockk.unmockkObject
import io.mockk.unmockkStatic
import io.mockk.verify
import io.mockk.verifyOrder
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class AdsConsentManagerTest {

    private val context = mockk<Context>(relaxed = true)
    private val preferences = mockk<SharedPreferences>(relaxed = true)
    private val editor = mockk<SharedPreferences.Editor>(relaxed = true)
    private val adManager = mockk<AdManager>(relaxed = true)

    @After
    fun tearDown() {
        unmockkStatic(YandexAds::class)
        unmockkObject(AppEvents)
    }

    private fun createManager(): AdsConsentManager {
        mockkObject(AppEvents)
        every { context.getSharedPreferences(any(), any()) } returns preferences
        every { preferences.edit() } returns editor
        return AdsConsentManager(context, adManager)
    }

    private fun mockYandexAds() {
        // Методы YandexAds объявлены статическими (Kotlin-объект с @JvmStatic),
        // поэтому мокаем статику, а не объект.
        mockkStatic(YandexAds::class)
        every { YandexAds.setUserConsent(any()) } just Runs
        every { YandexAds.setAgeRestricted(any()) } just Runs
        every { YandexAds.initialize(any(), any()) } just Runs
    }

    @Test
    fun `consent is passed to the sdk before initialization`() {
        mockYandexAds()

        createManager().initializeYandexAds(true)

        // Требование документации: согласие выставляется ДО инициализации
        verifyOrder {
            YandexAds.setUserConsent(true)
            YandexAds.initialize(any(), any())
        }
    }

    @Test
    fun `consent is persisted`() {
        mockYandexAds()

        createManager().initializeYandexAds(true)

        verify(exactly = 1) {
            editor.putBoolean(any(), true)
        }
    }

    @Test
    fun `sdk is initialized only once`() {
        mockYandexAds()

        val manager = createManager()
        manager.initializeYandexAds(true)
        manager.initializeYandexAds(true)

        verify(exactly = 1) {
            YandexAds.initialize(any(), any())
        }
    }

    @Test
    fun `changing consent later does not initialize the sdk again`() {
        mockYandexAds()

        val manager = createManager()
        manager.initializeYandexAds(true)
        manager.setConsent(false)

        verify(exactly = 1) {
            YandexAds.initialize(any(), any())
        }
        verify(exactly = 1) {
            YandexAds.setUserConsent(false)
        }
    }

    @Test
    fun `consent choice counts even when the user declined`() {
        every { preferences.contains(any()) } returns true
        every { preferences.getBoolean(any(), any()) } returns false

        val manager = createManager()

        // Отказ — это тоже сделанный выбор, повторно спрашивать нельзя
        assertTrue(manager.hasConsentChoice())
        assertFalse(manager.getConsent())
    }

    @Test
    fun `privacy policy url is null when the resource is blank`() {
        every { context.getString(R.string.privacy_policy_url) } returns "   "

        val manager = createManager()

        assertNull(manager.privacyPolicyUrl())
    }

    @Test
    fun `privacy policy url is trimmed when filled`() {
        every {
            context.getString(R.string.privacy_policy_url)
        } returns "  https://example.com/privacy-policy  "

        val manager = createManager()

        assertEquals("https://example.com/privacy-policy", manager.privacyPolicyUrl())
    }

    @Test
    fun `openPrivacyPolicy does nothing when the url is blank`() {
        every { context.getString(R.string.privacy_policy_url) } returns ""

        createManager().openPrivacyPolicy()

        verify(exactly = 0) {
            context.startActivity(any())
        }
    }

    @Test
    fun `analytics collection follows consent`() {
        mockYandexAds()

        createManager().initializeYandexAds(false)

        verify(exactly = 1) {
            AppEvents.setAnalyticsCollectionEnabled(false)
        }
    }

    @Test
    fun `changing consent after init invalidates loaded ads`() {
        mockYandexAds()
        every { preferences.getBoolean(any(), any()) } returns true

        val manager = createManager()
        manager.initializeYandexAds(true)
        manager.setConsent(false)

        verify(exactly = 1) {
            adManager.invalidateAds()
        }
    }

    @Test
    fun `first consent choice does not invalidate ads`() {
        mockYandexAds()
        every { preferences.getBoolean(any(), any()) } returns false

        createManager().initializeYandexAds(true)

        verify(exactly = 0) {
            adManager.invalidateAds()
        }
    }
}
