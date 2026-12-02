package com.abvsoft.compare.domain.repository

import com.abvsoft.compare.domain.model.JourneyProgress
import com.abvsoft.compare.domain.model.JourneyStatistics
import com.abvsoft.compare.domain.model.LevelResult
import kotlinx.coroutines.flow.Flow

interface JourneyRepository {
    suspend fun getProgress(): JourneyProgress
    fun getProgressFlow(): Flow<JourneyProgress>
    suspend fun saveLevelResult(result: LevelResult)
    suspend fun unlockLevel(level: Int)
    suspend fun resetProgress()

    // Новый метод
    suspend fun getJourneyStatistics(): JourneyStatistics
}