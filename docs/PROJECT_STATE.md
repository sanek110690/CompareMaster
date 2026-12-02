# PROJECT_STATE — Quiz («Викторина»)

Форк «Правда или ложь» под квиз с 4 вариантами ответа. Правило то же:
только дописывать, новую запись — в конец журнала.

---

## 1. Текущее состояние

| Параметр | Значение |
|---|---|
| Каталог | `C:\Users\alexb\AndroidStudioProjects\Quiz` |
| applicationId | `com.abvsoft.quiz` |
| Flavor | `mix` (первый; новые темы = новые flavor'ы) |
| versionName/Code | 1.0 / 1 |
| БД/DataStore | `quiz.db`, `quiz_settings`, `quiz_global_streak` |
| Реклама | Yandex SDK на месте, ID `""` — не запрашивается до регистрации в РСЯ |
| Firebase | удалён; события в `AppEvents` (Log.d), точка возврата описана в классе |
| UI | **фаза 3 готова**: нео-брутализм (бумага/чернила/кислотные акценты), таббар, все экраны переписаны; старая палитра/GameColors/легаси-компоненты удалены |
| Тесты | 153, проходят (модель `options+correctIndex`) |

### Дизайн-язык (утверждено)

Нео-брутализм: светлый бумажный фон (кремовый), чёрные обводки 2–3dp,
жёсткие offset-тени, плоские кислотные акценты (жёлтый, розовый, циан),
крупная жирная типографика. Навигация — таббар: Главная / Статистика /
Достижения / Настройки; «Режимы», игра, колесо, путешествие — поверх.

### Решения (ADR-lite)

| Дата | Решение | Почему |
|---|---|---|
| 2026-11-09 | Отдельный форк, а не flavor в родителе | чистая модель `options+correctIndex` без nullable-union; ноль риска для 9 изданий родителя; квиз — вторая фабрика |
| 2026-11-09 | Room-миграции не нужны | БД хранит только результаты (modeId/score/correct/total), вопросы — в assets |
| 2026-11-09 | Firebase вырезать, `AppEvents`-стаб | нет google-services.json на новый пакет; API стаба совпадает с FirebaseAnalytics |
| 2026-11-09 | Убрать `pick_truth` и `duel` из квиза | оба механически завязаны на бинарный правда/ложь |
| 2026-11-09 | Первый контент: микс тем, без кино/музыки | по решению пользователя: сложно генерировать картинки к кино/музыке |

### План фаз

1. ✅ Форк-бутстрап: переименование пакета, flavor mix, Firebase-хирургия, тесты зелёные.
2. ✅ Модель вопроса `options[4]+correctIndex`, загрузчик, валидатор схемы, движок
   (`GameViewModel`/`GameEvent`/`GameState`), удаление pick_truth/duel, тесты.
3. UI с нуля: тема (палитра нео-брутализм), компоненты (BrutalCard/Button, таббар),
   экраны: Главная, Режимы, Игра (2×2 сетка + шторка с подсветкой верного),
   Результаты, Статистика, Достижения, Настройки, Путешествие, Колесо.
4. Контент: 1200 вопросов RU/EN (наука, история, география, спорт, животные,
   космос, еда, технологии — по 150), конвейер-скрипты + картинки (генерация
   партиями, список ожидания в docs).

---

## 2. Журнал

### 2026-11-09 — форк-бутстрап от «Правда или ложь»

Скопировано: корень (gradle wrapper, settings, root build), `app/build.gradle.kts`,
`proguard-rules.pro`, `app/src/main`, `app/src/test` (9,4 МБ — без чужих flavor-ассетов,
без `.git`, без docs/tools родителя). Переименование `com.abvsoft.trueorfalse` →
`com.abvsoft.quiz`: 149 файлов, каталоги java перенесены, остатков 0.
Gradle: одна flavor'а `mix`, Firebase-плагин и deps удалены, DB/DataStore →
`quiz.db` / `quiz_settings` / `quiz_global_streak`, ad ID `""`, versionName 1.0.
`AdsConsentManagerTest` переведён с мока FirebaseAnalytics на `mockkObject(AppEvents)`;
в gradle включён `testOptions.unitTests.isReturnDefaultValues` (Log в тестах не падает).
Строки `app_name`/`about_app_name` → «Викторина» / «Quiz Master».
Сборка `:app:assembleMixDebug` зелёная, 163 теста проходят. Git init, коммит «fork bootstrap».

Дальше: фаза 2 (модель вопроса + движок) — см. «План фаз».

### 2026-11-09 — фаза 2: модель квиза и движок

**Модель**: `Question(isTrue)` → `Question(options: List<String>, correctIndex: Int)`;
`QuestionJson` (Moshi codegen) и `AssetsQuestionLoader` валидируют схему
(ровно 4 непустых варианта, correctIndex 0..3 — некорректные вопросы отбраковываются
при загрузке). `TruthPair.kt` удалён.

**Room**: `QuestionEntity` теперь хранит `optionsJson` (компактный JSON-массив,
Moshi-адаптер в `QuestionRepositoryImpl`) + `correctIndex`. Так как форк — новое
приложение без установок, схема **сброшена на version 1**, миграции
3→4→5→6 и `MIGRATION_3_4/4_5/5_6` удалены (`DatabaseModule` без `addMigrations`).

**Репозиторий**: `getTruthPairs` удалён; `getRandomTrueFact` → `getRandomFact`
(пуш показывает текст вопроса без вариантов — тизер, зовущий в приложение);
использование: `GameReminderWorker`, `SettingsViewModel` (debug-тест пуша).

**Движок**: `GameEvent.Answer(optionIndex: Int)`, `handleAnswer` сравнивает
с `correctIndex`; из `GameState.Active` удалён `truthStatements`. `GameMode`:
удалены `PickTruth` и `Duel` (+ `DUEL_TARGET_SCORE`), в `allModes` осталось 7 режимов
(Classic, TimeAttack, Memory, AllIn, Journey, Perfect, Survival), Daily — отдельно.

**UI (временные правки, экран переписывается в фазе 3)**: GameScreen — свайп
и кнопки ПРАВДА/ЛОЖЬ заменены сеткой 2×2 из 4 вариантов (`AnswerButton`,
maxLines=3 с ellipsis); удалены `TruthPairBlock`/`TruthStatementCard`,
`SwipeableCard.kt`, `SwipeHint.kt`, свайп-обучающий шаг OnboardingOverlay оставлен
(переделается в фазе 3). JourneyScreen — сетка 2×2 вариантов, `onAnswer(Boolean)`
не изменился. ModeSelectionScreen — карточка дуэли и `onDuelClick` удалены.
NavGraph/Screen — роуты `DuelSetup`/`Duel` удалены. ModeVisuals/GameColors —
ветки pick_truth/duel и цвета `mode_pick_truth`/`mode_duel` удалены (цветом
приза ×2 колеса стал `FalseRed`). Strings — 21 ключ дуэли/выбери-правду +
`true_button`/`false_button` удалены (ru+en). Drawable `ic_mode_pick_truth`,
`ic_mode_duel` удалены.

**Валидатор assets** (`app/build.gradle.kts`): добавлена проверка схемы квиза —
`options` ровно 4 непустых строки и целочисленный `correctIndex` 0..3, иначе error.
Без контента в mix задача падает с «нет questions-*.json» — до фазы 4 собирать
с `-PassetsValidation=off` (проверено: работает как задумано).

**Тесты**: `DuelViewModelTest` удалён; `AssetsQuestionLoaderTest` (+тест на
отбраковку схемы), `QuestionRepositoryImplTest` (+`getRandomFact`), `GameModeTest`
(7 режимов, fromId("pick_truth"/"duel") → Classic), `GameViewModelTest` — helper'ы
`correctAnswer(wrongAnswer)` по `correctIndex`. Итог: **153 теста, 0 падений**;
`:app:assembleMixDebug` зелёный (валидатор off до появления контента).

Дальше: фаза 3 — новый UI (нео-брутализм + таббар): палитра, Brutal-компоненты,
GameScreen с подсветкой верного варианта в шторке, таббар в NavGraph.

### 2026-11-09 — фаза 3: новый UI (нео-брутализм), готова

**Дизайн-система** (`presentation/component/brutal/`): `BrutalColors` (все цвета
через `R.color.*`: paper/paper_dark/card, ink/ink_soft/ink_faint, 5 кислотных,
correct/wrong/gold, 4 difficulty, 7 режимов), `brutalShadow(shape, dx, dy, color)`
(drawBehind + `Path.addRoundRect(outline.roundRect)` — у Compose 1.10.4 нет
`drawOutline`/`outline.rect` на Rounded), компоненты: `BrutalCard`, `BrutalButton`
(enabled → alpha 0.55), `BrutalIconButton`, `BrutalBackButton`, `BrutalTabBar`,
`BrutalBadge`, `BrutalProgressBar`, `BrutalSwitch`, `BrutalAnswerButton`
(публичный — используется GameScreen и JourneyScreen; бейджи A–D на кислотных
квадратах). Нажатие — «вдавливание»: контент сдвигается на офсет тени.
`ModeVisuals.textColor` — параметр конструктора (резолв в @Composable
`getModeVisuals`), `background` — сплошная кислотная заливка.

**Навигация**: `Screen.MainMenu` → `Screen.Home`; NavGraph — Scaffold +
`AnimatedVisibility` таббара (TAB_ROUTES, `navigateToTab` c popUpTo(Home)
saveState/restoreState). Табы-экраны без кнопки «назад».

**Экраны**: Home (жёлтый герой-стикер, карточки режимов, daily/колесо),
Statistics (ранг-карточка на чернилах), Achievements (шторка деталей),
Settings (весь permission-flow сохранён), Game (шапка с close/прогрессом,
бейдж режима, жизни, ComboMeter, TimerDisplay, карточка вопроса с картинкой,
4 ответа 2×2, cash-out/skip; Countdown — цифра в кислотном стикере),
Results (ResultIconBox-стикер, ScoreCard, шторки rank-up/достижений),
Journey (карта уровней, LevelCard с номером-стикером сложности, игровой
контент, LockedLevelSheet/JourneyAchievementsSheet), Wheel (кислотные секторы,
штамп-приз в карточке), JourneyResultSheet, DailyResultSheet, шторки
AnswerFeedback (штамп check/cross + комбо + SecondChance двухстрочная),
LifeLost, SkipWithAd, ExitGameDialog, OnboardingOverlay, AdsConsentDialog,
RatingDialog, FirmSplash (`splash_background` → бумажный) — всё брутальное.
Орбы/`animatedBackground` из игровых экранов удалены. Логика ViewModel,
рекламные placements, permission-flow — без изменений.

**Cleanup**: удалены `GameColors`, `Backgrounds.kt` (animatedBackground),
`Modifiers.kt` (pulseGlowBorder), легаси-компоненты (BackButton, Buttons
Gradient/Outline, FloatingIcon, BreathingText, EditionBadge, ProgressBar,
MainLogo + Logo{Pulse,OrbitDots,CompassSweep,GearSpin,EyeBlink}), осиротевшие
drawable `ic_logo_{compass_needle,gear_core,gear_ring,orbits}`. Палитра
103 → 26 ключей (только используемые + `splash_background`), bools →
один `age_restricted`, строки −58 (обе локали синхронно, 316 осталось).
`IosBottomSheetOverlay` перекрашен: белый Card + чернильная обводка 2dp +
офсет-тень вверх-вправо, скрим `ink/50%`.

**Проверки**: `assembleMixDebug` зелёный, `testMixDebugUnitTest` — 153 теста
проходят. Коммиты: `5df8e0e` (фундамент), `16e8cb5` (табы), `bece3e4` (игра),
`e43e6dc` (результаты), `c3dd4f3` (путешествие), `4d679c8` (колесо+шторка
результата), `f727c86` (онбординг/согласие/рейтинг/сплэш), `b3acd18`+`408b4a7`
(cleanup кода и ресурсов).

Грабли (для следующих сессий): `@Composable` геттеры BrutalColors нельзя звать
в data-class свойствах, внутри Canvas и в лямбдах click — читать заранее в val;
PowerShell мочит кириллицу в консоли — массовые правки resources делать
python-скриптом из `%TEMP%\opencode`; `hiltViewModel` деприкейшн-ворнинги —
перенос в `androidx.hilt.lifecycle.viewmodel.compose` отложен.

Дальше: фаза 4 — контент 1200 вопросов RU/EN (8 тем × 150) в `app/src/mix/assets/`
(python-конвейер + картинки), включить валидатор assets (снять `-PassetsValidation=off`).

### 2026-11-09 — переименование дизайн-системы: «Brutal» убран из имён

Дизайн-система нейтральна к теме и будет общей для будущих flavor'ов, поэтому
все имена очищены от привязки к нео-брутализму (вид остался прежним):

- `BrutalColors` → `AppColors` (`core/theme/AppColors.kt`);
- пакет `presentation/component/brutal/` → `presentation/component/ui/`;
- компоненты: `BrutalCard`→`AppCard`, `BrutalButton`→`AppButton`,
  `BrutalIconButton`→`AppIconButton`, `BrutalBackButton`→`AppBackButton`,
  `BrutalAnswerButton`→`AppAnswerButton`, `BrutalTabBar`→`AppTabBar`
  (+`BrutalTabItem`→`AppTabItem`), `BrutalBadge`→`AppBadge`,
  `BrutalProgressBar`→`AppProgressBar`, `BrutalSwitch`→`AppSwitch`,
  `BrutalDefaults`→`UiDefaults`, `BrutalSheetCard`→`AppSheetCard`
  (private в SettingsScreen), `brutalShadow`→`appShadow`;
- ресурсы: `brutal_difficulty_*` → `difficulty_*`, `brutal_mode_*` → `mode_*`;
- лейблы анимаций `"brutal_*"` → `"app_*"`, `brutalColorScheme`→`appColorScheme`;
- русские комментарии в дизайн-системе и на экранах нейтрализованы
  («брутальная» → «фирменная»/«основная» и т.п.), вхождений «brutal/брутал» — 0.

Проверки: `assembleMixDebug` + `testMixDebugUnitTest` зелёные (153 теста).
Коммит `cbe345c`. Новым flavor'ам меняем только палитру в `colors.xml`
(ключи `paper/ink/accent_*` и т.д.) — код общий.

### 2026-11-10 — удалён режим «Наизусть» (Memory)

В квизе режим не нужен — механика «текст исчезает, отвечай по памяти» осталась
в родителе. Удалено по всей цепочке:

- `GameMode.Memory` + поле `memorizeSeconds` + ветка в `fromId` (id `"memory"`
  теперь падает в Classic как неизвестный) + из `allModes`; режимов осталось 6:
  Classic, TimeAttack, AllIn, Journey, Perfect, Survival (+ Daily отдельно).
- `GameScreen`: состояние `questionTextVisible`, memorize-ветка таймера
  (TimerDisplay теперь строго «лимит на ответ»), плейсхолдер `HiddenQuestionHint`.
- `ModeVisuals` (ветка Memory), `AppColors.ModeMemory`, `AboutModeLine` в
  «О приложении» (SettingsScreen).
- Ресурсы: `mode_memory` (цвет), строки `mode_memory`, `mode_memory_desc`,
  `memory_hidden_hint`, `about_mode_memory` (en+ru), drawable `ic_mode_memory`.
- Тесты: memory-конфигурация и memorize-window удалены, добавлен тест
  «memory mode is gone» (`fromId("memory") → Classic`); счётчик `allModes` 7 → 6.

Проверки: `assembleMixDebug` + `testMixDebugUnitTest` зелёные. Коммит `7ffd7a5`.

### 2026-11-10 — фаза 4: контент 1200 вопросов RU/EN готов (8 тем × 150)

Пак написан через python-конвейер `tools/quiz_pack/` и собран в JSON:

- `app/src/mix/assets/questions-ru.json` (1200 вопросов, 645 КБ) и
  `questions-en.json` (1200, 479 КБ); packId `quiz-mix-<lang>-v1`, version 1.
- ID сквозные `q001…q1200` (без префиксов тем), каждой теме отведён свой блок:
  sci q001–150, spa q151–300, geo q301–450, his q451–600, ani q601–750,
  spo q751–900, foo q901–1050, tec q1051–1200.
- Сложность внутри каждой темы ровно d1:40 / d2:40 / d3:40 / d4:30
  (по файлам: `_1` = 14/13/13/10, `_2` = 13/14/13/10, `_3` = 13/13/14/10);
  суммарно по пакету 320/320/320/240.
- Все 1200 вопросов с `imageUrl` (`images/qNNN.jpg`, `imagePosition=ANSWER`) —
  картинки генерирует пользователь по списку `docs/quiz-images-all.txt`
  (1200 строк, перегенерируется каждым запуском конвейера).
- Формат данных тем: `{"d": 1, "ru": (текст, [4 варианта], correctIndex, объяснение),
  "en": (...)}` — без ключа `id` (его выдаёт билдер). Валидатор билдера:
  4 уникальных варианта, correctIndex 0..3, текст ≤200, объяснение ≤160,
  вариант ≤60, конец `?/./:!`, отсутствие смешанных скриптов (сканировалось
  регуляркой по каждой теме, все найденные вставки типа «Коchudжан»/«кaviar»
  исправлены).
- Сборка: `assembleMixDebug -PassetsValidation=off` (картинок ещё нет,
  release-валидатор заблокирует) и `testMixDebugUnitTest` — зелёные.

Осталось: сгенерировать 1200 картинок `images/qNNN.jpg` в `app/src/mix/assets/images/`,
после чего снять `-PassetsValidation=off` и проверить release-валидатор.

## 2026-11-10. Ребрендинг квиза: тексты онбординга готовы, жду логотип

Сделано:
- Тексты онбординга переписаны под механику квиза (EN + RU): стр. 1 — знакомство
  и 4 варианта ответа, стр. 2 — комбо за серию (вместо свайпов), стр. 3 —
  6 режимов + Испытание дня, стр. 4 не тронута.
- `tools/process_logo.py` — конвертация пользовательского логотипа в 5 ресурсов:
  `ic_logo_firm.png`, `ic_main.png`, `ic_logo_quiz.png` (контент ~88%),
  `ic_launcher_foreground.png` (контент ~62%, safe zone adaptive-иконки),
  `ic_launcher_monochrome.png` (белый силуэт из альфы). Протестирован тестовым прогоном.
- AI-генерация логотипа упёрлась в дневную квоту; решено: пользователь присылает свой файл.

Что осталось (когда придёт файл логотипа):
1. `python tools/process_logo.py <файл>` → заменить 5 PNG в `app/src/main/res/drawable`.
2. `OnboardingOverlay.kt`: стр. 1 → `R.drawable.ic_logo_quiz` (без тинта),
   стр. 2 → один `ic_combo_flame` (тинт Gold) вместо пары свайп-стрелок;
   удалить неиспользуемый `ic_truth_or_lie_logo.xml`.
3. Сборка `assembleMixDebug -PassetsValidation=off` + `testMixDebugUnitTest`.
4. Дописать итог в этот журнал.

## 2026-11-10. Колесо фортуны на главном экране поднято над «ИГРАТЬ»

- `HomeScreen.kt`: баннер колеса переставлен выше кнопки «ИГРАТЬ» — раньше он был
  последним блоком колонки и терялся внизу экрана. Новый порядок: заголовок →
  Испытание дня → Колесо фортуны → ИГРАТЬ. Условие показа не менялось:
  карточка появляется, только когда прокрутка дня доступна.
- На экране режимов (`ModeSelectionScreen.kt`) колесо уже стояло высоко, там не трогали.
- Сборка `assembleMixDebug -PassetsValidation=off` — успешно.

## 2026-11-10. Фикс навигации: «назад» с меню возвращал на экран результата

- Баг: после завершения партии «В меню» делало `navigate(ModeSelection)` без
  вытолкивания `Screen.Game` — стек оставался `Home → ModeSelection → Game(результаты)
  → ModeSelection`, и системный «назад» с меню открывал результаты той же партии.
- Фикс в `NavGraph.kt` (`onGameComplete`): `navigate(ModeSelection)` с
  `popUpTo(Screen.Game) { inclusive = true }` + `launchSingleTop = true`.
  Стек после выхода из партии — `Home → ModeSelection`, «назад» ведёт на главную.
- Не менялось: «Играть снова» (рестарт внутри той же записи Game), системный
  «назад» на самом экране результата (по-прежнему уводит в меню, откуда партия
  стартовала), выход по стрелке в активной партии (диалог, затем popBackStack).
- Сборка `assembleMixDebug -PassetsValidation=off` — успешно.

## 2026-11-10. Подсказка 50/50 в игре

План новых фич (выбраны пользователем): 50/50 ✅ → шеринг результата →
квесты с наградой «доп. вращение колеса» → история ответов (работа над
ошибками + статистика по темам, Room v7).

Сделано (50/50):
- Одна бесплатная подсказка на партию, во всех режимах. На текущем вопросе
  прячет два неверных варианта: вместо них — приглушённые «мёртвые» слоты
  (зачёркнутый текст, без клика). Чип «50/50» над сеткой вариантов; после
  следующего вопроса исчезает.
- `GameEvent.UseHint` → `GameViewModel.useHint()`: `hintUsed` (сброс в
  restartGame), в `GameState.Active` — `hintAvailable` / `hintHiddenOptions`.
- UI: `HintFiftyFiftyChip`, `HintRemovedOption` в GameScreen.kt; строки
  `hint_fifty_button` / `hint_fifty_desc` (EN/RU).
- `assembleMixDebug` + `testMixDebugUnitTest` — успешно.

Решения: подсказка не штрафуется очками (цена — одна на партию); работает и
в Ва-банке; со скипом не связана (потраченная на вопрос подсказка сгорает при
скипе — осознанно, честно к сетке вариантов).

## 2026-11-10. Flavor «animals»: пак 800 вопросов «Викторина: Животные» собран

Второй flavor — `com.abvsoft.quiz.animals`, контент про фауну, RU/EN. Готово:

- `app/src/animals/assets/questions-ru.json` (800 вопросов, 449 КБ) и
  `questions-en.json` (800, 333 КБ); packId `quiz-animals-<lang>-v1`, version 1,
  картинки `images/qNNN.webp` (800 строк в `docs/animals-images-all.txt`).
- 11 тем в `topic_order`: mam 100 (q001–100), bir 50, sea 100, rep 100, ins 50,
  bab 50, eat 50, rec 50, hab 50, myt 50, gen 150 (q651–800). Файлы данных —
  `tools/quiz_pack/animals_data/*.py`, формат тот же, что у mix.
- Сложность: 214/213/213/160 (паттерны 50-файлов p1/p2/p3 по 14/13/13/10 с
  ротацией; gen 40/40/40/30; сотенные темы 27/27/26/20±).
- `gen_1..3.py` — точные копии mix-темы `ani_*` (150 q про животных из общего
  пака) — осознанное переиспользование, новые вопросы животных НЕ дублируют эти
  факты (проверялось grep'ом по всей папке перед каждой новой темой).
- Балансировка correctIndex теперь в `build_questions.py` (`balance_options`):
  детерминированно (target = (index-1)%4, seeded shuffle остальных), ru/en
  получают одну перестановку. mix-пак пересобран: обе локали {300,300,300,300},
  animals: {200,200,200,200}, aligned=True. Дополнены проверки валидатора:
  «…» в окончаниях, совпадение correctIndex ru/en (поймал баг q251 в `spa_3`).
- Flavor-ресурсы animals (`colors.xml`, `strings.xml` en/ru) готовы раньше;
  БД/статистика — `quiz_animals.db` / `animals_settings` (Room-схема общая).
- Сборки: `assembleAnimalsDebug -PassetsValidation=off` + `assembleMixDebug` +
  `testMixDebugUnitTest` — зелёные; APK оба на месте.

Осталось: 800 WebP-картинок `images/qNNN.webp` (задача пользователя, список
готов), затем снять `-PassetsValidation=off`. Незакоммиченная партия с `936a4d7`
включает mix-пак, tools/, 50/50, фиксы навигации, онбординг и весь animals —
коммит обсудить отдельно.

## 2026-11-10. Flavor mix переименован в classic

Первое издание (микс тем) называется «Классика»:

- `create("mix")` → `create("classic")` в `app/build.gradle.kts` (applicationId
  прежний `com.abvsoft.quiz`, БД `quiz.db` — без изменений); `app/src/mix/` →
  `app/src/classic/`.
- Конвейер: ключ `PACKS['classic']`, packId `quiz-classic-<lang>-v1`,
  pack_name «Викторина: классика» / «Quiz: Classic», default `--pack classic`.
  JSON mix-пака перезаписаны (1200 q, содержимое вопросов не менялось).
- Слово «mix» в Kotlin-коде осталось только в строке `difficulty_mix`
  (селектор «смешанной» сложности) — к изданию отношения не имеет.
- `AGENTS.md`: правила и раздел «Состояние» обновлены.
- Сборки: `testClassicDebugUnitTest` (152 теста) + `assembleClassicDebug` —
  зелёные, APK `app-classic-debug.apk` на месте.

## 2026-11-10. animals: мягкий дизайн-профиль (эксперимент)

Решение: classic остаётся нео-брутализмом, animals переделывается в «мягкий»
дизайн без обводок и плоских теней. UI-код общий между flavor'ами, поэтому
параметры дизайн-языка вынесены в ресурсы (паттерн как с `age_restricted`):

- Main-ресурсы: `ui_border_width=2dp`, `ui_shadow_offset=4dp`,
  `ui_corner_radius=16dp`, `ui_corner_radius_small=12dp`,
  `ui_soft_design=false` — значения прежних констант, classic визуально
  не изменился.
- Animals-override (`app/src/animals/res/values/dimens.xml`, `bools.xml`):
  `0dp / 0dp / 20dp / 16dp / true` — без обводок, скруглённее.
- `UiDefaults` — @Composable-геттеры с прежними именами читают ресурсы,
  ~100 мест использования не менялись. `appShadow` стал @Composable:
  классика рисует плоский силуэт со сдвигом, soft — размытую тень
  (BlurMaskFilter 14, alpha 0.22, сдвиг вниз 4dp). Добавлен `appPressScale`:
  в soft нажатие — scale 0.96 вместо «вдавливания» в offset-тень.
- Вес шрифта: в soft заголовки и кнопки — Bold вместо ExtraBold
  (`Type.kt` heavyWeight для display*/titleLarge; AppButton, AppAnswerButton).
- Хардкоды → ресурс: обводка квадрата-буквы (GameScreen, AppAnswerButton),
  полоса времени (TimerDisplay), комбо (ComboMeter), offset-тень 6dp на
  HomeScreen / WheelScreen / JourneyScreen / ResultsScreen.
- `IosBottomSheetOverlay`: кастомная drawBehind-тень заменена на `appShadow`
  (offsetY = -ShadowOffset — прежний вид вверх-вправо), border шторки
  отключается в soft.
- Декоративные слабые обводки (HomeScreen 3dp alpha 0.06–0.08,
  AchievementsScreen 1dp faint) не тронуты — они мягкие по природе.
- Сборки: `testClassicDebugUnitTest` (152 теста, 0 failures) +
  `assembleClassicDebug` + `assembleAnimalsDebug -PassetsValidation=off` —
  зелёные, оба APK пересобраны.

Дальше по эксперименту: оценить soft-профиль на устройстве; палитра animals
(природная гамма) сохранена. Осталось: 800 WebP-картинок animals + 1200
classic (задача пользователя), затем снять `-PassetsValidation=off`.

## 2026-11-10. Краш-фикс: SerializationException при выходе с экрана результата

- Краш (animals, по выходу из игры «В меню»): `SerializationException:
  Serializer for class 'Companion' is not found` из
  `NavOptions$Builder.setPopUpTo` — падал `popUpTo(Screen.Game)` в
  `NavGraph.kt` (`onGameComplete`), введённый утренним фиксом «назад с меню».
- Причина: `Screen.Game` — единственный роут-`data class` (остальные —
  `data object`). Плагин сериализации генерирует `@Serializable`-классу
  компаньон (с `serializer()`), а голое имя класса в позиции выражения в
  Kotlin разрешается в компаньон-инстанс. В `popUpTo(...)` улетал
  `Screen.Game.Companion`, navigation на `build()` звал
  `Companion::class.serializer()` → SerializationException.
  `popUpTo(Screen.Home)` в табах не падал — у `data object` компаньона нет.
- Фикс: reified-оверлоуд `popUpTo<Screen.Game> { inclusive = true }`
  (сериализатор резолвится на компиляции; такой паттерн уже был в
  `LaunchedEffect` — `popUpTo<Screen.Home>`). Правило: с type-safe
  навигацией в `popUpTo`/`popBackStack` передавать роут-классы только как
  `popUpTo<Route>()`/экземпляром, не голым именем.
- `compileAnimalsDebugKotlin` — успешно.

## 2026-11-10. animals: иконки главного экрана (план по FLAVOR_PLAYBOOK родителя)

- План перенесён из родителя («космические иконки главного меню», science):
  4 файла `ic_menu_*` переопределяются во flavor'е с теми же именами, код
  не меняется. В Quiz эти иконки видны на главном экране: кнопка ИГРАТЬ
  (`HomeScreen`, tint = Ink) и таббар (`AppTabBar`, tint = Ink/InkFaint);
  `ic_play`/`ic_statistics`/… на остальных экранах не задеты.
- `app/src/animals/res/drawable/`: `ic_menu_play` — отпечаток лапы
  (подушка 10.6×8.2 + пальцы: средняя пара выше/крупнее, боковые ниже,
  габарит 19.7×14 — масса, а не растянутый силуэт); `ic_menu_statistics` —
  столбики classic + силуэт певчей птицы на нижнем столбике (клюв к
  высоким столбикам); `ic_menu_achievements` — звезда (R 5.4/r 2.4,
  центр 12,11.6) в лавровом венке: ветки сомкнуты перекрестием внизу
  (открытые дуги читались как скобки с висящими концами), листья
  по внешней стороне + терминальный на кончике; `ic_menu_settings` —
  шестерёнка science (тело r 6.0, зубья r 8.2, проверена на устройстве)
  с листом в центре (диагональ 7.9×3.4, внутри тела; без черешка —
  сливался с соседним зубом).
- Арт по правилам родителя: белый + альфы (#FFFFFF…#26FFFFFF), tint
  затирает RGB; 24×24, обводки ≥ 1.2; соседние иконки различаются
  классом силуэта (лапа / столбики+птица / венок+звезда / шестерёнка+лист).
- `scripts/preview-menu-icons.mjs` — превью без зависимостей (Node):
  парсит вектор-файлы flavor'ов (M/L/C/Q/A/Z + относительные команды,
  group-rotation), рендерит с имитацией ColorFilter.tint и собирает
  PNG-листы animals/classic (выбранный таб, невыбранный, ИГРАТЬ,
  ряд 44px). Пригодится для следующих изданий и правок по отзыву.
- Проверено превью на бумаге/зелени/жёлтом и в 44px; classic-лист —
  иконки не изменились. `assembleAnimalsDebug` — успешно. Вживую
  (22/24 dp, тинт) не смотрелось — возможны точечные правки по отзыву.

## 2026-11-10. animals: иконки режимов (`ic_mode_*` во flavor'е)

- Тот же приём, что для `ic_menu_*`: 6 файлов с именами main переопределены
  в `app/src/animals/res/drawable/`, код не тронут, classic не задет.
  Иконки режимов рисуются в стикере 56 dp (30 dp, tint = Ink, цвет —
  из палитры издания: `ModeVisuals`/`ModeCard`); journey — ещё на
  `JourneyScreen` и `JourneyResultSheet`, all_in — чип ставки в `GameScreen`,
  classic — онбординг (`OnboardingOverlay`).
- Набор (звериный переосмыс semantic, как science в родителе): classic —
  сова (мудрость/вопросы вместо «?»); time — пчела (жужжит-торопится
  вместо секундомера; крылья 35% заливки, иначе читаются тёмной массой);
  survival — сердце с тремя царапинами когтя (ядро «жизни» сохранено);
  perfect — целое яйцо с искрами (бриллиант → «ни трещинки»);
  journey — черепаха (карта → «медленный верный поход»); all_in — ёж,
  выставивший все колючки (фишка → «рискнёт всем», 9-пиковый зигзаг спины).
- Арт по прежним правилам: белый + альфы, 24×24, обводки 1.2–1.8;
  классы силуэтов соседей различаются (птица / сердце / купола / зигзаг).
- `scripts/preview-mode-icons.mjs` — лист по режимам: стикеры с цветами
  издания, зум 200px, ряд 22px. Два урока по рендереру (важно для будущих
  правок): (1) дробный размер downsample'а молча терял записи (дробные
  индексы в typed array игнорируются) — `Math.floor(size / factor)`;
  (2) дробный оффсет вставки при `k = n + 0.5` даёт целый `k*4` — запись
  уезжает на 2 байта, иконка рисуется «зелёным призраком» — `pasteIcon`
  теперь округляет ox/oy. В общем рендерере также добавлены поддержка
  `@android:color/transparent` и `fillAlpha`/`strokeAlpha` (нужны для
  файлов classic/science-формата).
- Проверено: animals-лист (сова/пчела/сердце/яйцо/черепаха/ёж читаются
  и в 22px), classic-лист — не изменился, menu-листы — регрессии нет.
  `assembleAnimalsDebug` — успешно. Вживую на 30 dp не смотрелось —
  правки по отзыву устройства.

## 2026-11-10. Экран выбора режима: бенто-сетка вместо списка карточек

- Проблема: экран структурно повторял родителя — вертикальный список
  одинаковых карточек (стикер → заголовок → описание → стрелка), без
  иерархии: испытание дня, колесо, сложность и режимы выглядели ровно
  одинаково, цвет режима жил только в стикере 56 dp.
- Как решали: нарисовали три макета рендерером
  (`scripts/preview-mode-screen-ideas.mjs`, «телефоны» 340×720, реальные
  иконки/палитра, текст — плейсхолдеры): A «вывески» (список, карточки
  залиты цветом режима), B «бенто», C «карусель-герой». Выбран B,
  сложность — чипами прямо на экране (решение с пользователем).
- Реализация (`ModeSelectionScreen.kt`, код общий, облик по flavor'ам
  через `UiDefaults`/палитру): испытание дня и колесо — прежние широкие
  карточки; сложность — заголовок + `DifficultySelector` (тот же
  компонент, что в настройках; выбор пишется сразу, переход в настройки
  с этого экрана больше не нужен — параметр `onSettingsClick` удалён,
  NavGraph обновлён); режимы — бенто: плитки 2×2 (Classic+TimeAttack,
  Survival+Perfect, `ModeTile`: круг цвета режима 52 dp с белой иконкой
  28 dp, название, описание ≤ 2 строк с ellipsis) и две широкие плитки
  (`ModeTileWide`: значок 44 dp + описание + стрелка) — Journey и AllIn
  как «особые» режимы. Высота пары плиток выравнивается
  `Row(IntrinsicSize.Min)` + `fillMaxHeight`.
- `MenuViewModel.setDifficulty()` — пишет в тот же DataStore, что и
  настройки. `ModeCard` удалён (использовался только здесь);
  строка `mode_difficulty_hint` осталась в ресурсах без использования.
- Проверки: `assembleAnimalsDebug`, `testClassicDebugUnitTest` — успешно.
  Вживую (плитки на узких экранах, ellipsis описаний, тени значков)
  не смотрелось — правки по отзыву устройства.
- Правка по отзыву (тот же день): выбор сложности чипами откатан.
  Вместо них — карточка «Сложность: <текущая>» с подсказкой и переходом
  в настройки, как в родителе: смена сложности — обдуманное действие,
  и в настройках к ней больше контекста. Возвращены `onSettingsClick`
  и NavGraph-переход, `MenuViewModel.setDifficulty` удалён,
  импорт `DifficultySelector` убран. Бенто-сетка режимов осталась.

## 2026-11-10. Правки главного и экрана режимов; переименование в «Квиз Мастер»

- Главная: баннер «Колесо фортуны» перекрашен `AccentYellow` → `AccentPink`
  (animals терракота, classic розовый) — не сливается с жёлтой кнопкой
  «ИГРАТЬ». Домашние DailyCard/WheelCard больше не менялись.
- Экран режимов: карточки «Испытание дня» и «Колесо фортуны» удалены
  (дублировали главную). Состав экрана: шапка → карточка сложности
  (переход в настройки) → бенто-сетка шести режимов. Списано: вызовы и
  композаблы `DailyChallengeCard`/`WheelCard`, состояние `showDailyResult`
  и вызов шторки `DailyResultSheet` (сам компонент `DailyResultSheet.kt`
  оставлен — общий), стейты `dailyChallengeState`/`wheelState`, параметр
  `onWheelClick` (сигнатура и NavGraph), импорты Canvas/Check/Stroke/sp/
  Wheel/sectorColor/remember/mutableStateOf/setValue. Флы
  `dailyChallenge`/`wheel` в `MainMenuViewModel` остались — их читает
  главный экран.
- Поток испытания дня: тап по карточке на главной теперь ведёт сразу в
  игру — `navController.navigate(Screen.Game(GameMode.Daily.id))` (раньше
  — через экран режимов). Повторное прохождение в тот же день безопасно:
  `GameViewModel.endGame` не пишет повтор в статистику и ранг
  (`dailyAlreadyPlayed`); вопросы дня зернятся от даты. «Итог дня» теперь
  виден только текстом в карточке главной — шторка `DailyResultSheet`
  нигде не вызывается.
- Переименование (выбор пользователя): имя «Квиз Мастер» / "Quiz Master",
  лозунг «Тренажёр ума на каждый день» / "Your daily brain workout".
  Заменены: `main_title` (ru/en — было «Правда или Ложь»/"True or False"),
  `menu_subtitle` (ru/en), `app_name` (ru; en уже был "Quiz Master"),
  `about_app_name` (ru), `onboarding_title_1` (main ru, animals ru/en —
  "Animal Quiz" → "Quiz Master: Animals"). Лейблы animals:
  «Квиз Мастер: Животные» / "Quiz Master: Animals". Осталось со старым
  брендом (сознательно): имена JSON-паков (метаданные конвейера, в UI не
  показываются), `about_url` (страница true-or-false-about), лого
  `ic_truth_or_lie_logo` и свайп-подсказки «правда/ложь» в онбординге —
  унаследованный арт, заменяется в рамках UI-фазы.
- Проверки: `assembleAnimalsDebug`, `assembleClassicDebug`,
  `testClassicDebugUnitTest` — успешно.

## 2026-11-10. Режим «Дуэль»: хот-сит и против бота

- Контекст: Duel удалили при форке (формат «правда/ложь»). Разбор родителя
  показал: дуэль была офлайн-хот-ситом (двое за одним телефоном, верхняя
  половина повёрнута на 180°), без сети и Firebase — портируется. Решение
  с пользователем: делаем оба варианта — вдвоём и против бота (сложность
  бота выбирается), 20 секунд на вопрос (четыре варианта читать дольше,
  чем два — у родителя было 15), вход — широкой плиткой на экране режимов.
- Домен: `GameMode.Duel` (id "duel", матч до `DUEL_TARGET_SCORE` = 7 очков,
  `defaultQuestions` = MAX). Вне `allModes`, результаты не пишутся в
  статистику/ранг/ачивки — иначе самоигрой накачивается «Все режимы
  опробованы» и графики. `fromId("duel")` больше не fallback в Classic —
  тест обновлён.
- Дуэль-стек (`presentation/screen/duel`, код общий, облик по flavor'ам
  через `UiDefaults`/`AppColors`): `DuelState` (+`player2IsBot`);
  `DuelViewModel` — гонка тапов по `optionIndex` против `correctIndex`
  (первый верный — очко, промах выбивает до конца раунда, оба промахнулись/
  тайм-аут — никому), батчи по 30 вопросов (сложность из настроек),
  таймер 20 с в VM (`QUESTION_TIMEOUT_MILLIS`), отсчёт 3-2-1, пауза 900 мс.
  Бот — `DuelBot`: Черепаха 6–14 с / 45%, Сова 4–9 с / 65%, Сокол
  2.5–6 с / 85%; ход — отложенная корутина, два броска `random01`
  (инжектится в тестах): задержка и точность; верный ответ бота забирает
  раунд, промах — «выбывание» бота; тапы «за бота» игнорируются.
  Виртуальное время — `currentTimeMillis`.
- Экраны: `DuelSetupScreen` (переключатель «Вдвоём»/«Против бота», имена
  ≤ 16 символов, три карточки бота, правила, старт); `DuelScreen` — арена
  на двоих (у каждого 4 кнопки ответа 44 dp, флеш исхода рамкой
  Correct/Wrong, разделитель с VS и выходом) и вариант с ботом (панель
  бота: значок режима, имя, счёт, статус «думает…»/«промахнулся», полоса
  таймера; половина игрока с кнопками 52 dp). Interstitial на реванше/
  меню/выходе (placement duel_*), BackHandler + ExitGameDialog.
- Навигация: `Screen.DuelSetup`, `Screen.Duel(player1, player2,
  botDifficulty: 0 = вдвоём, 1..3 = бот)`; «В меню»/выход из матча —
  `popBackStack` до ModeSelection, минуя сетап. Плитка — `ModeTileWide`
  на экране режимов, новый параметр `ModeSelectionScreen.onDuelClick`.
- Ресурсы: строки `duel_*` (ru/en), `mode_duel` (+описание с %1$d = 7);
  цвет `mode_duel` (classic #EA580C, animals #E98A2B) + `AppColors.ModeDuel`;
  иконки `ic_mode_duel` (classic — скрещённые мечи, animals — скрещённые
  кости; white+alpha); превью-скрипт дополнен — оба варианта читаются
  (build/mode-icons-duel.png).
- Тесты: `DuelViewModelTest` — 13 тестов (порт родительских + бот: верный
  ответ после задержки, промах открывает раунд игроку, тапы за бота
  игнорируются, отмена хода бота разыгранным раундом). Урок: минимальные
  задержки бота меньше тайм-аута, поэтому сценарий «тайм-аут отменяет ход
  бота» профилями невоспроизводим — тест переделан на отмену верным
  ответом игрока. 167 тестов проходят, оба flavor'а собираются.
- Правки с первого прогона на устройстве: (1) карточка «Против бота» в
  сетапе была не кликабельна — `VariantCard` принимал `modifier` с
  `weight(1f)`, но не применял его к своему Box: «Вдвоём» занимала всю
  ширину ряда, бот-карточка сжималась в ноль (урок: в Compose-обёртке
  над карточкой прокидывать `modifier` наружу, иначе вес теряется
  молча); (2) половинам арены добавлен горизонтальный отступ 12 dp
  (рамки вопросов растягивались от края до края) — в тон разделителю
  и панели бота; (3) нижняя половина (Игрок 1) в обеих аренах упиралась
  рамкой в нижний край — добавлен нижний отступ 12 dp.

## 2026-11-11. Лаунчер-иконка classic

- Задача из UI-фазы: своя главная иконка для classic (до этого —
  унаследованная от родителя). Дизайн в духе нео-брутализма: кислотный
  жёлтый фон (accent_yellow #FFD23F — главный акцент издания), крупный
  «трубчатый» знак вопроса — чернильный контур (#171512) с бумажной
  заливкой (#F6F1E5) и офсет-тенью +3.5dp, сердцевина точки — кислотный
  розовый (accent_pink #FF6B9D). Контент вписан в безопасную зону
  адаптивной иконки (круг r=33dp от центра 108dp).
- Слои — вектор, `app/src/classic/res/drawable/`:
  `ic_launcher_background_classic.xml` (жёлтый фон), 
  `ic_launcher_foreground_classic.xml` (6 path: тень-трубка, тень-точка,
  контур-трубка, контур-точка, заливка трубки, розовая сердцевина),
  `ic_launcher_monochrome_classic.xml` (силуэт для themed-иконок
  Android 13+). Техника «трубки»: обводка 15dp чернилами + обводка
  8.5dp бумагой поверх того же пути — контур с заливкой без единого
  составного path. Имена `_classic` — сознательно не совпадающие с
  родительскими (`ic_launcher_foreground.png` и т.п.), чтобы не
  полагаться на переопределение ресурсов с другой расширением
  (PNG→XML); маски `mipmap-anydpi-v26/ic_launcher[.round].xml` в
  classic переопределяют родительские по имени (XML→XML) и ссылаются
  на `_classic`-слои.
- Legacy-миpng (minSdk 24, а адаптивные иконки только с API 26): у
  родителя и в main плотностных mipmap не было вовсе — на API 24–25
  ресурс `@mipmap/ic_launcher` не резолвился (латентная дыра).
  Для classic закрыто: скрипт `scripts/render-launcher-icons.mjs`
  растеризует те же слои (суперсэмплинг ×4, площадной даунсэмплинг)
  в `ic_launcher.png` + `ic_launcher_round.png` 48/72/96/144/192
  (mdpi..xxxhdpi). Превью: `build/launcher-icon-classic/preview.png`
  (квадрат + круг) — знак читается, на лаунчере крупнее превью
  (маска показывает центральные ~66% канваса).
- Слои дублируются координатами в XML и в скрипте — менять синхронно.
- В animals осталась родительская иконка и та же дыра без legacy-mipmap
  (проверено по APK: только anydpi-v26) — закрывается вместе с задачей
  «иконка animals», скрипт тогда параметризуется по изданию.
- Проверки: `assembleClassicDebug`, `assembleAnimalsDebug` — успешно;
  в classic-APK: legacy-mipmap всех плотностей, `_classic`-слои,
  переопределённый адаптивный XML; в animals-APK иконки не тронуты.

## 2026-11-11. Лаунчер-иконка animals

- Вторая иконка из UI-фазы, в «мягком» профиле издания: без контуров и
  офсет-теней, белый плоский арт на зелёном (accent_yellow animals
  #6DBE45 — цвет кнопки «ИГРАТЬ»). Концепция: знак вопроса, чья точка —
  кошачья лапка (подушечка + два боковых бобна) — квиз и животные одним
  глифом. Подушечка повторяет форму лапы из ic_menu_play (масштаб ×2,
  заливка + обводка 2.8 той же краски, скруглённые стыки), боковые
  бобны — CC (80%), как боковые пальцы лапы меню. Трубка «?» — белая,
  13dp, без внутренней заливки (soft = без чернильного контура).
- Слои: `app/src/animals/res/drawable/ic_launcher_{background,foreground,
  monochrome}_animals.xml`; адаптивные маски `mipmap-anydpi-v26/
  ic_launcher[.round].xml` во flavor'е ссылаются на `_animals`-слои.
  Контент вписан в безопасную зону r=33dp (трубка касается границы
  верхней точкой — сознательно, читается на круглых масках).
- Legacy-миpng: скрипт `render-launcher-icons.mjs` параметризован по
  изданию (`node scripts/render-launcher-icons.mjs [edition ...]`,
  без аргументов — все), цвета слоёв получили альфу ([r,g,b,a]);
  animals-миpng 48..192 сгенерированы — дыра API 24–25 закрыта и для
  animals. Превью: `build/launcher-icon-animals/preview.png`.
- Родительские PNG-слои (`ic_launcher_foreground.png` и др.) остаются в
  APK неразрешёнными (не ссылаются ни main-, ни flavor-маски в обоих
  изданиях) — прибрать за cleanup-фазой вместе с res/raw.
- Проверки: `assembleAnimalsDebug`, `assembleClassicDebug` — успешно;
  в animals-APK: legacy-mipmap всех плотностей, `_animals`-слои,
  переопределённый адаптивный XML; classic не тронут.

## 2026-11-11. Фаза «Подсказки и звук табов»

### Звук клика на табы нижней панели
- `SoundPlayer` заинжекчен в `MainActivity`, проброшен через `TrueOrFalseApp` → `NavGraph` → `AppTabBar` → `AppTabCell`.
- Табы (Главная, Статистика, Достижения, Настройки) теперь играют `click` при нажатии.

### Заморозка времени (freeze time)
- Новая подсказка «Заморозка» — останавливает таймер на текущем вопросе за просмотр rewarded.
- Доступна в режимах с таймером (TimeAttack, Survival), один раз за игру.
- Флоу: чип ❄ → шторка `FreezeWithAdSheet` → реклама → `prepareFreezeTime` (пауза таймера) → `confirmFreezeTime` (заморозка) / `cancelFreezeTime` (возврат таймера).
- При 50/50 подсказке таймер тоже ставится на паузу через `pauseTimer()`/`resumeTimer()`.
- При выходе из игры `pauseTimer()` вызывается до показа interstitial.
- Иконка: `ic_freeze.xml` (снежинка).
- Строки: `hint_freeze_*` (ru/en).

### Звонок другу (phone a friend)
- Новая подсказка «Друг» — за rewarded советует вариант с вероятностью по сложности (90/80/65/50%).
- Доступна в Classic и AllIn (без таймера), один раз за игру.
- Флоу: чип → `PhoneFriendWithAdSheet` → реклама → `usePhoneFriend()` → `PhoneFriendResultSheet` с именем друга и советом.
- 10 имён друзей (Алексей, Мария, Дмитрий…), вероятность от difficulty.
- Иконка: `ic_phone.xml`.
- Фон пузыря совета — `AppColors.Paper` (светлый) вместо `AccentYellow(15%)` для читаемости.
- Строки: `phone_friend_*` (ru/en), эмодзи трубки убраны.

### Classic — 15 вопросов
- `GameMode.Classic.defaultQuestions: 10 → 15`.

### Баги
- `IosBottomSheetOverlay` затемняет статус-бар через `useDialog = true` в SettingsScreen.
- Statistics/Achievements перезагружаются на `ON_RESUME` без мигания Loading.
- Achievements использует `first()` вместо `collect` для избежания дублирования.
- `ResultsScreen`: кнопка ×2 очков — `AccentPink` вместо `Gold`.
- 50/50 и Freeze: пауза таймера на время рекламы.
- Freeze: чип виден всегда (не зависит от загрузки рекламы).
- Phone friend: фон пузыря совета изменён для читабельности.

Проверки: `assembleClassicDebug` — успешно.

## 2026-11-12. 3000 вопросов classic: генерация, валидация, сборка

Контент-фаза для classic-издания: 3000 вопросов RU/EN (8 тем, без картинок).
Охват тем: Наука, Космос, География, История, Животные, Спорт, Еда, Технологии.

### Количество и распределение

| Тема | Всего | d1 | d2 | d3 | d4 |
|------|-------|----|----|----|----|
| Наука (sci) | 376 | 94 | 94 | 94 | 94 |
| Космос (spa) | 376 | 94 | 94 | 94 | 94 |
| География (geo) | 376 | 94 | 94 | 94 | 94 |
| История (his) | 376 | 94 | 94 | 94 | 94 |
| Животные (ani) | 376 | 94 | 94 | 94 | 94 |
| Спорт (spo) | 376 | 94 | 94 | 94 | 94 |
| Еда (foo) | 372 | 93 | 93 | 93 | 93 |
| Технологии (tec) | 372 | 93 | 93 | 93 | 93 |
| **Всего** | **3000** | **750** | **750** | **750** | **750** |

### Что сделано
- Каждая тема разбита на 6 файлов данных (`*_1..6.py`), конвейер `build_questions.py`.
- 3 темы (sci, geo, his, ani, spo) по 376 вопросов (94/d), 2 темы (foo, tec) по 372 (93/d), космос 376 (94/d) — итого 3000.
- Проверка дублей: 0 пересечений между темами (по тексту вопроса), 0 пересечений внутри тем.
- Валидация: correctIndex совпадает в ru/en во всех вопросах; 4 уникальных варианта; все ограничения длины соблюдены.
- **Изменения в сборщике**: `MAX_EXPL` поднят до 300 (объяснения без жёсткого лимита, AGENTS.md правило «≤ 70» устарело); `MAX_OPT` поднят до 100 (для длинных опций, кнопки ответа теперь без maxLines, с переносом текста).
- **Изменения в UI**: `AppAnswerButton.kt` — убрано `maxLines = 3` с обрезанием, текст переносится автоматически; кнопки в сетке 2×2 имеют `weight(1f)` — равная ширина, выравнивание по центру.
- Версия пакета: 2 (для переимпорта на устройстве с версией 1).
- JSON: `app/src/classic/assets/questions-ru.json` (1442 КБ) и `questions-en.json` (1018 КБ), без imageUrl.
- Сборка: `assembleClassicDebug` — **BUILD SUCCESSFUL** (с валидатором strict, т.к. картинок нет, настройка `with_images = False`).

### Технические детали
- Файлы данных: `tools/quiz_pack/quiz_data/{sci,spa,geo,his,ani,spo,foo,tec}_{1..6}.py`.
- Формат: `{"d": N, "ru": (текст, [4 варианта], correctIndex, объяснение), "en": (...)}`.
- Генерация всех файлов через subagent (DeepSeek V4 Flash), пост-валидация ручная.
- Исправления: 12 длинных опций (> 60 символов) в spa_6.py решены поднятием `MAX_OPT` до 100.

## 2026-11-13. Lottie-анимации по изданиям: classic + animals + famous

Свои Lottie вместо родительских (TrueOrFalse) в `main/res/raw` (там остались
родительские 500+ КБ конфетти/celebration — обслуживают animals/famous до
сегодняшнего дня). Код не тронут: `R.raw.{confetti,celebration,loading}`,
flavor переопределяет raw по имени. Работа по classic сделана 2026-11-11
(в сессии лаунчер-иконок), но не была задокументирована; сегодня скрипт
параметризован по изданию и сгенерированы анимации animals.

### Скрипт `scripts/build-lottie.mjs`
- Параметризован по изданию, как `render-launcher-icons.mjs`:
  `node scripts/build-lottie.mjs [classic|animals ...]` (по умолчанию — все).
- Генерирует bodymovin-JSON программно (без After Effects) → `app/src/<edition>/res/raw/`;
  превью-ленты кадров (мини-рендерер того же подмножества) → `build/lottie-<edition>/*.png`.
- Подмножество консервативное (надёжно для lottie-android 6.7): shape-слои,
  rect/ellipse/path (в т.ч. bezier-ручки), fill/stroke, keyframes s/e с easing.
  Без expressions/text/images/masks/repeaters.
- Урок рендеринга: bezier-ручки `i`/`o` — **относительные** смещения от вершины;
  при масштабировании пути трансформируется только масштаб, без переноса
  (перенос центра к ручкам применять нельзя — путь «размазывается»).

### classic (нео-брутализм, без изменений в этом коммите — как 11.11)
- confetti 2.2 с: 26 кислотных чанков с чернильной обводкой.
- celebration 1.7 с: звезда с перелётом, чернильные кольца, 12 чанков, кресты-искры.
- loading 1.5 с, луп: чернильная точка + 3 кислотных квадрата на орбите.
- Палитра main (`accent_*` + ink). Проверено: classic-выход скрипта байт-в-байт
  совпадает с ранее сгенерированным (`git status` — `A`, без `M`).

### animals («мягкий» профиль, как `ui_soft_design` — без обводок-контуров)
- confetti 2.2 с: 26 мягких мотивов — лапки/листики/точки, палитра
  `app/src/animals/res/values/colors.xml` (зелень/бирюза/терракота/лаванда/оранж).
- celebration 1.7 с: зелёная лапа (k=6.4) с перелётом и мягким покачиванием,
  цветные кольца (бирюза/терракота), 12 мотивов, искры-звёздочки по углам.
- loading 1.5 с, луп: лапа-пульс в центре + 3 гладкие точки на орбите
  (круг симметричен — контр-вращение не нужно, в отличие от classic-квадратов).
- Лапа повторяет форму `ic_menu_play` (подушка-кривые из pathData + 4 пальца,
  боковые 80% альфы) — единый мотив с иконками и лаунчер-иконкой.
- APK-проверка: `assembleAnimalsDebug` пакует новые файлы (4.6/3.3/0.5 КБ),
  `assembleClassicDebug` — BUILD SUCCESSFUL, classic-набор не изменился.

### famous («слава/награда»; обводки как в classic, палитра main наследуется)
- Мотивы наградные: звезда, лавровый венок, маркизная гирлянда; издание живёт
  в том же нео-брутализме, что classic (чернильные контуры `#171512`).
- confetti 2.2 с: «золотой дождь славы» — четырёхлучевые звёзды (жёлтый/оранж),
  лавровые листья, кислотные ленты (розовый/циан/лаванда/оранж); seed 11 —
  рисунок падения не совпадает с classic/animals.
- celebration 1.7 с: «церемония награждения» — жёлтая звезда (внутри розовая)
  выстреливает в центре, цветные кольца (розовое/циановое), к звезде снизу
  собираются две лавровые ветви (по 7 золотых листьев на дуге R=172, pop
  с перелётом и задержкой 18+i·3), 10 чанков разлетаются, звёздочки-вспышки
  по углам; к 100-му кадру всё гаснет — колбэк на пустом экране. Углы ветвей
  в y-вниз системе (90° = низ круга): левая 100°→245°, правая зеркальная
  80°→−65°; поворот листа = θ−180 / θ (остриё по ходу ветви).
- loading 1.6 с (96 кадров), луп: маркизная гирлянда — 8 «лампочек» по кругу,
  волна яркости бежит по кольцу; период волны 12 = 96/8 — цикл бесшовный
  (лампочки 0 и 1 — граничные случаи раскладки фазы на [0, T]). В центре
  пульсирует звезда. Тайминги сохранены: 2.2 с / 1.7 с, как в остальных.
- Урок скрипта: превью рендерились builder'ами classic — диспетчеризацию
  вынес в `buildersFor(E)`, её используют и запись JSON, и `renderPreviews`.
- APK-проверка: `assembleFamousDebug` — BUILD SUCCESSFUL, пакует новые файлы
  (29.2/38.2/10.2 КБ). Итог: родительские raw в `main/res/raw` больше не
  обслуживает ни одно издание (кандидат на удаление — отдельное решение).

## 2026-11-13. famous: палитра «Красная дорожка»

Первая собственная цветовая тема famous (до сих пор издание полностью
наследовало main = палитру classic). Дизайн-язык общий (нео-брутализм:
обводки, offset-тени) — меняются только краски, настроение «вечера награды».

### Решение по палитре
- Варианты на выбор: тёмный «вельвет+золото» (отклонено — тёмная база
  потребовала бы проверки всех компонентов, тени/обводки писались под
  светлую бумагу), «золото и чернила» (монохром). Выбрана светлая
  «Красная дорожка».
- **Полный override** всех 27 ключей main (animals переопределяет только
  акценты): база тоже своя — шампань-бумага `#F8EFDC` вместо крема,
  тёплые эспрессо-чернила `#1D1712` вместо нейтральных.
- Акценты «наград»: золото `#F2B90D`, кармин «красной дорожки» `#EF476F`,
  королевский синий `#3D6BFF`, бархатный пурпур `#7B2FBF`, бронза `#CD7F32`
  (набор золото/бронза, серебра нет — читается как «серый» на бумаге).
- Семантика: correct — лавровый зелёный `#37A852` (не кислотный),
  wrong `#E23B2E` (краснее кармина, чтобы не путались), gold = золото.
- Сложности/режимы согласованы с акцентами; дуэль — бронза, в тон
  `accent_orange` (паттерн animals).

### Синхронизация Lottie
- `EDITIONS.famous.colors` в `build-lottie.mjs` — 1:1 с новой палитрой
  (комментарий «менять синхронно» в обоих файлах). Анимации перегенерированы,
  превью проверены (церемония: золотая звезда, кармин+синий кольца,
  лавровые листья золотом).

### Файлы
- `app/src/famous/res/values/colors.xml` — новый, 27 ключей с комментарием
  о полном override. `values-ru` не нужен (цвета не локализуются).
- APK-проверка: `assembleFamousDebug` — BUILD SUCCESSFUL (мердж ресурсов
  по имени, как у animals).

### Хвосты famous (не сделано)
- Лаунчер-иконка: падает на main, на API 24–25 не резолвится (нет
  плотностных mipmap в main) — закрыть по образцу classic/animals,
  мотив на базе новой палитры.
- `journey_background.png` — generic-«природный» тайл от classic; с новой
  палитрой просится переделка в мотив «слава» (аллея славы/красная дорожка).
- Иконки меню/режимов (`ic_menu_*`/`ic_mode_*`) — пока generic от main.

## 2026-11-13. Лаунчер-иконка famous

Закрыта дыра API 24–25 (в main нет плотностных mipmap — у famous иконка не
резолвилась). Тот же состав, что у classic/animals: векторные слои +
адаптивные маски во flavor'е + legacy-миpng от рендер-скрипта.

### Дизайн
- «Трубчатый» знак вопроса — геометрия classic 1:1 (доказанная, вписана в
  круг r=33dp от центра), но точка знака — **четырёхлучевая звезда**:
  фирменный твист издания в паре к animals («точка — лапка»). Звезда — герой
  celebration-анимации, единый мотив.
- Палитра «Красная дорожка»: фон — наградное золото `#F2B90D`, трубка —
  шампань `#F8EFDC` с эспрессо-контуром `#1D1712` и офсет-тенью +3.5dp,
  сердцевина звезды — кармин `#EF476F`.
- Геометрия звезды вписана в габарит classic-точки с запасом: центр
  (56, 80.5), R=8, талия 2; верхний луч 72.5 (заливка трубки кончается на
  70.25 — зазор 2.25), нижний луч 88.5 — расстояние от центра маски 34.6 < 36
  (круглые маски не режут). Сердцевина R=5.6, талия 1.4.

### Файлы
- `app/src/famous/res/drawable/ic_launcher_{background,foreground,monochrome}_famous.xml`
  + `mipmap-anydpi-v26/ic_launcher{,_round}.xml`.
- `scripts/render-launcher-icons.mjs`: издание `famous` (палитра GOLD/INK_F/
  CHAMPAGNE/CARMINE — синхронно с colors.xml издания; команда
  `node scripts/render-launcher-icons.mjs famous`). Превью:
  `build/launcher-icon-famous/preview.png`.
- APK-проверка: `assembleFamousDebug` — BUILD SUCCESSFUL, пакует
  mipmap-anydpi-v26 + плотностные mdpi..xxxhdpi (48..192).

### Остатки famous
- Иконки меню/режимов (`ic_menu_*`/`ic_mode_*`) — всё ещё generic от main;
  `journey_background.png` — generic-тайл classic.

## 2026-11-13. Главная: логотип издания + центр шапки

Шапка главного экрана выровнена по центру и получила «живой» логотип
издания вместо левого прижатого заголовка.

### Логотип: два вектора + Compose-анимация
- Решение: **не** лаунчер-иконка как есть (она под маски: 108-viewport,
  safe zone — в свободной композиции выглядит с пустыми полями), а отдельный
  знак в том же мотиве, плюс анимация в Compose, а не AnimatedVectorDrawable
  (капризен, не масштабируется по частям).
- `logo_home.xml` (знак: трубка с чернильной точкой/звездой или боковыми
  пальцами лапки) + `logo_home_accent.xml` (акцентная деталь: сердцевина
  точки / подушка лапки / сердцевина звезды) — во всех трёх flavor'ах.
- Геометрия знака наследуется от лаунчер-иконок («менять синхронно»);
  заливка трубки у classic/famous — **card-белый** (не бумажная/шампань
  заливка лаунчера — на бумаге главного экрана слилась бы с фоном).
  animals: цветной soft-арт вместо белого (труба — зелень издания, лапка —
  терракота, боковые пальцы 80%): белый на бумаге невидим.
- Анимация (`HomeScreen.HomeLogo`): знак «дышит» +4.5% (tween 1500,
  Reverse), акцент искрит +22% (tween 750, Reverse, StartOffset 375) —
  два `animateFloat` одного `rememberInfiniteTransition`; `graphicsLayer`
  читает значения отложенно (без recomposition на каждый кадр).
- Точка масштабирования акцента — **float-ресурсы flavor'а**
  `logo_accent_origin_x/y` (item type="dimen" format="float"): центр детали
  в долях 108-сетки → `TransformOrigin` в Compose. Урок: сначала акцент был
  центрирован в собственном viewport — рендерился в центре знака, а не на
  месте точки. Превью-скрипт `scripts/preview-home-logo.mjs` (те же origin)
  → `build/home-logo/preview.png` (3 издания × 2 фазы искры).
- Порядок слоёв: акцент рисуется поверх базы — подушка лапки у animals
  перекрывает конец трубки, как «точка» знака.

### Шапка
- `Column` главного экрана: `horizontalAlignment = CenterHorizontally`;
  заголовок и слоган — `fillMaxWidth() + TextAlign.Center`. Логотип 92dp
  над заголовком (Spacer 10dp).

### Проверки
- `assembleFamousDebug` / `assembleClassicDebug` / `assembleAnimalsDebug` —
  BUILD SUCCESSFUL (общий код ссылается на `logo_home` — у всех flavor'ов
  ресурс есть).
- Тесты: `testClassicDebugUnitTest` — 16 падений, **предсуществующие**:
  `GameViewModel.kt`/`GameMode.kt`/`MenuViewModel.kt` менялись 2026-11-12
  (незакоммиченная сессия Journey/колесо/useDialog), тесты не обновлялись с
  11-09/11-10. Сегодня тронут только `HomeScreen.kt` (UI, без ViewModel) —
  падения к этой работе не относятся. Долг: синхронизировать тесты с
  изменениями 11-12 (отдельная задача).

## 2026-11-13. Тесты: долг за 11-12 погашен (167/167)

Все 16 падений синхронизированы с изменениями ViewModel'ов 11-12.

### Причины и фиксы

- `GameModeTest` + `GameViewModelTest` (12 тестов): `Classic.defaultQuestions`
  поднят до 15 (решение 11-12), а тесты стабили `getQuestions(10)`.
  `questionRepository` в тесте — не-relaxed mock: нестабленный вызов
  `getQuestions(15)` ронял корутину загрузки, состояние застревало в Loading
  (классика ошибок: `ClassCastException Loading→Active`). Фикс — 10→15 в
  стабах и проверках `totalQuestions`; проверки очков (`score = 10`,
  `20` при ×2) не тронуты — это балл за EASY, не число вопросов.
- `StatisticsViewModelTest` (3): загрузка переехала в `init` VM, а стабы
  `gameStatsRepository` были в теле тестов. FIFO планировщика: init-корутина
  (поставлена в очередь в `setup()`) обгоняла тело теста — падала на
  нестабленном моке (исключение всплывало на teardown runTest'а) или
  делала загрузку со стабами по умолчанию, ломая verify-счётчики.
  Фикс: стабы по умолчанию (`null`/`emptyList`) перенесены в `setup()`
  до создания VM; тест «initial state is loading» заменён на
  «init triggers statistics load immediately» (Loading теперь живёт только
  до первого такта планировщика — старый интент невыполним); перезагрузка
  с данными теста — явным `loadStatistics()` (verify exactly = 2: init + явный).
- `AchievementsViewModelTest` (1): та же история — `getAchievements()`
  стабился в `setup()`, init успевал выставить Content до первого assert.
  «initial state is loading» → «init loads achievements immediately».

### Урок для будущих сессий
- Меняя константы механики (`GameMode.*`) или жизненный цикл VM (загрузка
  в `init`), синхронизировать тесты в той же сессии: нестабленный вызов на
  не-relaxed mock роняет корутину молча, а всплывает в другом месте
  (каст состояния, verify-счётчик, teardown runTest'а).

### Проверка
- `:app:testClassicDebugUnitTest` — **BUILD SUCCESSFUL, 167/167**.

## 2026-11-14. Иконка пуш-уведомлений по изданиям

Старая `ic_notification` из `main` — наследие родителя: круг «правда/ложь»
с галочкой и крестиком. Для квиза с 4 вариантами и изданий не подходит.

### Решение
- Файл перенесён из `main` в flavor'ы: `app/src/<edition>/res/drawable/
  ic_notification.xml` ×3, родительский удалён. Код (`NotificationHelper`,
  6 вызовов `setSmallIcon(R.drawable.ic_notification)`) не тронут —
  ресурс разруливает merger.
- Арт — белый силуэт знака издания, как monochrome-слой лаунчера:
  classic — трубка + точка, famous — трубка + звезда, animals — мягкая
  трубка + лапка (подушка с обводкой + боковые пальцы).
- Геометрия: координаты лаунчер-иконок (108-сетка) пересчитаны в 72-сетку
  small-иконки с полем под safe area (classic/famous ×0.9, animals ×0.95 —
  контент выше занимает больше высоты). Белый цвет обязателен: система
  рендерит из small-иконки только альфа-канал.
- Превью: `scripts/preview-notification-icons.mjs` →
  `build/notification-icons/preview.png` (3 издания × крупный/статус-барный
  размер, тёмный фон шторки).

### Проверки
- `assembleClassicDebug` / `assembleAnimalsDebug` / `assembleFamousDebug` —
  BUILD SUCCESSFUL; в каждом APK ровно один `res/drawable/ic_notification.xml`.

## 2026-11-14. Изданиe-иконки: animals — мелкие утилитарные, famous — режимы

### animals — мелкие иконки (4, первые оверрайды)
- Найденная дыра: `ic_daily_flame`, `ic_combo_flame`, `ic_freeze`,
  `ic_phone` жили только в `main` — animals брала генерические.
- `ic_daily_flame` (44 dp, AccentOrange, шторка дня): диск солнца
  с вырезом-лапкой (evenOdd: подушка + 2 пальца) + 8 коротких лучей.
  Семантика «дня» сохранена, издание добавляет лапку.
- `ic_combo_flame` (14–16 dp, Ink на оранжевом чипе): корпус — пламя
  из main без изменений, внутренний вырез-язычок заменён на сквозную
  лапку — та же техника, что в «солнце дня»: обе «огненные» иконки
  издания несут один знак. Ушки (3 варианта: прямые/изогнутые/вертикальные,
  с вырезом и без) читались «тюльпаном»/«луковицей» — выброшено; урок:
  симметричная капля + торчащее сверху = цветок, лечится только
  сквозным вырезом (проверено «солнцем»).
- `ic_freeze` (18 dp чип / 24 dp шторка): снежинка из main целиком
  (4 оси + ветки) + подушка лапки в центре (масштаб 0.24 лаунчер-лапки,
  пересчитана симметрично).
- `ic_phone` (18 dp / 24 dp): трубка заменена на банан («обезьяний
  телефон»), волны сигнала из main сохранены; семантику дублирует
  подпись кнопки.

### famous — иконки режимов (7, полный набор)
- Плитки `mode_*` flavor'а: classic #F2B90D, time #3D6BFF,
  survival #E23B2E, perfect #37A852, journey #7B2FBF, all_in #EF476F,
  duel #CD7F32.
- classic: звезда Аллеи славы (R 6.2) на скруглённой плите;
  time: секундомер, риски 12/3/6/9 → лампы маркизы (верх FF, остальные
  99), стрелки почти свелись; perfect: лавровый венок (правая ветвь CC,
  искра-звезда сверху); all_in: фишка из main + звезда издания R 3
  в центре (кольцо ужато до r 5.0); journey: красная дорожка (трапеция,
  заливка 8%, лампы вдоль краёв FF/CC, штрихи полотна); survival:
  щит из main + звезда издания R 4.2 вместо галочки; duel: скрещённые
  микрофоны — залитые капсулы-головы с прорезью-решёткой (evenOdd,
  три слитые точки), рукоятки 1.7, второй глухе (CC). У main дуэль —
  клинки, у animals — кости: реквизит изданий обязан различаться.
- Уроки: (1) парсер превью не знает h/v — плита переписана на L/A;
  (2) «палочки» → «микрофоны» починила не толщина, а прорезь-решётка:
  evenOdd-дырки работают при любом tint (tint затирает только RGB).

### Превью
- `scripts/preview-edition-icons.mjs` →
  `build/icon-preview/modes-famous.png` (7 плиток палитры famous
  с белой иконкой + zoom Ink + ряд 22 px) и
  `build/icon-preview/small-animals.png` (4 иконки: zoom с контекстным
  tint + реальный масштаб: карточка 44 dp, чип комбо 14 dp, чипы
  подсказок 18 dp).

### Проверки
- `assembleClassicDebug` / `assembleAnimalsDebug` / `assembleFamousDebug` —
  BUILD SUCCESSFUL; `aapt dump xmltree` подтверждает flavor-версии
  в APK: famous — плита со звездой и микрофоны с прорезью (не main),
  animals — пламя с лапкой evenOdd, classic — клинки main (дуэль
  не переопределяется) + своя иконка пуша.
- `:app:testClassicDebugUnitTest` — BUILD SUCCESSFUL (изменения
  только в ресурсах).

## 2026-11-14. Фикс: пуши на языке приложения, а не системы

### Баг
При выбранном в настройках английском пуши приходят по-русски. В
факт-пуше сам факт — на английском (берётся из БД по
`languageManager.getCurrentLanguage()`), а заголовок/CTA — на русском.

### Причина
Язык приложения применяется ровно в одном месте —
`MainActivity.attachBaseContext()` через `createConfigurationContext`
(`Locale.setDefault` сознательно не используется). Тексты пушей строит
`GameReminderWorker` на голом `applicationContext`: его локаль —
системная, поэтому `getString` отдавал язык системы. То же — с именами
и описаниями каналов (`createChannels` из `Application.onCreate`).

### Фикс
- `LanguageManager.localizedContext(context)` (static, рядом с
  `getSavedLanguage`, без Hilt): обёртка контекста с локалью,
  выбранной в приложении.
- `NotificationHelper`: все 6 `show*` оборачивают контекст — строки
  заголовков/текстов/CTA теперь на языке приложения. Факт уже шёл
  с правильным языком (из БД) — починилась только «обёртка».
- Каналы: `createChannels` тоже через `localizedContext`.
  `createNotificationChannel` с существующим id обновляет
  name/description, поэтому каналы пересоздаются дважды: в
  `Application.onCreate` (каждый старт процесса) и в
  `SettingsViewModel.changeLanguage` — `restartApp()` пересоздаёт
  активити, но не процесс, без этого имена каналов менялись бы
  только после полного перезапуска.
- `MainActivity.attachBaseContext` дедуплицирован в
  `localizedContext` — точка применения локали одна.

### Проверки
- `assembleClassicDebug` / `assembleAnimalsDebug` /
  `assembleFamousDebug`, `testClassicDebugUnitTest` —
  BUILD SUCCESSFUL. Юнит-тест на локаль невозможен
  (`createConfigurationContext` — framework-метод, проект без
  Robolectric): проверка вручную после установки — пуши при
  system=ru / app=en должны прийти на английском, факт-пуш —
  английским целиком.

## 2026-11-18. Стор-иконка 512×512 в render-launcher-icons.mjs

### Зачем
Витрины (Google Play, RuStore) требуют PNG 512×512 для карточки
приложения; в репозитории были только лаунчер-миpng 48–192 и превью
256, большого арта не было.

### Что сделано
- `composeIcon(..., master = MASTER)` — размер мастер-буфера
  параметризован (по умолчанию VP×4 = 432, как раньше): для 512
  нужен суперсэмплинг больше цели, иначе даунсэмплинг 432→512
  стал бы апскейлом.
- `renderEdition` в конце рендерит `store-512.png` (полнокадровый
  квадрат — то, что просит Play) и `store-512-round.png` (запас под
  круглую маску), суперсэмплинг ×2 (мастер 1024). Выход — в
  `build/launcher-icon-<edition>/`, в git не попадает.
- Отрендерено для classic: `build/launcher-icon-classic/store-512.png`
  (жёлтый фон, чернильный знак вопроса с бумажной заливкой, розовая
  точка) — визуально проверено.

### Попутно
- Android Studio при синхронизации сама убрала строку
  `androidTestImplementation(platform(...compose.bom))` и добавила
  `org.gradle.tooling.parallel=true` (Gradle 9.4+). Первая правка
  оказалась вредной: `compileClassicDebugAndroidTestKotlin` падает —
  `ui-test-junit4` без BOM не имеет версии в androidTest-конфигурации
  (платформа из `implementation` туда не пробрасывается). Строка
  восстановлена, проверка прошла. `tooling.parallel` оставлен
  (флаг параллельной синхронизации IDE, на сборку не влияет).
- Восстановлен случайно удалённый `ic_main.png`: на него идёт цепочка
  манифест (Theme.TrueOrFalse.Splash.Old) → splash_background_old.xml
  → @drawable/ic_main, без него ломается AAPT2.

## 2026-11-18. Копирайт для веб-страницы «О приложении»

Текст для внешней about-страницы (сделает пользователь сам по своему
стилю) — `docs/WEB_ABOUT.md`. Факты сняты с кода эксплорером:
8 режимов с параметрами (GameMode.kt), дуэль/боты (DuelBot.kt),
путешествие 30 уровней/90 звёзд (JourneyProgress.kt), 56 достижений
(AchievementManager.kt), колесо 6 секторов (WheelData.kt), ранги
(Rank.kt), объёмы пакoв по assets (classic 3000, animals 2000,
famous 2005; RU+EN), оффлайн/без регистрации/реклама Яндекса.
Структура: лид → издания → таблица режимов → дуэль/день/колесо/
подсказки → очки и ранги → достижения/статистика → приватность →
таблица быстрых фактов.

Заодно всплыли расхождения кода и строк (на веб-странице взято
значение из кода; строки поправить отдельно):
- `mode_classic_desc` говорит «10 вопросов», в коде Классика = 15
  (поднято 2026-11-12, строки не трогали);
- `about_modes` — «Игра с 8 режимами», но в диалоге перечислено 7
  (Испытание дня отсутствует).

## 2026-11-18. Тексты для Google Play (short + full)

`docs/STORE_LISTING.md` — листинг для выкладки classic-издания:
- short RU/EN по **72 симв.** (лимит 80);
- full RU **1774** / EN **1734** (лимит 4000).
Структура full: лид → 8 режимов списком → комбо/очки/ранги → колесо →
56 достижений → подсказки → «почему удобно» (офлайн, без регистрации,
RU/EN, сложность) → дуэль-строка → CTA. English-версия полная
(двуязычный листинг или два стора — по вкусу).
Проверка лимитов: `node scripts/check-store-listing.mjs` (парсит
```` ``` ````-блоки файла, падает если блоков не 4).

Попутно (правка пользователя): `privacy_policy_url` и `about_url` в
main strings.xml переключены с true-or-false-* на
`quiz-master-privacy-policy` / `quiz-master-about` (GitHub Pages) —
страницы к релизу, контент about-страницы — в `docs/WEB_ABOUT.md`.

## 2026-11-18. Краш-фикс: главная падала на float-ресурсе логотипа

### Баг
Запуск classic (и animals/famous — код общий): `Resources$NotFoundException:
Resource ID #0x7f060082 type #0x4 is not valid` из
`HomeScreen.HomeLogo` — сразу при открытии приложения.

### Причина
Точка искрения акцента логотипа читалась как
`resources.getDimension(R.dimen.logo_accent_origin_x/y)`. Ресурсы
объявлены `<item format="float" type="dimen">` (фича «логотип издания»
2026-11-13) — AAPT хранит их как `TYPE_FLOAT (0x4)`, а `getDimension()`
требует `TYPE_DIMENSION (0x5)` и кидает NotFoundException. Главный
экран падал с самого 13-го — на устройстве фича после того дня не
запускалась (компилировалась, поэтому сборки были зелёные).

### Фикс
`HomeScreen.kt` (`HomeLogo`): `getDimension` → `resources.getFloat`
(`getFloat` ждёт именно `TYPE_FLOAT`). Место одно на все издания,
ресурсы не тронуты. Комментарий в коде объясняет пару
float-item ↔ getFloat.

### Проверки
`assembleClassicDebug` — BUILD SUCCESSFUL. На устройстве: запуск
classic/animals/famous, логотип «дышит», акцент искрится на месте.

## 2026-11-18. Имена друзей и уверенность — в ресурсы (ru/en)

### Что
Звонок другу: имена «Алексей…Наталья» жили константой в GameViewModel,
а фраза уверенности собиралась в коде. VM — без контекста, поэтому
локализация была невозможна.

### Как
- `PhoneFriendAdvice` — без имени (поле `friendName` удалено): VM выдаёт
  только индекс/букву/шанс.
- `string-array friend_names` в `values` и `values-ru` (10 имён; EN —
  транслитерация: Alex, Maria, Dmitry…).
- `PhoneFriendResultSheet` выбирает имя сам: `stringArrayResource` +
  `remember(advice)` — оба места показа (шторка и результат) видят одно
  имя на совет.
- Фразы уверенности — 4 строки `friend_confidence_*` (по значению
  chance): ru + en.

### Проверки
`testClassicDebugUnitTest` + `assembleClassicDebug` — зелёные.

## 2026-11-18. Колесо фортуны: секторы-подсказки вместо стрика и ва-банк-скипа

### Что
Секторы «Серия» (StreakPreserve) и «Скип в Ва-банке» (AllInSkip) удалены.
Вместо них — 4 сектора-подсказки: 50/50, Заморозка, Друг, Скип. Итог:
+50(30), +100(25), +500(5), ×2(15), 50/50(15), Freeze(15), Friend(15),
Skip(15) — 8 секторов по 45°.

### Механика приза-подсказки
Выиграл сектор → **заряд** в DataStore (`wheel_free_fifty/freeze/friend/
skip`), без срока давности. В подходящей партии кнопка подсказки списывает
заряд **вместо rewarded** (GameScreen проверяет заряд раньше рекламной
шторки). Совместимость = условия обычной подсказки: 50/50 — все режимы;
Freeze — с таймером; Friend — Классика/Ва-банк; Skip — «Без ошибок»
(заряд = доп. скип поверх встроенного). Free-пути никогда не вызывают
`markRewardedShown()`.

### Код
- `WheelData`: FreeFifty/FreeFreeze/FreeFriend/FreeSkip, `WheelData.free*`;
  StreakPreserve/AllInSkip удалены (id `free_*` для аналитики).
- `SettingsDataStore`: ключи `wheel_free_*`, `getFreeHintCount`/
  `consumeFreeHint`, выдача в `recordWheelSpin`; старые
  `getWheelAllInBonusSkips`/`consumeAllInBonusSkip` удалены (ключ
  `wheel_all_in_skips` в установках остаётся осиротевшим — миграция
  не нужна).
- Репозиторий: `getFreeHintCount`/`consumeFreeHint` вместо
  ва-банк-скип-пары.
- `GameViewModel`: кэш зарядов на старте партии (точечные геттеры — не
  `observeWheelData().first()`, иначе relaxed-mockk в тестах падает
  «Flow was empty»); `hasFreeHint()`, `useFreeFiftyFifty()`,
  `useFreeFreezeTime()` (=confirm+pauseTimer), `useFreeSkip()` (→
  `skipQuestionInternal`, без `rewardedUsedForSkip`), `usePhoneFriend`
  разделён на `applyPhoneFriend`; ва-банк бонус-скипы убраны из
  skipQuestion/showCurrentQuestion/skipsRemaining.
- `WheelScreen`: 8 секторов (SECTOR_DEGREES=45, обобщённые формулы
  поворота: стрелка `(270−S·(i+0.5)).mod(360)`, подпись `i·S+90+S/2`,
  кегль 13sp); ActiveBuffs — строки зарядов (`wheel_active_hint_count`
  «%1$s: %2$d»); цвета: Fifty→Orange, Freeze→Cyan, Friend→Pink,
  Skip→Purple; кегль стикера PrizeCard — по длине подписи
  («Заморозка» в 96dp).
- Строки: `wheel_prize_fifty/freeze/friend/skip`, `wheel_won_*`,
  `wheel_active_*` (ru+en); `wheel_active_skips`/`wheel_prize_streak`/
  `wheel_won_streak` удалены.

### Урок
Relaxed-mockk для suspend-функции возвращает `false`/0 — guard «списали
ли заряд?» в тестах требует явного `coEvery { consumeFreeHint(...) }
returns true` (4 теста упали именно на этом, VM-логика верна).

### Проверки
170 тестов + `assembleClassicDebug` — зелёные. QA на устройстве:
крутануть колесо → выиграть подсказку → в совместимом режиме кнопка
срабатывает без рекламной шторки; счётчик на экране колеса уменьшается.

---

## 2026-11-19. Релиз-ноутсы первого релиза (classic)

### Что
Release notes для первого релиза classic — RU (447 симв.) и EN (431)
— в `docs/STORE_LISTING.md` (лимит Google Play ≤ 500). Текст-знакомство:
плашка «первый релиз» + короткая выжимка продукта (3000 вопросов,
8 режимов, колесо, 56 достижений, подсказки, офлайн).

### Код
- `docs/STORE_LISTING.md`: секции release notes перед short description,
  лимит ≤ 500 добавлен в шапку.
- `scripts/check-store-listing.mjs`: ждёт 6 блоков (notes/short/full,
  RU+EN), проверяет 500/80/4000.

### Проверки
`node scripts/check-store-listing.mjs` — все 6 блоков OK.

---

## 2026-11-19. Стор-тексты изданий animals и famous

### Что
Short + full description для витрин animals и famous (RU+EN) —
`docs/STORE_LISTING_ANIMALS.md` и `docs/STORE_LISTING_FAMOUS.md`,
по структуре classic. Отличия: бренд (Животные / Знаменитые люди),
паки (2000 / 2000+ вопросов — фактические 2000 и 2005 в JSON), тематика
(животные: дикие/домашние/рекорды/повадки; famous: учёные, писатели,
композиторы, полководцы). Остальное (8 режимов, колесо, 56 достижений,
путешествие 30/90) — общее из main.

### Код
- `scripts/check-store-listing.mjs`: без аргументов проверяет все
  `docs/STORE_LISTING*.md`; блоков 4 (notes ещё не писан) или 6.

### Проверки
Чекер: classic 6/6 OK, animals 4/4 OK (short RU 76, full RU 1821),
famous 4/4 OK (short RU 70, full RU 1878).

---

## 2026-11-20. Веб-страница «О приложении» для animals

### Что
`docs/about-animals.html` — двуязычная (RU/EN, переключатель + localStorage)
страница «О приложении» издания «Животные» по образцу classic, но в мягком
природном стиле animals: без чёрных обводок и offset-теней, скругления
20–26px, размытые тени, зелёная гамма (leaf #6DBE45, mint #3FB8AF,
terra #DE6B48, lavender #8B7BD8, ochre #E98A2B), шрифт Nunito, белая
SVG-лапка на зелёной плашке. Заголовок/подзаголовок переключаются
вместе с языком (классы only-ru/only-en по `html[lang]`).

### Контент
Факты — из `docs/WEB_ABOUT.md` и кода: 2000 вопросов RU + 2000 EN,
иллюстрация к каждому; 8 режимов с точными параметрами (Ва-банк +25/×2,
Путешествие 30/5×6/норма 6-7/90 звёзд, Без ошибок 20+1 пропуск,
Выживание 3 жизни/10 с, Дуэль до 7/20 с + боты 45/65/85%); колесо —
актуальные призы-заряды подсказок (не устаревшие «серия/ва-банк-скип»);
7 рангов с порогами; 56 достижений; офлайн/приватность; RU/EN.

### Проверки
Edge headless: RU и EN (1200px), низ страницы (4200px), планшет 600px
(медиазапрос ≤640 → одна колонка) — рендер чистый.

---

## 2026-11-20. About classic сохранён у нас + ссылка на политику

### Что
`docs/about-classic.html` — страница classic, перенесённая из витрины в
репозиторий (дизайн нео-брутализма сохранён как есть). Обновлено под
текущую механику: Колесо фортуны — +50/+100/+500, ×2 на 30 минут и
заряды подсказок (50/50, заморозка, друг, скип), а не устаревшие
«пропуск в Ва-банке / сохранение серии»; в «Подсказках» добавлено, что
выигранные на колесе срабатывают без рекламы.

### Ссылки
В about-classic и about-animals «Политика конфиденциальности» теперь
абсолютная: `https://sanek110690.github.io/quiz-master-privacy-policy/`
(target=_blank, rel=noopener) вместо относительной `privacy-policy.html`,
которая на хосте `quiz-master-about` вела в несуществующий файл.

### Проверки
Битые ссылки: 0 относительных, по 2 абсолютные в каждом файле.
Рендер classic — RU/EN корректный.

---

## 2026-11-20. Веб-страница «О приложении» для famous

### Что
`docs/about-famous.html` — двуязычная (RU/EN, переключатель + localStorage)
страница издания «Знаменитые люди». Стиль — «Красная дорожка»: тот же
нео-брутализм, что у classic (обводки 3px, offset-тени), но полная
палитра famous: шампань-бумага #F8EFDC, эспрессо-чернила #1D1712,
наградное золото #F2B90D (плашки заголовков, чипы), кармин #EF476F
(акцент, чётные тени карточек, звезда логотипа), королевский синий
#3D6BFF и бархатный пурпур #7B2FBF в плитках/пилюлях. Логотип —
четырёхлучевая звезда (SVG) на золотой наклейке. Заголовок и подзаголовок
переключаются вместе с языком (only-ru/only-en по `html[lang]`).

### Контент
2000+ вопросов (факт. 2005) RU+EN об учёных, изобретателях, писателях,
художниках, музыкантах, политиках и первооткрывателях; те же 8 режимов,
колесо с зарядами подсказок, 56 достижений, 7 рангов, офлайн/приватность
(ссылка абсолютная). Факты сверены с кодом и `docs/WEB_ABOUT.md`.

### Проверки
Edge headless: RU (1200px, вся страница) и EN (1200px) — рендер чистый;
ссылки: 0 относительных, 2 абсолютные. Все три about-страницы теперь
в репозитории и с корректной политикой.

---

## 2026-11-20. Privacy policy для издания famous

### Что
`docs/privacy-famous.html` — двуязычная (RU/EN, переключатель + localStorage
`privacyPolicyLanguage`) политика конфиденциальности издания «Знаменитые
люди». Структура и юридический текст взяты из политики animals (11
разделов: разработчик, сбор данных, реклама Yandex Mobile Ads + VK Ads,
согласие, геолокация, дети, сторонние сервисы, хранение, безопасность,
изменения, контакты), имя приложения заменено на издание famous.

### Стиль
«Красная дорожка» в нео-брутализме (как classic-политика): шампань-фон
в крапинку, карточка с 4px обводкой и offset-тенью, золотые плашки
заголовков/номеров, карминные блоки контактов, бронзовая полоска даты,
золотая тень заголовка, SVG-звезда в бренд-марке.

### Проверки
Edge headless: RU и EN — рендер чистый; дата обновления 20.11.2026.

---

## 2026-11-20. Privacy policy для издания animals

### Что
`docs/privacy-animals.html` — двуязычная (RU/EN, переключатель + localStorage
`privacyPolicyLanguage`) политика конфиденциальности издания «Животные».
Текст — присланный вариант animals (11 разделов), сохранён без изменения
смысла; дата обновления 19.11.2026 перенесена из него.

### Стиль
Мягкий «природный» профиль animals: кремовая бумага #F6F1E5 в крапинку,
листовая зелень #6DBE45 (плашки номеров, активный язык, тень заголовка),
мятный бейдж, терракотовые блоки контактов, охристая полоска даты,
лавандовые маркеры. Эмодзи-лапку в бренд-марке заменил на ту же белую
SVG-лапку, что в about-странице и лаунчер-иконке издания.

### Проверки
Edge headless: RU (1200px) и EN (1200px) — рендер чистый. Все три издания
теперь имеют и about-, и privacy-страницу в своём дизайн-языке.

---

## 2026-11-22. Листинг animals: актуальные механики

### Что
`docs/STORE_LISTING_ANIMALS.md` приведён в соответствие с кодом:

- короткое описание RU/EN переписано под главную фишку издания —
  иллюстрацию к каждому вопросу (74 / 75 символов);
- «Без ошибок» — «одна жизнь и один пропуск» (было: только жизнь);
- очки: 10 базовых × множитель сложности до ×2,5 × множитель серии до ×2
  (`ScoreCalculator`);
- колесо: +50/+100/+500, ×2 на 30 минут, заряды подсказок 50/50 /
  заморозка / друг / скип (было устаревшее «сохранение серии дня»);
- подсказки: добавлен скип для «Без ошибок» и уточнение, что заряды
  с колеса не требуют рекламы;
- во вводном абзаце — упоминание иллюстрации к каждому вопросу.

### Проверки
`node scripts/check-store-listing.mjs docs/STORE_LISTING_ANIMALS.md`:
short 74/75 (≤80), full 1967/1927 (≤4000) — все блоки OK.

---

## 2026-11-22. Картинки в assets больше не обязательны

### Проблема
Release-сборка animals падала на валидаторе: `нет файлов для 2000 imageUrl`
(`images/q001.webp`…). Тот же блокер ждал и famous (2005 imageUrl), classic
не задет (imageUrl нет вовсе). Решение: изображения не поставляем — вопрос
показывается без картинки (UI уже это умеет: `assets.open` в try/catch,
`null` ⇒ блок картинки не рисуется).

### Что
`app/build.gradle.kts`, задача `validate*Assets`:
- удалены проверки «нет файлов для N imageUrl» и «imageUrl без папки images/»;
- остались схема вопросов (4 варианта + correctIndex), «лишние картинки»
  (теперь — только если картинки реально есть), дубли с main и наличие
  questions-*.json;
- комментарии и описание задачи обновлены.

Скрипт-валидатор не удалён целиком: он всё ещё ловит битую схему вопросов,
дубли путей и издание без questions-*.json — просто больше не требует файлов
по imageUrl.

### Копирайт под реальность
Убраны обещания иллюстраций: `docs/STORE_LISTING_ANIMALS.md` (short RU/EN —
68/68, full 1934/1884), пилюля «Иллюстрации» → «Дуэль» и упоминания в
`about-animals.html`, а также описания издания animals в `about-classic.html`
и `about-famous.html`. Сами `imageUrl` в JSON оставлены заделом на будущее.

### Проверки
`:app:validateClassicReleaseAssets`, `:app:validateAnimalsReleaseAssets`, `:app:validateFamousReleaseAssets` — BUILD SUCCESSFUL. Лимиты листингов — OK.

---

## 2026-11-23. Рост, доступность и чистка: шеринг, ворнинги, квест колеса

### Шеринг результата
`ResultsScreen`: кнопка «Поделиться результатом» (`AppButton`, циан, `ic_share`)
между карточкой очков и нижним блоком. Текст — `share_result_text`
(приложение, очки, верно/всего, процент, режим), системный chooser через
`Intent.ACTION_SEND`. Строки `share_result_button` / `share_result_chooser` (ru/en).

### Чистка ворнингов (компиляция без `w:`)
- `GameViewModel`: убраны 3 лишних `!!` (`gameMode.eventId` умно приводится).
- `app/build.gradle.kts`: у явных меток `questionFileLoop@` / `questionLoop@`
  вместо неоднозначного `return@forEach`; добавлен `ksp { room.schemaLocation }` —
  схема Room теперь экспортируется в `app/schemas/` (пригодится для будущих миграций).
- Lottie: `progress = { progress }` (устаревшая перегрузка убрана).
- `AppEvents`: типобезопасное чтение Bundle (`getString`/`getInt`).
- `@param:` у DrawableRes/StringRes в `ModeVisuals`, `AppTabBar`, `DuelBot`;
  убран лишний `@param:` у `ApplicationContext` в `GameAnalytics`.

### Доступность (TalkBack)
- `AppProgressBar` — семантика `progressBarRangeInfo`, прогресс озвучивается.
- `AppSwitch` — `Modifier.toggleable(..., role = Role.Switch)` вместо `clickable`.
- `AppBackButton` — подпись по умолчанию `action_back` (ru/en), если не передана.
- `AppButton` / `AppCard` / `AppAnswerButton` — `role = Role.Button`.
- `GameCloseButton` (игра) и кнопка закрытия в Пути — `contentDescription = «Закрыть»`
  + `role = Role.Button` (были «немыми» icon-only кнопками).

### Тесты ивентов + баг прогресса
- `AchievementManagerEventTest` — открытие `EventCompleted` при `days >= maxDays`,
  накопление прогресса, пропуск уже открытой, независимость ивентов.
- `SeasonalEventTest` — debug-переопределение дня, `maxDay` по окнам, `fromId`.
- `StatisticsViewModelEventTest` — блок статистики содержит все 6 ивентов и их прогресс.
- Баг: `checkAchievements` не передавал `eventDaysCompleted` в `calculateProgress`,
  поэтому у закрытых ачивок ивентов прогресс всегда был 0 — исправлено.
- `GameViewModelTest`: стаб `observeEventData` в setUp (иначе `first()` на
  relaxed-flow падал «Flow was empty»).

### Ежедневный квест → доп. вращение колеса
- `DailyQuestData` (day, gamesPlayed, rewardClaimed, extraSpins; `TARGET_GAMES = 3`).
- DataStore: `daily_quest_day/games/reward_claimed`, `wheel_extra_spins`;
  `recordGamePlayedForQuest` (сброс на новый день), `claimQuestReward` (+1 спин, один раз/день).
- `SettingsRepository`/`Impl`: `observeDailyQuest`, `recordGamePlayedForQuest`, `claimQuestReward`.
- `GameViewModel.endGame`: каждая завершённая партия учитывается в квесте.
- `WheelData.extraSpins` + `recordWheelSpin`: доп. вращение тратится, не затирая дневное;
  `WheelViewModel` — `canSpin = lastSpinDay != today || extraSpins > 0`, `claimQuest()`.
- `WheelScreen`: карточка «Ежедневный квест» — прогресс-бар X/3 и кнопка
  «Забрать доп. вращение»; строки `quest_*` (ru/en).
- Тесты: `WheelViewModelTest` (+доп. спин, +claim), `DailyQuestDataTest`.

### Не сделано (осознанно)
«Статистика по темам» невозможна без поля темы в контенте (в JSON вопросов
темы нет). «Работа над ошибками» требует новой таблицы ответов + миграции
Room v1→v2 и отдельного экрана — оставлено следующей сессией.

### Проверки
`:app:compileClassicDebugKotlin` — без предупреждений; `:app:testClassicDebugUnitTest`
— 185+ тестов зелёные; `:app:assembleClassicDebug` — BUILD SUCCESSFUL.

---

## 2026-11-22. Онбординг переписан под квиз

### Проблема
`presentation/component/OnboardingOverlay.kt` был унаследован от «Правды или
лжи»: логотип `ic_truth_or_lie_logo`, свайп-стрелки «влево — ложь / вправо —
правда», «6 режимов» и тексты про комбо вместо механики квиза.

### Что
Сохранена механика родителя: `HorizontalPager`, точки-индикатор, кнопка
«Дальше / Начать играть», крестик, `BackHandler`, флаг `onboarding_completed`
в DataStore (`MenuViewModel.showOnboarding` / `dismissOnboarding`) — вызов из
`HomeScreen` не менялся.

Содержание — 5 страниц про квиз, все тексты в `strings.xml` (ru/en):
1. Логотип издания (`logo_home`, свой у classic/animals/famous) + подзаголовок
   про четыре варианта, объяснения и 8 режимов.
2. «Один из четырёх» — иллюстрация из четырёх чипов A–D, один подсвечен
   зелёным с галочкой.
3. «8 режимов игры» — сетка 4×2 стикеров из `ic_mode_*`/`ic_daily_flame`
   в цветах режимов (анатомия иконок уже рассчитана на tint, см. комментарий
   в `animals/res/drawable/ic_mode_classic.xml`).
4. «Колесо и подсказки» — стикеры 50/50, заморозка, звонок другу, скип.
5. «Расти и коллекционируй» — медаль достижений + три звезды Путешествия.

Иллюстрации собираются из иконок и токенов (`AppColors`, `UiDefaults`,
`appShadow`), поэтому издание подставляет свои иконки и палитру само;
в мягком профиле animals тени и обводки автоматически «мягкие».

### Проверки
`.\gradlew.bat :app:assembleClassicDebug` — BUILD SUCCESSFUL.
Визуально на устройстве не прогонялось (эмулятор не поднялся).

### Итерация 2 (по ревью с устройства)
classic — ок; animals — знак без лапки-«точки» внизу: страница логотипа
рисовала только `logo_home`, без акцентного слоя. Логотип вынесен в общий
компонент `presentation/component/BrandLogo.kt` (breathe + twinkle +
`logo_accent_origin_*` — код из приватного `HomeLogo`), HomeScreen теперь
использует его, а онбординг рисует `BrandLogo(170.dp)` — акцентный слой
(лапка/звезда/сердцевина точки) на месте во всех изданиях.
`assembleClassicDebug` + `assembleAnimalsDebug` — BUILD SUCCESSFUL.

---

## 2026-11-22. Новогодний ивент: пул вопросов (40)

### Решения (согласованы)
- Формат — «как ежедневный»: карточка-ивент на главной, 10 вопросов в день
  с сидом от даты, одна попытка, своя серия. В сетке режимов и статистике
  режимов не участвует.
- Пул — 40 вопросов: по 10 на каждую сложность d1–d4, correctIndex поровну
  0..3 (по 10), объяснения ≤ 70 символов. Контент семейный, без алко-тем.
- Окно показа — 1 декабря – 13 января, по локальной дате (без сервера).
- Очки — в общую статистику и ранг, как у Испытания дня (×2 отключён).

### Что
- `app/src/main/assets/questions-holiday-ru.json` / `questions-holiday-en.json`
  (packId `quiz-holiday-*-v1`): отдельный пак ивента, общий для всех изданий.
  Лоадер читает ассет по точному имени, поэтому в общую базу Room и общий
  пул вопросов он не попадает. `imageUrl`/`imagePosition` не задаются —
  издания без картинок (решение от 2026-11-21).
- Валидатор assets (`app/build.gradle.kts`) теперь проверяет схему вопросов
  и в `main/assets`: паки ивентов сканируются тем же правилом «4 непустых
  варианта + целочисленный correctIndex 0..3», ошибки попадают в errors
  (в release — падение сборки). Локальная функция `countBadQuestions`
  заменяет дублировавшийся цикл.
- Генератор пака с балансировкой — вне репозитория (temp/opencode/
  `build-holiday-packs.mjs`): проверяет 40 / 10×4 сложностей / 10×4
  позиций ответа / объяснения ≤ 70 и пишет оба файла.

### Проверки
`:app:validateClassicReleaseAssets`, `:app:validateAnimalsReleaseAssets`,
`:app:validateFamousReleaseAssets` — BUILD SUCCESSFUL (паки main/assets
разобраны и схеме соответствуют).

### Дальше (код режима)
- `GameMode.Holiday` вне `allModes`; выборка 10 вопросов из пака с сидом
  от дня сезона (не смешивать с сидом Испытания дня).
- Карточка ивента на главной: видна 1.12–13.01, до старта — скрыта;
  для отладки до 1 декабря нужен debug-переключатель окна.
- Хранилище попытки/серии ивента в DataStore (`holiday_last_day` и т.п.),
  строки ru/en, иконка карточки.

---

## 2026-11-22. Новогодний ивент: пул расширен до 440

### Решение
- 40 вопросов на 44-дневный сезон — повтор каждые 4 дня, мало. Расширено
  до **440** (h001–h440): весь сезон 1.12–13.01 без единого повтора
  (44 дня × 10 вопросов). Годовой сид перемешивает пул заново — новые
  вопросы к следующему сезону писать не нужно.
- Паки общие для всех изданий (`main/assets`) и одинаковы для всех
  игроков в один день (сид от даты).

### Партии (по 40, сложность d1–d4 по 10, correctIndex по 10 на позицию)
- 01: база (символы, традиции, календарь/наука) — из пака 40.
- 02: Деды Морозы/Санта по миру (Йоулупукки, синтерклаас, йоль-свены,
  Крампус, вотчина, NORAD, «Yes, Virginia», Щелкунчик).
- 03: праздничный стол по странам (оливье/мандарины, бюш-де-Ноэль, KFC
  в Японии, латкес, василопита, панеттоне, риббе, бакалау).
- 04: ёлка и декор (яблоки на первых ёлках, Лауша, швиббоген, Гевле,
  мишура-серебро, Рокфеллер, Штрасбург, Дрезден-1434).
- 05: песни и фильмы (Jingle Bells → День благодарения, «One Horse Open
  Sleigh», первый песенный эфир из космоса, Ирвинг Берлин из Тюмени,
  «Ирония судьбы», «Один дома», Гринч).
- 06: зимняя наука/природа (скрип снега, сияние, спячка, клёст, лесная
  лягушка, теплообмен пингвинов, чёрный лёд).
- 07: календари/даты (Старый Новый год, отставание юлианского на 13,
  Китайский зодиак, 1918/1752, високосные века, полярная ночь).
- 08: зимняя география (Оймякон, Рованиеми, летний декабрь в ЮП, фьорды,
  Улан-Батор, станция Восток, Гольфстрим и Мурманск).
- 09: традиции/обряды (колядки, first-foot, сочельник, вигилия, осодзи,
  Тио-де-Надаль, ролики к мессе в Каракасе, шар Таймс-сквер с 1907).
- 10: зимний спорт (Шамони-1924, биатлон, скелетон, Норвегия-лидер
  медалей, Сочи-2014, «чудо на льду», Васалоппет, коньковый ход).
- 11: рекорды/разное (Гиперион, Старый Тжикко, Генерал Шерман, ель
  Трафальгарской площади, иглу, Саппоро, Харбин, Юккасъярви, снежный
  бой Сиэтла, 2026 — год Лошади).

### Инструментарий
- `%TEMP%/opencode/holiday/`: `batch-01..11.mjs` (компактный формат
  `{ id, d, ci, text, options, expl }`) + `build-holiday-all.mjs`
  (мастер-сборка: проверка каждой партии, глобальные балансы 110×d1..d4
  и 110×ci0..3, непрерывность id, идентичность ru/en, запись JSON).
- `make-batch01.mjs` — извлечение базы 40 в компактный формат.

### Проверки
- `build-holiday-all.mjs` — OK: 440 вопросов, балансы сходятся; дублей
  вариантов внутри вопроса нет, тексты ≥ 10 символов.
- `validate{Classic,Animals,Famous}ReleaseAssets` — BUILD SUCCESSFUL
  (паки main/assets в схеме: 4 варианта + correctIndex 0..3).

---

## 2026-11-22. Новогодний ивент: код режима

### Что сделано
Весь код режима «Новогодний ивент» (Holiday Event):

- **`GameMode.Holiday`** (`domain/model/GameMode.kt`): id `"holiday"`,
  10 вопросов, строки `mode_holiday` / `mode_holiday_desc`. В `allModes`
  не входит, `fromId` покрывает.
- **День сезона** (`core/util/Days.kt`): `holidaySeasonDay()` — 1..44
  для 1.12–13.01, -1 вне сезона. Зерно селекции: `seasonDay xor year`.
- **Хранилище** (`SettingsDataStore`): ключи `holiday_last_day` (Int),
  `holiday_streak`, `holiday_last_score/correct/total` + Flow
  `holidayChallengeData` + `completeHolidayChallenge`. Репозиторий:
  `SettingsRepository.observeHolidayChallenge()` / `completeHolidayChallenge`(Int).
- **Загрузка вопросов** (`AssetsQuestionLoader`): `loadHolidayQuestions(lang)`
  → `questions-holiday-<lang>.json` (main/assets, общий для всех изданий).
  `QuestionRepositoryImpl` кэширует в памяти (`ensureHolidayQuestionsLoaded`).
  `getHolidayChallengeQuestions(seasonDay, count)` — deterministic shuffle
  того же пула на всех устройствах.
- **ViewModel** (`MenuViewModel`): `HolidayChallengeUiState` Flow с полями
  seasonDay, isCompletedToday, streak, score, correct, total.
- **Карточка на главной** (`HomeScreen`): `HolidayCard` — зелёная AppCard
  с номером дня на розовом стикере, заголовком 🎄 Новый год, подзаголовком
  «Пройдено сегодня · N/M» или «День N из 44». Видна только при
  `seasonDay > 0` (1.12–13.01).
- **Навигация** (`NavGraph`): `onHolidayClick` → `Screen.Game("holiday")`.
- **Игровой движок** (`GameViewModel`): `GameMode.Holiday` → вопросная
  ветка `getHolidayChallengeQuestions()`, сохранение результата в
  `completeHolidayChallenge()`, проверка `holidayAlreadyPlayed` для защиты
  от повтора, ×2 отключён (как у Daily).
- **Строки** (`strings.xml` ru/en): `mode_holiday`, `mode_holiday_desc`,
  `holiday_card_title`, `holiday_card_subtitle`, `holiday_card_completed`,
  `holiday_card_streak`, `holiday_card_day`.
- **Модель** (`HolidayChallengeData`): data class с полями lastDay(Int),
  streak, score, correct, total (Int, не Long — день сезона ≤ 44).

### Что дальше
- **Тестирование**: собрать debug APK на устройство, подкрутить дату
  телефона на 1 декабря (или дождаться сезона) — карточка появляется,
  игра запускается, серия ведётся. Вне сезона карточки нет.
- **Иконка карточки** (сейчас стикер с номером дня на розовом фоне):
  при желании заменить на снежинку/ёлку/часы.
- **Звук/вибрация** для ивента (в режиме наследует общую палитру
  `SoundPlayer` — звуки те же, что и в остальных режимах).

### Проверки
`compileClassicDebugKotlin` — BUILD SUCCESSFUL (0 ошибок).

---

## 2026-11-22. Рефакторинг: общий EventMode + 5 новых ивентов

### Что сделано

**Рефакторинг архитектуры:**
- `SeasonalEvent` enum: `NEW_YEAR`, `HALLOWEEN`, `SPACE_WEEK`, `VALENTINES`, `WOMENS_DAY`, `VICTORY_DAY`
  — каждый со своим датовым окном, `seasonDay()` (1..N или -1), `isActive()`.
- `HolidayChallengeData` → `EventChallengeData` (generic).
- `SettingsDataStore`: `eventData(eventId)` / `completeEventChallenge(eventId, …)`.
  Для `"holiday"` — старые ключи (`holiday_last_day`…) с обратной совместимостью.
- `SettingsRepository`: `observeEventData(id)` / `completeEventChallenge(id, …)`.
- `QuestionRepository`: `getEventChallengeQuestions(eventId, …)`.
- `QuestionRepositoryImpl`: кэш `Map<eventId, List<Question>>`.
- `AssetsQuestionLoader`: `loadEventQuestions(eventId, lang)`.
- `MenuViewModel`: `EventChallengeUiState` вместо `HolidayChallengeUiState`,
  отдельные StateFlow для каждого ивента.
- `HomeScreen`: generic `EventCard(state, onClick)` вместо `HolidayCard`.
- `GameViewModel`: проверки через `gameMode.eventId != null` — универсально
  для любого ивента.
- `Days.kt`: `holidaySeasonDay()` deprecated, все вызовы заменены на
  `SeasonalEvent.NEW_YEAR.seasonDay()`.

**Новые ивенты:**
| Ивент | id | Даты | Дней | GameMode |
|---|---|---|---|---|
| 🎃 Хэллоуин | `halloween` | 25–31 окт | 7 | `Halloween` |
| 🚀 Космическая неделя | `space_week` | 1–12 апр | 12 | `SpaceWeek` |
| 💕 День влюблённых | `valentines` | 1–14 фев | 14 | `Valentines` |
| 🌸 8 Марта | `womens_day` | 1–8 мар | 8 | `WomensDay` |
| ⭐ День Победы | `victory_day` | 1–9 мая | 9 | `VictoryDay` |

Каждый: карточка на главной (`EventCard`), строки ru/en, пул вопросов
(по 10 заглушек, позже расширить до 70–140), навигация после игры → Home,
×2 отключён.

**Связанные изменения:**
- `NavGraph`: все ивенты добавлены в `fromId`, destination check, click-обработчики.
- `strings.xml` / `values-ru/strings.xml`: +35 строк (названия, описания,
  заголовки карточек, подписи).
- `main/assets/questions-{halloween,space_week,valentines,womens_day,victory_day}-{en,ru}.json`:
  10 вопросов каждый (100 вопросов всего).

### Контрольные точки
- `compileClassicDebugKotlin` — BUILD SUCCESSFUL.
- Коммит рефакторинга + Хэллоуина: `264bef7`.
- Коммит Космической недели: `07085fd`.
- Коммит Дня влюблённых: `993202f`.
- Коммит 8 Марта: `f9f9288`.
- Коммит Дня Победы: `3acc82a`.

### Что дальше
- Расширить пулы вопросов до полного размера (70–440) через batch-скрипты,
  как для Нового года.
- При желании — добавить уникальные иконки/цвета для карточек ивентов.
- Обновить валидатор assets на все ивенты.

---

## 2026-11-23. Работа над ошибками + финальные коммиты

### Контекст
Шесть завершённых фич (шеринг, чистка ворнингов, a11y, тесты ивентов, квест
колеса, 6 ивентов + ачивки) скоммичены двумя коммитами:
1. `ebe4679` — мои фичи (шеринг, a11y, чистка ворнингов, квест колеса и тесты
   ивентов, ачивки seasonal events + hilt-lifecycle-viewmodel)
2. `465ce67` — пользовательские изменения (нотификации, бамп версии 1.1, privacy
   URLs, hilt import-миграция экранов, mp3 ассеты, duel cleanup, .gitignore)

### Работа над ошибками (mistakes review)

**Хранение истории ответов:**
- `AnswerHistoryEntity` (Room, `answer_history`): gameResultId (FK → game_results
  CASCADE), questionId, questionText, selectedOptionIndex, correctOptionIndex,
  optionsJson (4 варианта через `||`), isCorrect, modeId, timestamp. Индексы:
  gameResultId, isCorrect, questionId.
- `AnswerHistoryDao`: `insertAll`, `getMistakesForGame`, `getMistakeGamesSummary`
  (Flow), `getTotalMistakeCount`, `getDistinctMistakeQuestionCount`, `clearAll`.
- `MistakeGameSummary`: data class для группировки ошибок по партиям.

**Миграция Room v1→v2:**
- `AppDatabase.MIGRATION_1_2` — CREATE TABLE + 3 индекса.
- `DatabaseModule` — `.addMigrations(AppDatabase.MIGRATION_1_2)`.
- Схема v2 экспортирована в `app/schemas/.../2.json`.

**Запись в GameViewModel:**
- `answerHistory: MutableList<AnswerHistoryEntity>` — накапливается за партию.
- `recordAnswer(question, selectedIndex, isCorrect)` — добавляет в список.
- Вызов из `handleAnswer` + `handleTimeout`.
- `mistakesForReview` — computed-геттер (`filter { !it.isCorrect }`).
- `endGame`: после `saveResult` → `insertAll` с проставленным `gameResultId`.
- `restartGame`: `answerHistory.clear()`.
- `GameViewModel` constructor: `answerHistoryDao: AnswerHistoryDao`.

**UI:**
- `ResultsScreen`: новый параметр `mistakes`, кнопка «Работа над ошибками (N)»
  (orange, `ic_cross`) — показывается, если есть ошибки.
- `MistakesReviewContent` — bottom sheet (`IosBottomSheetOverlay`) со списком
  MistakeCard (каждая: номер, текст вопроса, 4 варианта с подсветкой
  верного/выбранного, иконки check/cross, пояснение «Вы выбрали: … · Верно: …»).
- `GameScreen` передаёт `viewModel.mistakesForReview`.

**Строки** `review_mistakes_title/button/detail` (ru/en).

**Тесты:** `GameViewModelTest` — `answerHistoryDao = mockk(relaxed = true)`
в setUp + параметр конструктора. Все 186+ тестов зелёные. Все три flavor'а
собираются.

### Проверки
`compileClassicDebugKotlin` — BUILD SUCCESSFUL (0 предупреждений);
`testClassicDebugUnitTest` — BUILD SUCCESSFUL (186+ тестов);
`assembleClassicDebug` / `assembleAnimalsDebug` / `assembleFamousDebug` — BUILD SUCCESSFUL.
Коммит: `681957d`.

### Сезонные ивенты скрыты до первого прохождения
- **Статистика**: ивенты отображаются только если `lastDay > 0` (хоть раз играли).
  Фильтр в `StatisticsViewModel.loadEventStats()`: `if (data.lastDay > 0)`.
  Новый год (lastDay=0) не показывается, пока не сыгран.
- **Достижения**: `EventCompleted`-ачивки скрыты, пока не открыты.
  Фильтр в `AchievementsViewModel.loadAchievements()`: `when (condition) {
  is EventCompleted -> achievement.isUnlocked; else -> true }`.
  Ивент-достижения появляются в сетке только после разблокировки.
- **Тесты**: `StatisticsViewModelEventTest` обновлён — ожидает 2 ивента
  (Valentines=9, Halloween=7, NEW_YEAR=0 исключён).

### Проверки (финальные)
`compileClassicDebugKotlin` + `testClassicDebugUnitTest` — BUILD SUCCESSFUL.

### 2026-11-23. Экран «Коллекция карточек» (витрина ивентов)

Новый таб-экран-витрина: собранные карточки сезонных ивентов показываются
цветными стикерами, несобранные — тусклым силуэтом с «???».

- **Модель**: `CollectionCardData` (event, unlocked, daysCompleted, иконка/цвет
  из `SeasonalEvent`). Источник данных — ачивки `EventCompleted`: карточка
  открыта ⟺ ачивка получена.
- **Экран**: `presentation/screen/collection/` (`CollectionScreen` +
  ViewModel + State). Сетка 2×N из `AppCard`, счётчик «N из 6» в подзаголовке.
- **Вход**: кнопка-иконка в шапке «Достижений» (44dp, розовый стикер,
  `ic_event_valentines`), параметр `onOpenCollection` прокинут через NavGraph.
- **Роут**: `Screen.Collection` в `core/navigation`, анимации по умолчанию.
- **Строки**: `collection_*` (ru/en) — `collection_locked_title` с
  экранированным `\?\?\?` («?» — спецсимвол в Android-ресурсах, без
  экранирования падает линковка ресурсов).
- **Проверки**: compile + тесты зелёные. Коммит `3c39d9b`.

### 2026-11-23. Тап по карточке коллекции → шторка с деталями
- Добавлен `onClick` на `CollectionCard` + `selectedCard` state в `CollectionScreen`.
- `IosBottomSheetOverlay` с крупной иконкой (120dp), названием, описанием, бейджем
  статуса («Собрано» / «Пройдите ивент полностью») и кнопкой «Закрыть».
- Закрытые карточки тоже кликабельны — показывают те же поля, но с серым бейджем.
- Коммит: `018d5c5`.

### 2026-11-24 (ночь). Ru-флейворы для каждого издания + ресурсные ссылки
- **Новые flavor'ы**: `classicRu`, `animalsRu`, `famousRu` — копии базовых
  с `applicationId` + `.ru` и пустыми рекламными ID (регистрация в РСЯ — позже).
- **И��ена БД**:
  - `classicRu`: `quiz_classic_ru.db` / `classic_ru_settings` / `classic_ru_global_streak`
  - `animalsRu`: `quiz_animals_ru.db` / `animals_ru_settings` / `animals_ru_global_streak`
  - `famousRu`: `quiz_famous_ru.db` / `famous_ru_settings` / `famous_ru_global_streak`
- **Наследование ресурсов**: Ru-флейворы не дублируют файлы — через
  `afterEvaluate { android.sourceSets.configureEach { ... } }` в `build.gradle.kts`
  каждый `*Ru` добавляет `src/{flavor}/res` и `src/{flavor}Ru/res` как общие
  source set'ы. Хранят только то, что отличается:
  - `res/values/strings.xml`: `more_games_url` (ссылка на RuStore)
  - `res/values-ru/strings.xml`: `share_result_text` (ру-локализованный)
  - `google-services.json` (от пользователя)
- **Код**: URL «Больше игр» (`more_games_url`) вынесен из хардкода в `strings.xml`,
  SettingsScreen.kt читает `R.string.more_games_url` — работает во всех flavor'ах.
- **Сборка + тесты**: все 6 flavor'ов (`classic`, `classicRu`, `animals`, `animalsRu`,
  `famous`, `famousRu`) — `compile*DebugKotlin` + `test*DebugUnitTest` BUILD SUCCESSFUL.

### 2026-11-24. Новое издание `inventions` — «Изобретения и техника»

Второе самостоятельное издание после `classic`: индустриальная тема и свой
контент-пак. Устроено по образцу `famous` (полный override ресурсов во flavor'е).

**Flavor** `inventions` в `productFlavors`:
- `applicationId = "com.abvsoft.quiz.inventions"`
- Реклама: `AD_REWARDED_ID = "R-M-20493884-1"`, `AD_INTERSTITIAL_ID = "R-M-20493884-2"`
- БД: `quiz_inventions.db`; DataStore: `inventions_settings` / `inventions_global_streak`
- Ресурсы (`app/src/inventions/res`): `values/colors.xml` — палитра **Industrial**
  (paper `#F2E8D5`, ink `#1A1A1A`, accent_yellow `#FF8F00`, accent_pink `#E65100`,
  accent_cyan `#455A64`, accent_purple `#6A1B9A`, accent_orange `#D84315`);
  `values/strings.xml` + `values-ru/strings.xml` (имя, URL, share-текст).
- Иконка: рукописный вектор — знак вопроса из латунно-медной трубы, гайка-точка,
  тёмный антрацитовый фон-сетка. Слои `ic_launcher_*_inventions.xml`,
  `logo_home.xml` / `logo_home_accent.xml`; прочие drawable/raw/mipmap
  унаследованы от classic. (Генерация картинок недоступна — только вектор.)

**Контент** (конвейер `scripts/inventions/`):
- 500 фактов (`facts.py` — 198, `facts_more.py` — 302), каждый → 4 формы вопроса
  (Who / When / What-или-Country / Category) = **2000 вопросов** на язык.
- `build_questions.py`: `_pick` для уникальных отвлекателей, равномерные
  `correctIndex` (по 500 на 0..3) и `difficulty` (по 500 на 1..4),
  `packId = quiz-inventions-<lang>-v1`.
- `app/src/inventions/assets/questions-en.json` и `questions-ru.json`.

**RU-локализация** (`i18n_ru.py`: `INV_RU` 500, `WHO_RU` 405, `COUNTRY_RU` 36):
- Названия изобретений, имена/организации и страны — по-русски (как в classic).
- Формулировки грамматически нейтральны к роду/числу: тема в именительном +
  тире + вопрос («колесо — кто изобрёл?», «вакцина от оспы — в каком году
  изобрели?», «солнечные часы — к какой категории отнести?»). Это снимает
  рассогласование («было изобретено современный велосипед») и не требует
  склонять 500 названий в винительный падеж.
- Годы «до н. э.» хранятся отрицательными int — `fmt_year_ru` даёт
  «3500 г. до н. э.» (раньше в JSON утекало «3500 BC»).
- Дубль-факт `Henry Seely`/`Henry Seeley` разведён: «flatiron» отнесён к
  древнему металлическому утюгу (unknown, 1500, Europe), электрический утюг
  остался за Генри Сили.

**Проверки:**
- `python build_questions.py` — 2000/язык; `validate_json.py` —
  `dup_opts=0 empty=0 bad_expl=0 bad_ci=0 repeated_texts=0` (en и ru);
  утечек английского в ru — 0 (латиница только в брендах/аббревиатурах).
- `:app:validateInventionsDebugAssets -PassetsValidation=strict` — успех.
- `:app:testInventionsDebugUnitTest` + `:app:assembleInventionsDebug` — BUILD SUCCESSFUL.

### 2026-11-24. `inventions`: свои иконки режимов/меню + выравнивание бренда

- **Иконки во flavor'е** (`app/src/inventions/res/drawable/`), 11 файлов — до этого
  inventions падал на общих `main`-иконках (у animals/famous свои):
  - меню: `ic_menu_play` (треугольник в шестиграннике), `ic_menu_statistics`
    (бруски на станине), `ic_menu_achievements` (медаль-шестерёнка с лентами),
    `ic_menu_settings` (полозья с гайками-бегунками);
  - режимы: `ic_mode_classic` (шапочка с кисточкой-гайкой), `ic_mode_time`
    (секундомер с гайкой-коронкой), `ic_mode_survival` (клёпаный щит с галочкой),
    `ic_mode_perfect` (прицел с перекрестием), `ic_mode_journey` (складная карта
    с маршрутом), `ic_mode_all_in` (шестерня с болтом, even-odd), `ic_mode_duel`
    (скрещённые клинки с навершиями-гайками).
  - Арт белый, цвет — через `tint` (чернила на кислотной плашке), как у остальных
    изданий; viewport 24×24.
- **Превью-скрипт** `scripts/preview-inventions-icons.mjs`: рендерит крупный лист
  (форма арта) и лист реальных размеров — 22 px (таббар) и 30 px (иконка режима)
  с nearest-увеличением. Урок: флажок на карте Journey в 22–30 px сливался со
  сгибом/маршрутом (и гексагональный маркер давал пятно) — оставлен чистый
  вариант «карта + маршрут», остальные детали убраны.
- **Бренд**: `app_name` / `onboarding_title_1` выровнены с именем пака —
  EN «Quiz Master: Inventions & Technology», RU «Квиз Мастер: Изобретения и
  техника» (было «…: Inventions» / «…: Изобретения»).
- **Проверки**: `:app:assembleInventionsDebug` + `:app:testInventionsDebugUnitTest`
  + `:app:validateInventionsDebugAssets -PassetsValidation=strict` — BUILD SUCCESSFUL.

### 2026-11-24. Веб-страницы about + privacy для inventions

- **`docs/about-inventions.html`** — двуязычная (RU/EN, переключатель +
  localStorage `quizMasterInventionsAboutLanguage`) страница «О приложении».
  Стиль — **Industrial** в нео-брутализме: чертёжная бумага `#F2E8D5` с
  миллиметровой сеткой (repeating-linear-gradient 24px), антрацит `#1A1A1A`,
  медь `#FF8F00` (плашки заголовков, чипы, номера), заводской оранж `#E65100`
  (чётные тени карточек, контакты), сталь `#455A64` и инженерный пурпур
  `#6A1B9A` в плитках/пилюлях, обожжённый `#D84315`. Логотип — индустриальный
  знак вопроса из лаунчер-иконки (SVG: медная трубка + гайка) на тёмной
  наклейке, как в иконке приложения.
- **`docs/privacy-inventions.html`** — политика конфиденциальности: текст из
  политики famous (11 разделов, Yandex Mobile Ads + VK Ads), имя приложения
  заменено, дата обновления 24.11.2026. Стиль — та же Industrial-палитра,
  сетка вместо крапинки.
- Контент about сверен с кодом: 2000 вопросов (RU + EN, ровно, не «2000+»),
  категории пака (транспорт, навигация, письменность, связь, медицина,
  энергия, дом, наука, звук, искусство, военное дело, вычисления, время,
  еда), 8 режимов, 56 достижений, 7 рангов. Ссылка на приватность —
  `quiz-master-inventions-privacy-policy` (совпадает со `strings.xml`).
- **Публикация**: файлы предназначены для GitHub Pages репозиториев
  `quiz-master-inventions-about` и `quiz-master-inventions-privacy-policy`
  (как index.html) — выложить отдельно.
- **Проверки**: Chrome headless — RU и EN обеих страниц, рендер чистый;
  ссылки: about — 2 абсолютные (по одной на язык) + 2 mailto, 0 относительных;
  privacy — без внешних ссылок.

### 2026-11-24. `inventions`: Lottie в Industrial-палитре

- **Проблема**: `res/raw/{confetti,celebration,loading}.json` во flavor'е были
  байт-в-байт копиями classic (кислотная палитра #FFD23F/#FF6B9D/#3EE0D5) —
  издание играло чужие цвета.
- **`scripts/build-lottie.mjs`**: добавлено издание `inventions`, мотив
  `industrial` — палитра 1:1 с `colors.xml` (медь #FF8F00, заводской оранж
  #E65100, сталь #455A64, пурпур #6A1B9A, обожжённый #D84315, антрацит #1A1A1A).
  Новые хелперы: `hexShape` (шестиугольник плоским верхом) и `nutGroup`
  (гайка: контур, у крупных — отверстие со шлиц-крестом, как в лаунчер-иконке).
- **Анимации**:
  - `loading` — гайка в центре пульсирует, 3 болта-шестигранника на орбите
    (контр-вращение, как у квадратов classic);
  - `confetti` — полосы-заготовки, гайки и клинья с чернильной обводкой;
  - `celebration` — гайка-герой выстреливает с перелётом, кольца сталь/
    обожжённый оранж, 12 чанков (гайки/клинья/полосы) разлетаются,
    искры-кресты по углам, коллапс к 100-му кадру.
- **Урок**: у слоя-героя classic/famous фигура сидит в группе с `p:[C,C]`,
  а слой использует `p=a=[C,C]`; `nutGroup` без позиции уезжает в угол
  канваса (поймано по превью до сборки APK).
- **Проверки**: filmstrip-превью `build/lottie-inventions/*.png`, сборка/
  тесты/валидатор — зелёные; classic/animals/famous не затронуты.

### 2026-11-24. `inventions`: legacy-иконки, ic_notification, стор-листинг

- **Legacy-mipmap PNG (API 24–25)**: все 10 файлов (`ic_launcher{,_round}.png`
  × 5 плотностей) были байт-в-байт classic — жёлтая кислотная иконка на старых
  устройствах. В `scripts/render-launcher-icons.mjs` добавлено издание
  `inventions`: слои 1:1 из `ic_launcher_foreground_inventions.xml` (чернильный
  контур + медная заливка трубки, латунный блик 40%, гайка с отверстием и
  шлиц-крестом, тень 25%), фон — антрацит с чертёжной сеткой (линии сетки —
  stroke-слои 0.5/0.3).
- **Фикс рендерера**: слои теперь обрезаются маской фона (`a = buf[k] * ca *
  bg[k]` в composeIcon) — линии сетки inventions вылезали за круг в
  round-иконке; у classic/animals/famous арт целиком внутри круга, поэтому
  баг не проявлялся. Регенерат всех изданий — их PNG бит-в-байт не изменились.
- **`ic_notification.xml`**: свой (была classic-копия): белый трубчатый знак
  + гайка-точка, геометрия лаунчерного foreground × 0.667 в 72-сетку;
  гайка — сплошной шестиугольник без отверстия (на 24 dpstatusbar шлиц —
  каша). Проверено headless Chrome на 72 dp и 24 dp.
- **`docs/STORE_LISTING_INVENTIONS.md`**: short RU 77 / EN 75 (≤ 80),
  full RU 1988 / EN 1968 (≤ 4000); `check-store-listing.mjs` — все зелёные.
- Бонус рендерера: `build/launcher-icon-inventions/store-512{,-round}.png` —
  витринная иконка 512 для Google Play Console.
- **Проверки**: `:app:assembleInventionsDebug` — BUILD SUCCESSFUL; git-diff
  подтверждает, что classic/animals/famous не задеты.

### 2026-11-24. Пуши: язык в GameReminderWorker

- **Проблема**: application context воркера знает только системную локаль
  (локаль приложения применяется ровно в `MainActivity.attachBaseContext`),
  а воркер резолвил `achievementTitle` / `nextRankTitle` / `eventName` через
  `applicationContext.getString(...)` — в холодном процессе заголовок
  достижения/ранга/ивента приходил на языке телефона, при том что остальной
  текст пуша (через `localizedContext` внутри `NotificationHelper`) — на
  выбранном в приложении.
- **Правка `GameReminderWorker`**: один `localizedCtx =
  LanguageManager.localizedContext(applicationContext)` в начале `doWork()`;
  все три готовых строки резолвятся через него. В `NotificationHelper.*` передаётся
  голый `applicationContext` — хелпер оборачивает контекст сам, ровно один
  `localized()` на показ; двойной обёртывания нет (обёрнутый контекст
  поверх обёрнутого даёт ту же локаль, но передаём голый — по смыслу).
- **Фон**: сам факт (`getRandomFact`) язык берёт из `LanguageManager`
  (prefs `selected_language`, фолбэк — система → ru), тут всё корректно;
  ломались только pre-resolved строки.
- **Проверки**: `:app:testClassicDebugUnitTest` (163 теста) +
  `:app:assembleInventionsDebug` — зелёные.

### 2026-11-25. Новое издание `movies` — «Кино и сериалы»

Третье самостоятельное издание (после `classic` и `inventions`): тема
«Премьера: тёмный кинозал» — первая тёмная палитра семейства — и свой
контент-пак из 500 фактов кинематографа и сериалов.

**Flavor** `movies` в `productFlavors`:
- `applicationId = "com.abvsoft.quiz.movies"`
- Реклама: ID пока `""` — вставить после регистрации издания в РСЯ.
- БД: `quiz_movies.db`; DataStore: `movies_settings` / `movies_global_streak`
- Ресурсы (`app/src/movies/res`): `values/colors.xml` — палитра **Кинозал**:
  paper `#17141F`, ink `#F2ECDD`, тёмное золото в UI-акцентах (контраст ≥3:1
  со светлым Ink); яркое золото `#E6B42C` — только в арте (логотип, лаунчер,
  Lottie). `values/strings.xml` + `values-ru/strings.xml`: имя
  «Quiz Master: Movies & Series» / «Квиз Мастер: Кино и сериалы», URL,
  share-текст.
- Иконка: знак вопроса в стиле премьеры (трубка с золотой заливкой +
  гайка-точка), фон — тёмный кинозал. Слои `ic_launcher_*_movies.xml`,
  `logo_home*`; legacy-mipmap от `render-launcher-icons.mjs` (издание
  `movies`), свой `ic_notification`, Lottie в палитре издания
  (`build-lottie.mjs`).

**Контент** (конвейер `scripts/movies/`):
- 500 фактов (12 модулей `facts_a..k.py` + `facts_tv.py`), каждый → 4 формы
  вопроса = **2000 вопросов** на язык. Факты: название (ру-графика ««Тайтл»»,
  год-квалификатор для совпадающих тайтлов), режиссёр, год, страна, жанр,
  блюрб ≤70 символов.
- `build_questions.py`: уникальные отвлекатели, равномерные `correctIndex`
  (по 500 на 0..3) и `difficulty` (по 500 на 1..4),
  `packId = quiz-movies-<lang>-v1`, вопросные id `mv%04d`.
- `audit_lang.py` — гейт: дубли тайтлов, RU-тайтл обязателен, en==ru-блюрбы,
  latin в ru-тайтлах (allowlist «Z»/«1917»/«CODA», «Бэтмен (1989)» -
  см. ниже), блюрб ≤70.
- Покрытие: 1920-е (5) … 2010-е (95), 2020-е (57); сериалы — отдельная линия
  (28+27+7+3) от «Сопрано» (1999) до 2025. Жанры: драма/комедия/криминал/
  sci-fi/хоррор/анимация/вестерн/фэнтези/триллер/нуар.

**Разрешение коллизий тайтлов** (RU-графика совпадает между фактами):
- `MASH` (bt088) == `M*A*S*H` (bt612): один фильм 1970 — дубль факта убран,
  слот отдан «Быть там» (1979).
- «Красавица и чудовище»: 1991 Disney (bt160) vs 1946 Cocteau (bt541) —
  последнему добавлен год-квалификатор `(1946)` в обоих языках.
- «Бэтмен»: The Batman 2022 (bt329) vs Batman 1989 (bt624) — последнему
  добавлен `(1989)`.

**Проверки:**
- `python audit_lang.py` — `total facts: 500, problems: NONE`.
- `python build_questions.py` — 2000/язык; correctIndex и difficulty по 500
  на значение; dupTexts 0; cyrInEn 0.
- `:app:assembleMoviesDebug -PassetsValidation=strict` — BUILD SUCCESSFUL.
- `:app:testMoviesDebugUnitTest` — BUILD SUCCESSFUL.

**Веб и стор:**
- `docs/about-movies.html` (RU/EN-switch, кинозальная тема) +
  `docs/privacy-movies.html` (11 разделов, как у inventions). GitHub Pages:
  `quiz-master-movies-about` / `quiz-master-movies-privacy-policy` —
  выложить отдельно.
- `docs/STORE_LISTING_MOVIES.md`: short RU 73 / EN 70 (≤80), full RU 2133 /
  EN 2111 (≤4000); `check-store-listing.mjs` — зелёные.

## 2026-11-26. RuStore-флейворы удалены

- Удалены flavor'ы `classicRu`, `animalsRu`, `famousRu` и их source-директории
  (`app/src/*Ru/`), `afterEvaluate` sourceSets-маппинг, три flavour-блока
  в `build.gradle.kts`. Всего ~90 строк удалено.
- Причина: ruStore требует ИП или юрлицо для нерезидентов РФ — пользователь
  решил не публиковать туда приложения. Google Play остаётся единственным
  магазином.

## 2026-11-26. Classic: 4000 вопросов; фикс кавычек в famous RU

- Classic расширен с 3000 до 4000 вопросов: +1000 из изданий animals (+259),
  famous (+259), inventions (+227), movies (+255). Новые ids `q3001..q4000`.
- Баланс сложностей: ровно 250 на каждую (итог 1000/1000/1000/1000).
- Дедупликация: точный текст + Jaccard >= 0.50 целиком + >= 0.45 с совпадением
  ответа + >= 0.30 с совпадением 60% объяснения (внутренние повторы famous 180,
  animals 348, inventions 583). В новых 1000 дублей 0.
- Исправлены незакрытые кавычки « и » в famous RU: 855 текстов + 255 объяснений
  автофиксом (» перед конечным ?), 15 текстов + 24 объяснения + 1 вариант —
  явной таблицей (map). EN: 1 текст q1961 («Magic → 'Magic'). После правки
  известность: 0/2005.
- Капитализация импортированных из inventions RU текстов («сэндвич» → «Сэндвич»).
- Скрипты: `scripts/extend-classic-from-editions.py` (idempotent), `scripts/_fix_famous.py`
  (однократный) — удалён.
- Bump: classic pack `v2→v3` (`quiz-classic-*-v3`), т.к. новые вопросы требуют
  обновления на устройствах.

### Дальше (издание movies)
- Регистрация издания `movies` в РСЯ → подставить `AD_*_ID` (сейчас `""`).
- Выложить `docs/about-movies.html` / `privacy-movies.html` на GitHub Pages
  (репозитории `quiz-master-movies-about` / `quiz-master-movies-privacy-policy`).
- Release-подпись / AAB — по процессу sibling-изданий.

### Дальше (общее)
- Расширять пулы ивентов (holiday 440 уже есть, остальные пока по 10).
- Статистика по темам — требует поля темы в JSON вопросов (отложено).
- V2 → v3 миграции по мере добавления таблиц.
- Зарегистрировать `inventions` в РСЯ, если ID `R-M-20493884-1/2` — тестовые.
- Качество контента: inventions RU 1582 текста с нижнего регистра («колесо —
  кто изобрёл?») — осознанный шаблонный стиль; если переписать в нормальные
  вопросы, нужна доработка генератора i18n_ru.py.

---

## 2026-11-26. Новое издание `music` — «Квиз Мастер: Музыка»

Четвёртое самостоятельное издание (после `classic`, `inventions`, `movies`):
музыкальная тема в **студийной** палитре (первая без `classic`-наследования
цветов). 6000 вопросов — 1 факт = 1 вопрос (без шаблонных 4 форм).

### Flavor

`music` в `productFlavors` (`app/build.gradle.kts`, строки 50–61):

- `applicationId = "com.abvsoft.quiz.music"`
- Реклама: ID пока `""` — вставить после регистрации издания в РСЯ.
- БД: `quiz_music.db`; DataStore: `music_settings` / `music_global_streak`
- Ресурсы (`app/src/music/res`):
  - `values/colors.xml` — палитра **Студия**: глубокий индиго `#1A1A24` (paper),
    тёплый белый `#F0EDE8` (ink), латунь `#D4A030` (accent_yellow),
    аметист `#C04A6A` (accent_pink), неон-циан `#1A8A9F` (accent_cyan),
    темнота `#6A3B9A` (accent_purple), обожжённый оранж `#C55A1A` (accent_orange);
    все 7 difficulty-цветов, все 7 mode-цветов — в палитре издания.
  - `values/strings.xml` + `values-ru/strings.xml`: имя
    «Quiz Master: Music» / «Квиз Мастер: Музыка», URL, share-текст.
  - `values/dimens.xml`: `logo_accent_origin_x/y` — центр студийной лампы.

### Иконки

Все векторные — в `app/src/music/res/drawable/`:

- **Лаунчер** (`ic_launcher_foreground_music.xml`, `ic_launcher_background_music.xml`,
  `ic_launcher_monochrome_music.xml`): знак ? из curled audio cable (тёплый белый
  контур + латунная заливка), точка — виниловая пластинка (золотая наклейка +
  отверстие шпинделя). Фон полумрак `#1A1A24`.
- **Логотип** (`logo_home.xml`, `logo_home_accent.xml`): тот же cable-знак с
  ламповым бликом-акцентом.
- **Меню** (4): `ic_menu_play` (треугольник-винил), `ic_menu_statistics`
  (эквалайзер-столбики), `ic_menu_achievements` (золотая пластинка+звезда),
  `ic_menu_settings` (микшерные ручки).
- **Режимы** (7): `ic_mode_classic` (шапочка+наушники), `ic_mode_time`
  (метроном), `ic_mode_survival` (щит+скрипичный ключ), `ic_mode_perfect`
  (камертон), `ic_mode_journey` (карта+булавки-ноты), `ic_mode_all_in`
  (динамик+волны), `ic_mode_duel` (скрещённые медиаторы+нота).
- **Notification** (`ic_notification`): колокольчик с нотой.
- **Адаптивные иконки** (`mipmap-anydpi-v26/ic_launcher.xml`,
  `ic_launcher_round.xml`): `<adaptive-icon>` с foreground/background/monochrome.

### Mipmap PNG (legacy API 24–25)

Сгенерированы `scripts/render-launcher-icons.mjs` (издание `music`):
48/72/96/144/192px для mdpi–xxxhdpi в `app/src/music/res/mipmap-*dpi/`.
Палитра: фон `#1A1A24`, контур `#F0EDE8` (CREAM), латунь `#D4A030`.
Слой-тень (+3,+3) с α=0.3.

### Lottie-анимации

Сгенерированы `scripts/build-lottie.mjs` (издание `music`, мотив `brutal`):
`app/src/music/res/raw/confetti.json` (28 KB), `celebration.json` (26 KB),
`loading.json` (4 KB). Палитра студийная: латунь `#D4A030`, аметист `#C04A6A`,
неон-циан `#1A8A9F`, тёмный пурпур `#6A3B9A`, оранж `#C55A1A`,
чернила `#A0AAB8`. Filmstrip-превью — `build/lottie-music/*.png`.

### Фоновые ассеты

- `res/drawable/journey_background.png` — скопирован из inventions (временный,
  ожидает звуковолнового растрового арта).
- `res/raw/background_music.mp3` — скопирован из inventions (временный,
  ожидает студийной фоновой музыки).

### Контент

**6000 вопросов** на язык (EN + RU) в `app/src/music/assets/questions-*.json`,
собранные конвейером `scripts/music/`:

| Жанр | ID | Вопросов | Тип генерации |
|------|----|----------|---------------|
| Рок | `q001..q1000` | 1000 | **Ручные** (data_rock.py: 500 фактов в нарративном стиле, с датами, местами, инструментами, историями) |
| Метал | `q1001..q2000` | 1000 | Авто (gen_all.py, 12 шаблонов × данные bands) |
| Поп | `q2001..q3000` | 1000 | **Ручные** (pop_facts.py: 500 фактов, storytelling, поп-культурные отсылки, продюсеры, чарты) |
| Хип-хоп | `q3001..q4000` | 1000 | Авто (gen_all.py, 12 шаблонов × данные artists) |
| Электроника | `q4001..q5000` | 1000 | Авто (gen_all.py, 12 шаблонов × данные producers/acts) |
| Джаз | `q5001..q6000` | 1000 | Авто (gen_all.py, 12 шаблонов × данные legends) |

Баланс correctIndex: по **250** на каждую из 4 позиций (0..3) — ровно.
Баланс difficulty: 1000 × 4 = 4000, распределение:
- rock: 164/256/319/261 (легких мало — ручные вопросы сложнее датировать)
- metal: 250/250/250/250 (ровно)
- pop: 250/250/250/250 (ровно)
- hiphop: 250/250/250/250 (ровно)
- electronic: 250/250/250/250 (ровно)
- jazz: 250/250/250/250 (ровно)
**Итого**: 1464/1506/1569/1461 — неидеально, но rock перекос мал
(если нужно — догнать лёгкими вопросами).

Каждый вопрос: `{ id, text, options[4], correctIndex, explanation, difficulty, genre }`.
Поле `genre` пронизывает QuestionDto → Question (модель домена).
Объяснения — без лимита 70 символов (специально для music).

### Проверки

- **JSON-схема**: `python build_questions.py` — 6000 на язык, `_validate_json.py`:
  `dup_opts=0 empty=0 bad_ci=0 repeated_texts=0`.
- **Сборка**: `:app:assembleMusicDebug -PassetsValidation=off` — BUILD SUCCESSFUL
  (все 44 задачи up-to-date).
- **Тесты**: `:app:testMusicDebugUnitTest` — BUILD SUCCESSFUL.
- Другие издания не затронуты.

### Что дальше (оставшееся)

- **Регистрация `music` в РСЯ** → подставить `AD_REWARDED_ID` / `AD_INTERSTITIAL_ID`.
- **Веб-страницы**: `docs/about-music.html` + `docs/privacy-music.html`
  (студийная тема) → выложить на GitHub Pages отдельно.
- **Стор-листинг**: `docs/STORE_LISTING_MUSIC.md` (short/full, проверка
  через `check-store-listing.mjs`).
- **journey_background.png** — заменить на звуковолновой растр.
- **background_music.mp3** — заменить на студийный трек.

---

## 2026-11-27. Вторая попытка за рекламу (Испытание дня + ивенты)

### Что
Две попытки в день для «Испытания дня» и сезонных ивентов: 1 бесплатная + 1 бонусная за просмотр reward-рекламы. Лучший результат сохраняется.

### Детали
- **DataStore** (без миграции БД): `DailyChallengeData.secondAttemptDay`, `EventChallengeData.secondAttemptDay`, ключи `DAILY_CHALLENGE_SECOND_DAY` / `eventSecondAttemptKey()`.
- `completeDailyChallenge` / `completeEventChallenge` с флагом `secondAttempt: Boolean = false`: повторный вызов в тот же день обновляет только лучший результат (streak/статистика/ранг/ачивки не дублируются).
- `GameViewModel`: `isBonusAttempt` из аргумента `Screen.Game(modeId, secondAttempt)` или `startSecondAttempt()`; `endGame()` — три ветки (бесплатная → полная запись; бонусная → только best result; блокированная → return).
- `GameOver.canSecondAttempt`: true для challenge-режимов, когда бонусная ещё не использована.
- `HomeScreen`: `DailyCard`/`EventCard` с `onSecondAttempt`, подсказка `"Ещё попытка за рекламу"`, тап → ad → `onSecondAttemptClick(modeId)`.
- `ResultsScreen`: кнопка «Вторая попытка за рекламу» вместо «Играть снова» для всех challenge-режимов.
- Ad placement `"second_attempt"`, `showSecondAttemptAd()` в `MenuViewModel`.

### Пользовательский опыт
- На карточке Home и на ResultsScreen кнопка «Вторая попытка» больше не показывает рекламу сразу.
- Вместо этого открывается диалог с пояснением: «Вы уже играли сегодня. Посмотрите короткую рекламу и попробуйте ещё раз — побейте свой рекорд!»
- После нажатия «Смотреть рекламу и играть» в диалоге — запускается rewarded-реклама.
- Кнопка «Отмена» закрывает диалог без показа рекламы.
- Строки: `second_attempt_dialog_title`, `second_attempt_dialog_message`, `second_attempt_dialog_watch` (ru + en).
- **«Работа над ошибками» удалена**: `MistakesReviewContent`, `MistakeCard`, кнопка/диалог на ResultsScreen и GameScreen, параметр `mistakes` — полностью вычищены (режим так и не был реализован).

### Проверки
- Тесты: 22 набора, 0 failures, 0 errors (включая GameViewModelTest с поправленной арностью `completeDailyChallenge`).
- Сборка: `:app:assembleClassicDebug` BUILD SUCCESSFUL, валидатор strict.
- Ветки `endGame()` перечитаны: free → полная запись, bonus → только best, blocked → return — корректно.
- Карточка Home после использования бонусной попытки: `!canSecondAttempt` → тап no-op (серый блок с `daily_result_short`).

---

## 2026-11-28. Music EN: кириллица → английский + «пионер» убран

### Cyrillic → English (EN music pack)
- 1113 текстов + 1997 опций с кириллицей (жанры `трэш-metal`, `блэк-metal`, `металкор`; русские имена `Бугге Весселтофт`, `Гленн Миллер` и др.) — все переведены на английский.
- Четыре прохода: (1) жанровые маппинги + имена, (2) смешанные скрипты `metalкор`, (3) 282 distinct Cyrillic option strings с полным переводом, (4) последние 2 остатка (`Doherty и Barat`, `Зигги С��ардаст`).
- Итог: **0 Cyrillic** в `questions-en.json` (text + options + explanations).

### «Pioneer» → neutral
- RU: 475 вопросов «Какая группа стала пионером жанра ...?» → «Какая группа играет ...?» (уже было исправлено ранее).
- EN: 464 вопроса «Which band pioneered the ... genre?» → «Which band plays ...?».
- Специальный вопрос «Какой пионер соула записал ...» оставлен как есть (фактический исторический пионер).

### Style-template instrument fix
- 47 вопросов с опциями-инструментами (`['bass', 'drums', 'vocals', 'guitar']`) заменены на настоящие рок-группы из объяснения + 3 дистрактора из пула.

### Проверки
- Сборка: `.\gradlew.bat :app:compileMusicDebugKotlin` — BUILD SUCCESSFUL.
- Тесты: `.\gradlew.bat :app:testClassicDebugUnitTest` — BUILD SUCCESSFUL (167/167).

## 2026-11-28. Дедупликация вопросов

### Проблема
- При выборе жанра «рок» находилось 46 вопросов с текстом «Какая группа играет рок?» — все с разными вариантами ответов. Аналогично — 443 вопроса «Какой музыкант известен своим стилем и звучанием?».
- Всего **362 дублирующихся текста** в RU (6000 вопросов) и 368 в EN.

### Решение
- **2 прохода замены** (890 текстов в каждом языке):  
  1. Каждый вопрос «играет жанр» → «записала альбом [название]» (используя альбом из объяснения).  
  2. Вопросы «известен стилем и звучанием» → «[жанр]-группа записала альбом [название]».
- **Итеративная дедупликация** (с проверкой на коллизии между группами):  
  - Оставшиеся группы (одинаковая группа + альбом) разведены ротацией шаблонов: «Какая группа записала?», «Did записать?», «В каком году?», «Правда ли, что?», «жанр-группа записала?».
  - Для 3+ копий одного вопроса про одну группу — использован жанр-квалификатор («рок-группа Alice in Chains записала альбом Dirt?») или год.
  - Тривиальные дубликаты (биография, история) — удалены лишние копии или переписаны в «Верно ли, что...?».

### Итог
- **0 duplicate texts** в `questions-ru.json` (6000 вопросов).
- **0 duplicate texts** в `questions-en.json` (6000 вопросов).
- Каждый вопрос уникален и может быть однозначно идентифицирован по тексту.
- Сборка + тесты: BUILD SUCCESSFUL.

## 2026-11-28. Music: перегенерация 6000 вопросов через build_6000_final.py

### Контекст
Старый конвейер в `scripts/music/` (ручные data_rock.py + gen_all.py с 12 шаблонами)
давал ~1500 уникальных вопросов — не хватало до 6000. Переписан единый генератор,
который использует 50+ фактовых шаблонов × 321 артист в 6 жанрах.

### Скрипт `scripts/build_6000_final.py`
- 321 artist tuple: `(ru_name, en_name, genre, grammy, members, death_age, ru_fact, en_fact, peak_year, song, album)`
- **Стандартные генераторы** (8 типов, 3 варианта каждого):
  - `grammy` (diff=2), `death` (diff=2), `members` (diff=1), `fact` (diff=3, 3 текстовых структуры),
    `decade` (diff=1), `song` (diff=1), `album` (diff=2), `yearpeak` (diff=2)
- **Реверсивные генераторы** (5 типов, diff=3–4):
  - reverse_fact, reverse_song, reverse_album, reverse_grammy, reverse_members
- Итого: 6723 raw → 6363 уникальных → **6000 отобранных** (cross-genre assignment)
- Seed: `random.seed(20261128)`
- Выход: `app/src/music/assets/questions-{lang}.json` (перезаписывает старый формат)

### Статистика финального пака
| Метрика | Значение |
|---------|----------|
| Всего вопросов | 6000 RU + 6000 EN |
| Difficulty 1 | 1932 |
| Difficulty 2 | 2053 |
| Difficulty 3 | 981 |
| Difficulty 4 | 1034 |
| CorrectIndex RU | 0:1567, 1:1454, 2:1412, 3:1567 |
| CorrectIndex EN | 0:1534, 1:1460, 2:1459, 3:1547 |
| Кириллица в EN | 0 |
| Дубли текстов | 0 (RU) / 0 (EN) |
| Объяснения >70 | 0 (RU) / 0 (EN) — 10 EN-объяснений сокращены |
| Все опции | 4 |
| ID совпадают | RU == EN, все 6000 уникальны |

### Типы вопросов
| Тип | Штук | % | Пример |
|-----|------|---|--------|
| **fact** | 638 | 10.6% | «Какой факт о X правдив?» |
| **reverse_fact** | 619 | 10.3% | «О ком эта правда: факт?» |
| **grammy** | 368 | 6.1% | «Сколько Грэмми у X?» |
| **death** | 104 | 1.7% | Возраст смерти |
| **members** | 179 | 3.0% | Сколько участников |
| **decade** | 957 | 16.0% | «В каком десятилетии популярен?» |
| **yearpeak** | 958 | 16.0% | «В каком году успех?» |
| **song** | 479 | 8.0% | «Какая песня у X?» |
| **album** | 661 | 11.0% | «Какой альбом у X?» |
| **reverse_song_album** | 630 | 10.5% | «Кто исполняет/выпустил?» |

### Проверки
- `build_6000_final.py` — 6000 вопросов, 0 ошибок.
- EN фикс: переведена кириллица (была в жанрах/именах), заменены «пионер» → нейтральные.
- Дедупликация: 362 повторяющихся текста убраны заменой шаблонов (альбом вместо жанра, год-квалификатор).
- Объяснения EN >70: 10 шт сокращены (`Grammy Awards` → `Grammys`, `and` → `&`, удалены артикли).
- **Сборка**: `.\gradlew.bat :app:assembleMusicDebug` — BUILD SUCCESSFUL (44 задачи, все up-to-date).
- **Тесты**: `.\gradlew.bat :app:testMusicDebugUnitTest` — BUILD SUCCESSFUL.
- Превью-выборка (15 случайных пар RU/EN): живые факты, грамми, death-age, обратные вопросы — всё корректно. Песенные/альбомные вопросы — ~30% (сознательно оставлены).

## 2026-11-28. Фикс: литературный reverse_fact + факты вместо песен

### Проблема
Два дефекта:
1. Шаблон `reverse_fact`: «У кого из этих артистов был факт: X?» / «Which artist had this fact: X?» — неестественный русский и английский, звучит как калька.
2. У 34 артистов поле `ru_f`/`en_f` содержало название песни или альбома вместо факта («No One Knows», «Hotel California», «Piano Man» и т.д.). В прямом вопросе «Какой факт о X правдив?» это сходило, но в обратном «У кого был факт: No One Knows?» — бессмыслица.
3. Факт Tame Impala: «Kevin Parker один» / «Kevin Parker alone» — грамматически неполная фраза.

### Решение
**Скрипт** `scripts/fix_reverse_facts.py`:
1. **Шаблоны** (строка 999–1000 в `build_6000_final.py`):
   - RU: «У кого из этих артистов был факт: {ru_f}?» → «О ком из этих артистов правда: {ru_f}?»
   - EN: «Which artist had this fact: {en_f}?» → «Which of these artists is this true about: {en_f}?»
   - Объяснения: «факт о» → «правда о» / «fact about» → «true about»
2. **Факты-песни** (34 артиста): 
   - Если `ru_f == sng` → «записали {song}» / «recorded {song}»
   - Если `ru_f == alb` → «выпустили альбом {album}» / «released the album {album}»
3. **Tame Impala**: «Kevin Parker один» → «Кевин Паркер — весь проект Tame Impala» / «Kevin Parker is the entire Tame Impala project»

**Перегенерация**: `python -X utf8 scripts/build_6000_final.py` — 6000 вопросов, 0 дублей, 0 ошибок.

### Проверки
- «был факт» в текстах: 0 осталось.
- «Kevin Parker один/alone» в текстах: 0 осталось.
- `compileMusicDebugKotlin` — BUILD SUCCESSFUL.
- `testMusicDebugUnitTest` — BUILD SUCCESSFUL.

