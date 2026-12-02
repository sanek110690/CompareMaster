package com.abvsoft.compare.data.local.database

import androidx.room.Database
import androidx.room.RoomDatabase
import androidx.room.migration.Migration
import androidx.sqlite.db.SupportSQLiteDatabase
import com.abvsoft.compare.data.local.database.dao.AchievementDao
import com.abvsoft.compare.data.local.database.dao.AnswerHistoryDao
import com.abvsoft.compare.data.local.database.dao.GameResultDao
import com.abvsoft.compare.data.local.database.dao.QuestionDao
import com.abvsoft.compare.data.local.database.dao.QuestionPackVersionDao
import com.abvsoft.compare.data.local.database.entity.AchievementEntity
import com.abvsoft.compare.data.local.database.entity.AnswerHistoryEntity
import com.abvsoft.compare.data.local.database.entity.GameResultEntity
import com.abvsoft.compare.data.local.database.entity.QuestionEntity
import com.abvsoft.compare.data.local.database.entity.QuestionPackVersionEntity

@Database(
    entities = [
        QuestionEntity::class,
        GameResultEntity::class,
        AchievementEntity::class,
        QuestionPackVersionEntity::class,
        AnswerHistoryEntity::class
    ],
    version = 3,
    exportSchema = true
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun questionDao(): QuestionDao
    abstract fun gameResultDao(): GameResultDao
    abstract fun achievementDao(): AchievementDao
    abstract fun questionPackVersionDao(): QuestionPackVersionDao
    abstract fun answerHistoryDao(): AnswerHistoryDao

    companion object {
        val MIGRATION_1_2 = object : Migration(1, 2) {
            override fun migrate(db: SupportSQLiteDatabase) {
                db.execSQL(
                    """
                    CREATE TABLE IF NOT EXISTS `answer_history` (
                        `id` INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                        `gameResultId` INTEGER NOT NULL,
                        `questionId` TEXT NOT NULL,
                        `questionText` TEXT NOT NULL,
                        `selectedOptionIndex` INTEGER NOT NULL,
                        `correctOptionIndex` INTEGER NOT NULL,
                        `optionsJson` TEXT NOT NULL,
                        `isCorrect` INTEGER NOT NULL,
                        `modeId` TEXT NOT NULL,
                        `timestamp` INTEGER NOT NULL,
                        FOREIGN KEY (`gameResultId`) REFERENCES `game_results`(`id`) ON UPDATE NO ACTION ON DELETE CASCADE
                    )
                    """
                )
                db.execSQL("CREATE INDEX IF NOT EXISTS `index_answer_history_gameResultId` ON `answer_history` (`gameResultId`)")
                db.execSQL("CREATE INDEX IF NOT EXISTS `index_answer_history_isCorrect` ON `answer_history` (`isCorrect`)")
                db.execSQL("CREATE INDEX IF NOT EXISTS `index_answer_history_questionId` ON `answer_history` (`questionId`)")
            }
        }

        /** Добавляет колонку genre в таблицу questions (для издания music). */
        val MIGRATION_2_3 = object : Migration(2, 3) {
            override fun migrate(db: SupportSQLiteDatabase) {
                db.execSQL("ALTER TABLE questions ADD COLUMN genre TEXT")
            }
        }
    }
}