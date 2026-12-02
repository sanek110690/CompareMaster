# PROJECT_STATE — Compare Master

Журнал разработки форка. Читается вместе с `AGENTS.md`.

**Родословная:** `TrueOrFalse` → `Quiz Master` (4 варианта ответа) → **Compare Master**
(сравнение двух сущностей). Родительские репозитории из этой папки не трогаем.

## Параметры проекта

| Что | Значение |
|---|---|
| Пакет | `com.abvsoft.compare` |
| applicationId | `com.abvsoft.compare.classic` |
| Flavor | один — `classic` |
| minSdk / targetSdk | 24 / 36 |
| versionCode / versionName | 1 / 1.0 |
| Репозиторий | https://github.com/sanek110690/CompareMaster |

Сборка и проверки:

```bash
.\gradlew.bat :app:assembleClassicDebug       # BUILD SUCCESSFUL (2026-12-02)
.\gradlew.bat :app:testClassicDebugUnitTest
```

## Тема «Книга рекордов»

Светлая, тёплая, «наградная». Не тёмная, не кислотная — осознанный уход от
палитры Quiz Master.

| Роль | Ключ | Цвет |
|---|---|---|
| Фон-пергамент | `AppBg` | `#FAF6EC` |
| Плашки | `AppSurface` | `#F0E9D8` |
| Карточки | `CardBg` | `#FFFFFF` |
| Текст-чернила | `AppInk` | `#23324A` |
| Вторичный текст | `AppInkMuted` | `#7A8699` |
| Основной акцент | `AppAccent` | `#1E4E8C` |
| Акцент тёмный | `AppAccentDark` | `#163A69` |
| Акцент светлый | `AppAccentLight` | `#4A7BC0` |
| Золото | `AppGold` | `#D4A017` |
| Золото светлое | `AppGoldLight` | `#E8B84B` |
| Разделители | `AppDivider` | `#DCD3BF` |
| Верно | `AppCorrect` | `#4C9A5C` |
| Ошибка | `AppError` | `#C0392B` |

Файлы: `core/theme/NeutralColor.kt`, `CompareMasterTheme.kt`, `NeutralType.kt`,
`res/values/colors.xml` (включая `mode_*` и `difficulty_*`).

## Экраны

Маршруты — `core/navigation/Screen.kt`: Home, ModeSelection, Game, Statistics,
Settings, Journey, Wheel, DuelSetup, Duel, Achievements, Collection.

### Главная — готова

`presentation/screen/home/HomeScreen.kt`

- Нижнего таббара нет (удалён полностью).
- Слева колонка: колесо, испытание дня, события. Справа: настройки,
  статистика, достижения. По центру — монограмма `VS` и золотая кнопка PLAY.
- Огонька серии и монет на главной нет.
- Фон собирается кодом, без растровых ассетов (`HomeBackground`):
  вертикальный градиент бумаги `#FAF6EC → #F6EEDC → #EFE3C9`, пульсирующее
  золотое свечение за кнопкой PLAY (10–24 % альфы, 4.2 с, туда-обратно) и
  контурные фигуры по краям (7–22 % альфы) — приём `DecorShapes` из Quiz Master,
  перекрашенный в палитру «книги рекордов».
- Круглые кнопки: белый круг, золотая обводка, мягкая тень.

### Выбор режима — готова

`presentation/screen/menu/ModeSelectionScreen.kt`

- `HorizontalPager`-карусель: активная карточка 1.0 / alpha 1.0, соседние
  0.86 / alpha 0.45; `contentPadding` 46 dp, `pageSpacing` 14 dp.
- Круглые стрелки по бокам: плавный `animateScrollToPage`, гаснут до 22 %
  на первой и последней карточке; круг 38 dp, зона нажатия 48 dp.
- Верхняя панель: круглая «назад», заголовок, пилюля сложности с диалогом
  (чипы) — сложность меняется здесь, без ухода в настройки.
- Точки-индикатор и подсказка о свайпе под каруселью.
- Подпись кнопки карточки: `play_button`, для Journey — `mode_card_open`,
  для Duel — `mode_card_setup`.

### Игра — прототип

`presentation/screen/game/GameScreen.kt` (`CompareGameScreen`)

