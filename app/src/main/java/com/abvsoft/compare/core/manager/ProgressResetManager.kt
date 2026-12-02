package com.abvsoft.compare.core.manager

import com.abvsoft.compare.core.util.AchievementManager
import com.abvsoft.compare.domain.repository.GameStatsRepository
import com.abvsoft.compare.domain.repository.JourneyRepository
import javax.inject.Inject
import javax.inject.Singleton
import kotlinx.coroutines.NonCancellable
import kotlinx.coroutines.withContext

/**
 * Полный сброс игрового прогресса.
 *
 * Диалог в настройках обещает, что «все данные о ваших играх будут удалены»,
 * поэтому здесь перечислены все хранилища игровых данных:
 *  - результаты игр (таблица game_results);
 *  - глобальная серия;
 *  - достижения;
 *  - прогресс «Путешествия» (уровни и звёзды).
 *
 * Сознательно НЕ трогаем:
 *  - настройки (звук, музыка, вибрация, язык) — это предпочтения, а не данные игр;
 *  - решения по диалогу оценки (rated / never_show) — это выбор пользователя;
 *  - кэш вопросов в БД — это контент, он пересоздаётся из assets сам.
 */
@Singleton
class ProgressResetManager @Inject constructor(
    private val gameStatsRepository: GameStatsRepository,
    private val achievementManager: AchievementManager,
    private val journeyRepository: JourneyRepository
) {

    /**
     * Сбрасывает всё перечисленное выше.
     *
     * NonCancellable здесь не случайность: сброс запускается из viewModelScope
     * экрана настроек, и если пользователь уйдёт с экрана сразу после
     * подтверждения, обычная корутина отменится на середине — часть данных
     * осталась бы нетронутой. Разрушительная операция должна доходить до конца.
     */
    suspend fun resetAll() = withContext(NonCancellable) {
        gameStatsRepository.clearAll()
        gameStatsRepository.resetGlobalStreak()
        achievementManager.clearAll()
        journeyRepository.resetProgress()
    }
}
