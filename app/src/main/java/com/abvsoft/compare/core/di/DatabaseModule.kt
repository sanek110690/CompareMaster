package com.abvsoft.compare.core.di

import android.content.Context
import androidx.room.Room
import com.abvsoft.compare.BuildConfig
import com.abvsoft.compare.data.local.database.AppDatabase
import com.abvsoft.compare.data.local.database.dao.AchievementDao
import com.abvsoft.compare.data.local.database.dao.AnswerHistoryDao
import com.abvsoft.compare.data.local.database.dao.GameResultDao
import com.abvsoft.compare.data.local.database.dao.QuestionDao
import com.abvsoft.compare.data.local.database.dao.QuestionPackVersionDao
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object DatabaseModule {

    @Provides
    @Singleton
    fun provideAppDatabase(@ApplicationContext context: Context): AppDatabase {
        return Room.databaseBuilder(
            context,
            AppDatabase::class.java,
            BuildConfig.DATABASE_NAME
        )
            .addMigrations(AppDatabase.MIGRATION_1_2, AppDatabase.MIGRATION_2_3)
            .build()
    }

    @Provides
    fun provideQuestionDao(database: AppDatabase): QuestionDao {
        return database.questionDao()
    }

    @Provides
    fun provideGameResultDao(database: AppDatabase): GameResultDao {
        return database.gameResultDao()
    }

    @Provides
    fun provideAchievementDao(database: AppDatabase): AchievementDao {
        return database.achievementDao()
    }

    @Provides
    fun provideQuestionPackVersionDao(
        database: AppDatabase
    ): QuestionPackVersionDao = database.questionPackVersionDao()

    @Provides
    fun provideAnswerHistoryDao(database: AppDatabase): AnswerHistoryDao {
        return database.answerHistoryDao()
    }
}
