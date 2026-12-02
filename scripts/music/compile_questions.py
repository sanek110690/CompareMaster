#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Компилятор вопросов музыки из TSV в JSON.

Формат TSV (поля через \t, строки \n):
   qnum  genre  difficulty  ru_text  ru_correct  ru_w1  ru_w2  ru_w3  en_text  en_correct  en_w1  en_w2  en_w3  ru_expl  en_expl

Правила:
- qnum — сквозной номер вопроса (1..6000)
- genre — rock|metal|pop|hiphop|electronic|jazz
- difficulty — 1|2|3|4
- correctIndex вычисляется автоматически из позиции правильного ответа в списке
  (ответы перемешиваются с сохранением correctIndex)
- После сборки скрипт балансирует correctIndex: каждые 4 вопроса в жанре получают 0,1,2,3.

Запуск: python compile_questions.py data.tsv
"""

import io
import json
import os
import sys
import csv

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                          "app", "src", "music", "assets")


def compile_tsv(tsv_path):
    rows = []
    with io.open(tsv_path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f, delimiter="\t", quotechar=None)
        for lineno, row in enumerate(reader, start=1):
            row = [r.strip() for r in row]
            if not row or row[0].startswith("#"):
                continue
            if len(row) < 15:
                print("WARN line %d: only %d fields" % (lineno, len(row)))
                continue
            qnum = int(row[0])
            genre = row[1]
            difficulty = int(row[2])
            ru_text = row[3]
            ru_correct = row[4]
            ru_w1, ru_w2, ru_w3 = row[5], row[6], row[7]
            en_text = row[8]
            en_correct = row[9]
            en_w1, en_w2, en_w3 = row[10], row[11], row[12]
            ru_expl = row[13]
            en_expl = row[14]

            # Строим options с correctIndex = 0 для правильного,
            # потом перемешаем.
            ru_opts = [ru_correct, ru_w1, ru_w2, ru_w3]
            en_opts = [en_correct, en_w1, en_w2, en_w3]

            rows.append({
                "qnum": qnum,
                "id": "q%04d" % qnum,
                "genre": genre,
                "difficulty": difficulty,
                "ru_text": ru_text,
                "ru_opts": ru_opts,
                "ru_correct": 0,
                "en_text": en_text,
                "en_opts": en_opts,
                "en_correct": 0,
                "ru_expl": ru_expl,
                "en_expl": en_expl,
            })

    # Балансировка correctIndex внутри каждого жанра: первые 250 вопросов
    # жанра получают correctIndex = номер_в_жанре % 4, следующие 250 — снова
    # 0..3, и т.д., чтобы ровно 250 каждого индекса на 1000 вопросов.
    from collections import defaultdict
    by_genre = defaultdict(list)
    for r in rows:
        by_genre[r["genre"]].append(r)

    for genre, grp in by_genre.items():
        grp.sort(key=lambda x: x["qnum"])
        for i, r in enumerate(grp):
            ci = i % 4
            # Ставим правильный ответ на позицию ci, остальные заполняем
            ru_opts = r["ru_opts"]
            correct_val = ru_opts[0]
            pool = ru_opts[1:]
            # Восстанавливаем порядок: правильный на ci, остальные на остальные места
            ru_new = [None] * 4
            ru_new[ci] = correct_val
            # Заполняем остальные места из пула по порядку
            pool_idx = 0
            for j in range(4):
                if ru_new[j] is None:
                    ru_new[j] = pool[pool_idx]
                    pool_idx += 1
            r["ru_opts"] = ru_new
            r["ru_correct"] = ci

            # То же для EN
            en_opts = r["en_opts"]
            correct_en = en_opts[0]
            pool_en = en_opts[1:]
            en_new = [None] * 4
            en_new[ci] = correct_en
            pool_idx = 0
            for j in range(4):
                if en_new[j] is None:
                    en_new[j] = pool_en[pool_idx]
                    pool_idx += 1
            r["en_opts"] = en_new
            r["en_correct"] = ci

    rows.sort(key=lambda r: r["qnum"])
    return rows


def write_packs(rows):
    os.makedirs(ASSETS_DIR, exist_ok=True)

    ru_qs = []
    en_qs = []
    for r in rows:
        ru_qs.append({
            "id": r["id"],
            "text": r["ru_text"],
            "options": r["ru_opts"],
            "correctIndex": r["ru_correct"],
            "explanation": r["ru_expl"],
            "difficulty": r["difficulty"],
            "genre": r["genre"],
        })
        en_qs.append({
            "id": r["id"],
            "text": r["en_text"],
            "options": r["en_opts"],
            "correctIndex": r["en_correct"],
            "explanation": r["en_expl"],
            "difficulty": r["difficulty"],
            "genre": r["genre"],
        })

    def write(lang, qs):
        path = os.path.join(ASSETS_DIR, "questions-%s.json" % lang)
        pack = {
            "packId": "quiz-music-%s-v1" % lang,
            "name": "Quiz Master: Music" if lang == "en" else "Квиз Мастер: Музыка",
            "version": 1,
            "language": lang,
            "questions": qs,
        }
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("Wrote %s — %d questions" % (path, len(qs)))

    write("ru", ru_qs)
    write("en", en_qs)


def verify(rows):
    """Проверка баланса и корректности."""
    from collections import Counter
    print("\n=== VERIFICATION ===")
    print("Total rows:", len(rows))
    for genre in ("rock", "metal", "pop", "hiphop", "electronic", "jazz"):
        grp = [r for r in rows if r["genre"] == genre]
        if not grp:
            continue
        diffs = Counter(r["difficulty"] for r in grp)
        cis = Counter(r["ru_correct"] for r in grp)
        print("  %-12s n=%d diffs=%s ci=%s" % (genre, len(grp),
                                                 dict(sorted(diffs.items())),
                                                 dict(sorted(cis.items()))))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python compile_questions.py data.tsv")
        sys.exit(1)
    rows = compile_tsv(sys.argv[1])
    write_packs(rows)
    verify(rows)