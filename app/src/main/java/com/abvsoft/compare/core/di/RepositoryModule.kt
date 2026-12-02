package com.abvsoft.compare.core.di

import com.abvsoft.compare.data.repository.GameStatsRepositoryImpl
import com.abvsoft.compare.data.repository.JourneyRepositoryImpl
import com.abvsoft.compare.data.repository.QuestionRepositoryImpl
import com.abvsoft.compare.data.repository.SettingsRepositoryImpl
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import com.abvsoft.compare.domain.repository.QuestionRepository
import com.abvsoft.compare.domain.repository.SettingsRepository
import dagger.Binds
import dagger.Module
import dagger.hilt.InstallIn
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
abstract class RepositoryModule {

    @Binds
    @Singleton
    abstract fun bindQuestionRepository(
        impl: QuestionRepositoryImpl
    ): QuestionRepository

    @Binds
    @Singleton
    abstract fun bindGameStatsRepository(
        impl: GameStatsRepositoryImpl
    ): GameStatsRepository

    @Binds
    @Singleton
    abstract fun bindJourneyRepository(
        impl: JourneyRepositoryImpl
    ): JourneyRepository

    @Binds
    @Singleton
    abstract fun bindSettingsRepository(
        impl: SettingsRepositoryImpl
    ): SettingsRepository
}