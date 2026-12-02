# Compare Master

Android-игра-викторина: на экране два варианта — нужно выбрать правильный.
Форк «Квиз Мастера» (`Quiz Master`) с собственным UI и визуальной темой
**«Книга рекордов»**.

Пакет `com.abvsoft.compare`, один flavor `classic`
(appId `com.abvsoft.compare.classic`).

## Статус

Ранний прототип. Готовы домен, движок и экраны главной/режимов/игры,
ведётся переработка presentation-слоя.

## Тема

- **Палитра:** кремовый пергамент `#FAF6EC`, королевский синий `#1E4E8C`,
  латунное золото `#D4A017`, чернильный текст `#23324A`.
- **Фон главной:** тёплый бумажный градиент, пульсирующее золотое свечение
  за кнопкой PLAY и контурные фигуры по краям (без растровых ассетов).
- **Карусель режимов:** `HorizontalPager`, соседние карточки уменьшены
  и притушены, стрелки листания по бокам.

## Стек

Kotlin, Jetpack Compose (Material 3), Room, DataStore, Navigation Compose,
Lottie, Yandex Mobile Ads (ID пока не подключены).

## Сборка

```bash
.\gradlew.bat :app:assembleClassicDebug     # debug APK
.\gradlew.bat :app:testClassicDebugUnitTest # unit-тесты
```

## Структура

```
app/src/main/java/com/abvsoft/compare/
  core/           тема, навигация, утилиты
  domain/         модели, движок игры, режимы
  data/           Room, DataStore, репозитории
  presentation/   экраны и компоненты Compose
app/src/classic/  ресурсы и контент издания
docs/             документация и арт
scripts/          контент-конвейер
```

## Правила проекта

- Все UI-тексты — только в `strings.xml` (`values` + `values-ru`), хардкод
  строк в Kotlin запрещён.
- Цвета в UI — только через ресурсы и объект палитры.
- Секреты подписи (`*.jks`, `keystore.properties`, `local.properties`)
  в репозиторий не попадают.
