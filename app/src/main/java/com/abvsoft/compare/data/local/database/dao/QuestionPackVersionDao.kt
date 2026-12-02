package com.abvsoft.compare.data.local.database.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import com.abvsoft.compare.data.local.database.entity.QuestionPackVersionEntity

@Dao
interface QuestionPackVersionDao {

    @Query("SELECT * FROM question_pack_versions WHERE language = :language")
    suspend fun getVersion(language: String): QuestionPackVersionEntity?

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun saveVersion(version: QuestionPackVersionEntity)
}