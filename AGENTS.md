# AGENTS.md — Compare Master («Compare Master»)

Этот файл читается в каждой сессии форка. Базовые методики — в репозитории-родителе
`C:\Users\alexb\AndroidStudioProjects\TrueOrFalse` (его `AGENTS.md` и `docs/`).

## Что это за проект

**Compare Master** — игра-сравнение. Форк «Quiz Master» с другой механикой:
вместо вопроса с 4 вариантами ответа — две сущности и атрибут для сравнения.

**Пример:** «Кто выше? Слон (3.2 м) vs Жираф (5.5 м)» — пользователь выбирает правильную сущность.

## Ключевые отличия от Quiz Master

| Что | Quiz Master | Compare Master |
|---|---|---|
| Формат вопроса | `text + options[4] + correctIndex` | Две сущности + атрибут |
| Модель данных | `Question` | `Entity(id, name, attributes{key: value})` |
| Контент | `questions-*.json` | `entities-*.json` + генератор сравнений |
| Экран игры | 4 карточки/кнопки | 2 карточки: «слева — справа» |
| Пакет | `com.abvsoft.quiz` | `com.abvsoft.compare` |
| Режимы | 8 + Daily + Duel | Под механику сравнения |

## Модель данных (entities.json)

```json
{
  "edition": "classic",
  "language": "ru",
  "entities": [
    {
      "id": "elephant",
      "name": "Слон",
      "imageUrl": "images/elephant.jpg",
      "category": "animals",
      "attributes": {
        "weight": 6000,
        "height": 3.2,
        "speed": 25,
        "lifespan": 60,
        "year_discovered": 1758
      }
    }
  ],
  "attribute_meta": {
    "weight": {"unit": "кг", "icon": "⚖️", "question_ru": "Кто тяжелее?", "question_en": "Who is heavier?"},
    "height": {"unit": "м", "icon": "📏", "question_ru": "Кто выше?", "question_en": "Who is taller?"},
    "speed": {"unit": "км/ч", "icon": "⚡", "question_ru": "Кто быстрее?", "question_en": "Who is faster?"},
    "lifespan": {"unit": "лет", "icon": "🎂", "question_ru": "Кто живёт дольше?", "question_en": "Who lives longer?"},
    "year_discovered": {"unit": "", "icon": "📅", "question_ru": "Что открыто раньше?", "question_en": "What was discovered earlier?"}
  }
}
```

## Жёсткие правила (наследуются от Quiz Master)

1. **Родительский репозиторий не трогать** из этого форка.
2. UI-тексты — только в `strings.xml` (ru/en). Вопросы — `entities-*.json` в `app/src/<flavor>/assets/`.
3. Палитра: **новая**, своя для Compare Master. Не копировать палитру Quiz Master.
4. Валидатор assets — проверить, что у всех сущностей есть обязательные атрибуты.
5. Тесты: `.\gradlew.bat :app:testClassicDebugUnitTest`
6. Сборка: `.\gradlew.bat :app:assembleClassicDebug` или `assembleClassicRelease`

## Состояние

- 2026-12-01 — проект создан как копия Quiz Master. Пакет переименован, лишние flavor'ы удалены.
  Требуется: новая модель данных (Entity), новый экран игры (2 карточки), контент (entities.json).