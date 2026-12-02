package com.abvsoft.compare.data.local.database.entity

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "question_pack_versions")
data class QuestionPackVersionEntity(
    @PrimaryKey
    val language: String,
    val packId: String,
    val version: Int
)