package com.abvsoft.compare.presentation.screen.journey

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.abvsoft.compare.core.manager.VibrationManager
import com.abvsoft.compare.core.player.SoundPlayer
import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.domain.model.Achievement
import com.abvsoft.compare.domain.model.GameMode
import com.abvsoft.compare.domain.model.GameResult
import com.abvsoft.compare.domain.model.LevelConfig
import com.abvsoft.compare.domain.model.LevelResult
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import com.abvsoft.compare.domain.repository.QuestionRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import javax.inject.Inject

@HiltViewModel
class JourneyViewModel @Inject constructor(
    private val journeyRepository: JourneyRepository,
    private val questionRepository: QuestionRepository,
    private val gameStatsRepository: GameStatsRepository,
    private val achievementManager: AchievementManager,
    private val soundPlayer: SoundPlayer,
    private val vibrationManager: VibrationManager,
) : ViewModel() {

    private val _state = MutableStateFlow<JourneyState>(JourneyState.Loading)
    val state: StateFlow<JourneyState> = _state.asStateFlow()

    init {
        loadProgress()
    }

    private fun loadProgress() {
        viewModelScope.launch {
            delay(300)
            val progress = journeyRepository.getProgress()
            _state.value = JourneyState.Content(
                progress = progress,
                levels = LevelConfig.getAllLevels()
            )
        }
    }

    fun onEvent(event: JourneyEvent) {
        when (event) {
            is JourneyEvent.StartLevel -> startLevel(event.levelNumber)
            is JourneyEvent.CompleteLevel -> completeLevel(event.result)
            JourneyEvent.ResetProgress -> resetProgress()
            JourneyEvent.ResetToContent -> resetToContent()
            JourneyEvent.DismissAchievements -> dismissAchievements()
        }
    }

    private fun startLevel(levelNumber: Int) {
        viewModelScope.launch {
            val levelConfig = LevelConfig.getAllLevels().find { it.levelNumber == levelNumber }
            if (levelConfig != null) {
                val questions = questionRepository.getQuestionsByDifficulty(
                    difficulty = levelConfig.difficulty.value,
                    count = levelConfig.questionsCount
                )
                _state.value = JourneyState.LevelReady(
                    levelConfig = levelConfig,
                    questions = questions
                )
            }
        }
    }

    fun restartLevel(levelNumber: Int) {
        viewModelScope.launch {
            _state.value = JourneyState.Content(
                progress = journeyRepository.getProgress(),
                levels = LevelConfig.getAllLevels()
            )

            val levelConfig = LevelConfig.getAllLevels().find { it.levelNumber == levelNumber }
            if (levelConfig != null) {
                val questions = questionRepository.getQuestionsByDifficulty(
                    difficulty = levelConfig.difficulty.value,
                    count = levelConfig.questionsCount
                )
                _state.value = JourneyState.LevelReady(
                    levelConfig = levelConfig,
                    questions = questions
                )
            }
        }
    }

    private fun completeLevel(result: LevelResult) {
        viewModelScope.launch {
            // Запоминаем прогресс до сохранения результата
            val progressBefore = journeyRepository.getProgress()
            val levels = LevelConfig.getAllLevels()

            val newLevelUnlocked =
                result.stars > 0 &&
                        result.levelNumber !in progressBefore.completedLevels &&
                        result.levelNumber < levels.size

            // Сохраняем результат
            journeyRepository.saveLevelResult(result)

            // Проверяем достижения
            val newAchievements = checkJourneyAchievements()

            // Возвращаемся на карту
            _state.value = JourneyState.Content(
                progress = journeyRepository.getProgress(),
                levels = levels,
                newAchievements = newAchievements,
                newLevelUnlocked = newLevelUnlocked
            )
        }
    }

    private suspend fun checkJourneyAchievements(): List<Achievement> {
        val stats = journeyRepository.getJourneyStatistics()

        val totalGames = gameStatsRepository.getTotalStats()?.gamesPlayed ?: 0
        val modeGamesCount = getModeGamesCount()
        val overall = gameStatsRepository.getOverallStatistics()
        val totalCorrectAnswers = overall?.totalCorrectAnswers ?: 0
        val totalScore = overall?.totalScore ?: 0
        val perfectGamesCount = gameStatsRepository.getPerfectGamesCount()
        val globalStreak = gameStatsRepository.getGlobalStreakValue()

        val dummyResult = GameResult(
            modeId = GameMode.Journey.id,
            score = 0,
            correctAnswers = 0,
            totalQuestions = 0,
            timeSpent = 0L
        )

        return achievementManager.checkAchievements(
            gameResult = dummyResult,
            totalGamesCount = totalGames,
            modeGamesCount = modeGamesCount,
            totalCorrectAnswers = totalCorrectAnswers,
            streak = globalStreak,
            perfectGamesCount = perfectGamesCount,
            totalScore = totalScore,
            journeyLevelsCompleted = stats.levelsCompleted,
            journeyStarsEarned = stats.starsEarned,
            journeyWorldsCompleted = stats.worldsCompleted,
            journeyPerfectLevels = stats.perfectLevels
        )
    }

    private fun dismissAchievements() {
        val currentState = _state.value as? JourneyState.Content ?: return
        _state.value = currentState.copy(newAchievements = emptyList())
    }

    private suspend fun getModeGamesCount(): Map<String, Int> {
        return GameMode.allModes.associate { mode ->
            mode.id to gameStatsRepository.getGamesCount(mode.id)
        }
    }

    private fun resetProgress() {
        viewModelScope.launch {
            journeyRepository.resetProgress()
            loadProgress()
        }
    }

    private fun resetToContent() {
        viewModelScope.launch {
            val progress = journeyRepository.getProgress()
            _state.value = JourneyState.Content(
                progress = progress,
                levels = LevelConfig.getAllLevels()
            )
        }
    }

    fun playClickSound() {
        soundPlayer.playClick()
    }

    fun playWin() {
        vibrationManager.vibrateLong()
        soundPlayer.playWin()
    }

    fun onAnswer(isCorrect: Boolean) {
        if (isCorrect) {
            soundPlayer.playCorrect()
            vibrationManager.vibrateCorrect()
        } else {
            soundPlayer.playWrong()
            vibrationManager.vibrateWrong()
        }
    }
}