Две карточки сущностей и `VS` между ними; выбор карточки, подсветка верной,
счёт. **Пока это макет:** 5 раундов захардкожены в композиции, тексты
(«Кто тяжелее?», «← Назад») — прямо в Kotlin, параметры маршрута `Screen.Game`
не читаются (`toRoute<Screen.Game>()` закомментирован в `NavGraph.kt`).

## Режимы

`domain/model/GameMode.kt` — 14 объектов. В карусель выведены 7:
Classic, TimeAttack, Survival, Perfect, AllIn, Journey, Duel.
Daily, Holiday, Halloween, SpaceWeek, Valentines, WomensDay, VictoryDay —
в модели, но в карусель не попадают.

## Контент

`app/src/classic/assets/questions-ru.json` / `questions-en.json` — унаследованы
от Quiz Master, формат **4 варианта + correctIndex**. Механика сравнения
в модели данных пока не отражена: `domain/model/Question.kt` всё ещё
`options[4] + correctIndex`.

## Что дальше

1. **Подключить настоящий игровой цикл.** `GameViewModel` и `ResultsScreen`
   написаны, но не используются — маршрут `Game` рендерит макет
   `CompareGameScreen` напрямую.
2. **Убрать хардкод из `CompareGameScreen`.** Строки — в `strings.xml` (ru + en),
   раунды — из репозитория.
3. **Переименовать наследство:** `TrueOrFalseApp` (`TrueOrFalseApp.kt`) и
   `TrueOrFalseTheme` (`Theme.kt`) — на `CompareApp` / `CompareTheme`.
4. **Модель сравнения.** `Entity(id, name, attributes{})` + генератор пар
   (см. `AGENTS.md`), конвейер `entities-*.json`.
5. **Свои HTML-страницы.** `docs/about-classic.html` пока унаследован от
   Quiz Master; политика конфиденциальности для Compare Master не написана.
6. **Ключ подписи.** В `app/signing/` лежат `quiz_master_*.jks` — не в git,
   но для `com.abvsoft.compare` нужен свой ключ.

## Журнал

### 2026-12-02

- Главная: убран растровый фон `home_bg.png` (9:16 не покрывал экраны 9:20,
  `Crop` срезал декор). Вместо него — кодовая композиция с пульсирующим
  золотым свечением и контурными фигурами. Вес APK уменьшился на ~1.5 МБ,
  исходник перенесён в `docs/art/home_bg.png`.
- Карусель режимов: добавлены круглые стрелки по бокам, гаснущие на краях;
  `contentPadding` поджат, чтобы карточка не заезжала под стрелки.
- Git: старый `.git` (56 МБ истории Quiz Master, remote на `Quiz.git`) удалён,
  репозиторий инициализирован заново и привязан к `CompareMaster.git`.
  В `.gitignore` добавлены `*.jks`, `*.keystore`, `**/*_report.txt`.
- Документация: `README.md` переписан под Compare Master (был от «Правды или
  лжи»). Quiz-специфичные доки перенесены в `docs/_inherited/`, страницы
  `about-*`/`privacy-*` остальных изданий удалены — остался `about-classic.html`.

### 2026-12-01

- Форк создан: проект скопирован из Quiz Master, пакет переименован в
  `com.abvsoft.compare`, лишние flavor'ы удалены, остался `classic`.
- Палитра «Книга рекордов»: `NeutralColor.kt`, `CompareMasterTheme.kt`,
  `NeutralType.kt`, `colors.xml` (включая цвета режимов и сложностей).
- Главная переписана: убран таббар и верхняя плашка, круглые кнопки по бокам,
  монограмма `VS`, золотая кнопка PLAY. Все подписи вынесены в `strings.xml`
  (ru + en).
- Выбор режима переписан с наследованного списка карточек на карусель
  `HorizontalPager`; сложность вынесена в пилюлю с диалогом.
- Экран игры: макет сравнения двух сущностей (`CompareGameScreen`).

## Наследство от Quiz Master

`docs/_inherited/` — доки, которые к Compare Master не относятся, но могут
пригодиться как образец: стор-листинги изданий, release notes 1.1,
`WEB_ABOUT.md`, `shelf_ui.md`, `MUSIC_CLEANUP.md`, списки изображений.

`docs/BACKGROUND_ART.md` — бриф на растровый фон главной, если когда-нибудь
захочется вернуться к картинке вместо кодовой композиции.
