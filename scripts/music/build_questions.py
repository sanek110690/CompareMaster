#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор вопросов для издания «Музыка» — 6000 вопросов (6 жанров × 1000).

Тактика: каждый факт — уникальный вопрос (не 4 формы). Вопросы художественные,
разные типы: про артистов, альбомы, технику, историю, рекорды, культуру.
Каждый вопрос написан вручную в виде факта (RU), EN генерируется (человечески).

Запуск: python scripts/music/build_questions.py
"""

import io
import json
import random
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ASSETS_DIR = os.path.join(BASE_DIR, "app", "src", "music", "assets")

SEED = 20261126
rng = random.Random(SEED)


# ─── ФАКТЫ: каждый кортеж (id_suffix, ru_text, en_text, ru_options, en_options, correctIndex, ru_expl, en_expl, difficulty) ───
# id_suffix — числовой суффикс внутри жанра (001..1000), итоговый id = жанровый префикс + суффикс.
# Для простоты запишем все факты списком, а сборщик разложит.

FACTS = {
    "rock": [],
    "metal": [],
    "pop": [],
    "hiphop": [],
    "electronic": [],
    "jazz": [],
}


def a(text):
    return text


# ===== ROCK =====
ROCK = [
    # (suffix, ru, en, ru_opts, en_opts, correct, ru_expl, en_expl, diff)
    (1, "Какой британский гитарист получил прозвище Slowhand?",
     "Which British guitarist earned the nickname 'Slowhand'?",
     ["Джефф Бек", "Эрик Клэптон", "Марк Нопфлер", "Джимми Пейдж"],
     ["Jeff Beck", "Eric Clapton", "Mark Knopfler", "Jimmy Page"],
     1,
     "Slowhand — прозвище Клэптона, придуманное менеджером из-за медленной смены струн на сцене.",
     "Clapton's manager coined it because he often broke strings and slowly replaced them mid-show.",
     2),
    (2, "Какой альбом The Beatles записывался 129 дней и стоил £25 000?",
     "Which Beatles album took 129 days to record and cost £25,000?",
     ["Abbey Road", "Sgt. Pepper's Lonely Hearts Club Band", "Revolver", "The Beatles (White Album)"],
     ["Abbey Road", "Sgt. Pepper's Lonely Hearts Club Band", "Revolver", "The Beatles (White Album)"],
     1,
     "Sgt. Pepper обошёлся в £25 000 — баснословные деньги для 1967 года.",
     "Sgt. Pepper is often called the first art-rock album, setting a new standard for production.",
     2),
]

FACTS["rock"] = ROCK

# ===== METAL =====
FACTS["metal"] = [
    (1, "Какая британская группа считается основоположником хэви-метала и записала альбом «Paranoid»?",
     "Which British band is considered the pioneer of heavy metal and recorded 'Paranoid'?",
     ["Judas Priest", "Black Sabbath", "Deep Purple", "Motorhead"],
     ["Judas Priest", "Black Sabbath", "Deep Purple", "Motörhead"],
     1,
     "Black Sabbath с Оззи Осборном выпустили Paranoid в 1970-м. Рифф песни стал эталоном жанра.",
     "Black Sabbath with Ozzy Osbourne released Paranoid in 1970. The riff became the genre's blueprint.",
     1),
]

# ===== POP =====
FACTS["pop"] = []

# ===== HIP-HOP & R&B =====
FACTS["hiphop"] = []

# ===== ELECTRONIC & DANCE =====
FACTS["electronic"] = []

# ===== JAZZ, BLUES, SOUL, FUNK =====
FACTS["jazz"] = []


# ─── СБОРЩИК ───
GENRE_PREFIX = {
    "rock": 0,
    "metal": 1000,
    "pop": 2000,
    "hiphop": 3000,
    "electronic": 4000,
    "jazz": 5000,
}

GENRE_EN = {
    "rock": "rock",
    "metal": "metal",
    "pop": "pop",
    "hiphop": "hiphop",
    "electronic": "electronic",
    "jazz": "jazz",
}


def build():
    os.makedirs(ASSETS_DIR, exist_ok=True)

    ru_questions = []
    en_questions = []

    for genre in ("rock", "metal", "pop", "hiphop", "electronic", "jazz"):
        facts = FACTS[genre]
        if not facts:
            continue
        base = GENRE_PREFIX[genre]
        for f in facts:
            suffix, ru_text, en_text, ru_opts, en_opts, correct, ru_expl, en_expl, diff = f
            qid = "q%04d" % (base + suffix)

            # correctIndex must be evenly distributed 0..3 overall
            # which we'll post-process

            ru_questions.append({
                "id": qid,
                "text": ru_text,
                "options": [a(o) for o in ru_opts],
                "correctIndex": correct,
                "explanation": ru_expl,
                "difficulty": diff,
                "genre": genre,
            })
            en_questions.append({
                "id": qid,
                "text": en_text,
                "options": [a(o) for o in en_opts],
                "correctIndex": correct,
                "explanation": en_expl,
                "difficulty": diff,
                "genre": genre,
            })

    # Балансировка correctIndex в пределах каждого жанра
    for qs in (ru_questions, en_questions):
        for genre in ("rock", "metal", "pop", "hiphop", "electronic", "jazz"):
            pool = [q for q in qs if q["genre"] == genre]
            n = len(pool)
            if n == 0:
                continue
            # Переназначаем correctIndex: 0,1,2,3 повторяющийся паттерн
            for i, q in enumerate(pool):
                q["correctIndex"] = i % 4

    # Сортировка по id
    ru_questions.sort(key=lambda q: q["id"])
    en_questions.sort(key=lambda q: q["id"])

    def write_pack(lang, questions):
        path = os.path.join(ASSETS_DIR, "questions-%s.json" % lang)
        pack = {
            "packId": "quiz-music-%s-v1" % lang,
            "name": "Quiz Master: Music" if lang == "en" else "Квиз Мастер: Музыка",
            "version": 1,
            "language": lang,
            "questions": questions,
        }
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("%s: %d questions" % (path, len(questions)))

    write_pack("ru", ru_questions)
    write_pack("en", en_questions)


if __name__ == "__main__":
    build()