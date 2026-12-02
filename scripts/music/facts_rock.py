# -*- coding: utf-8 -*-
"""Факты для жанра Rock — 1000 вопросов.

Формат: (ru_q, en_q, ru_answer, [ru_wrong1, ru_wrong2, ru_wrong3], en_answer, [en_wrong1, en_wrong2, en_wrong3], ru_expl, en_expl, difficulty)
Для краткости указываем ru_answer первым, en_answer вторым, хотя в JSON они будут в options.
"""

FACTS = [
    # q001–q020 — Классический рок 60-70-х
    ("Какой британский гитарист получил прозвище Slowhand?",
     "Which British guitarist earned the nickname Slowhand?",
     "Эрик Клэптон", ["Джефф Бек", "Марк Нопфлер", "Джимми Пейдж"],
     "Eric Clapton", ["Jeff Beck", "Mark Knopfler", "Jimmy Page"],
     "Slowhand — прозвище Клэптона, придуманное менеджером: он часто ломал струны и медленно менял их на сцене.",
     "Clapton's manager coined it because he often broke strings and slowly replaced them mid-show.",
     2),
    ("Какой альбом The Beatles стоил £25 000 — рекорд для 1967 года?",
     "Which Beatles album cost £25,000, a record for 1967?",
     "Sgt. Pepper's Lonely Hearts Club Band", ["Abbey Road", "Revolver", "The Beatles (White Album)"],
     "Sgt. Pepper's Lonely Hearts Club Band", ["Abbey Road", "Revolver", "The Beatles (White Album)"],
     "Sgt. Pepper обошелся в £25 000 (около £450 000 сегодня) — первый альбом с полными текстами песен на обложке.",
     "Sgt. Pepper cost £25,000 (≈£450,000 today). It was the first album to print complete lyrics on the cover.",
     2),
]