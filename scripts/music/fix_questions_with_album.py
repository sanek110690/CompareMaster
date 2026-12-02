#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Фикс 928 вопросов: добавляем конкретику через альбом из explanation.

RU expl: "Эд Ширан — поп-группа, выпустившая Divide в 2017 году."
  -> вопрос: "Кто из этих исполнителей записал альбом «Divide»?"

EN expl: "Ed Sheeran is a pop band, which released 'Divide' in 2017."
  -> вопрос: "Which of these artists recorded the album 'Divide'?"
"""

import re, csv, io, os, glob, sys, json

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(SCRIPT_DIR)), "app", "src", "music", "assets")

# "выпустившая ALBUM в 2017"
RU_ALBUM_RE = re.compile(r'выпустивш[ая]я\s+(.+?)\s+в\s+\d{4}', re.UNICODE)
# "released ALBUM in 2017" (без кавычек в данных)
EN_ALBUM_RE = re.compile(r"released\s+(.+?)\s+in\s+\d{4}")

# Ищем текущий fallback-текст (уже записан предыдущим скриптом)
RU_SPOILER = 'Кто из этих исполнителей записал все эти песни?'
EN_SPOILER = 'Which of these artists recorded all of these songs?'


def fix_tsv(path):
    rows = []
    changed = 0
    fallback = 0
    with io.open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f, delimiter="\t", quotechar=None)
        for row in reader:
            row = [r.strip() for r in row]
            if not row or row[0].startswith("#") or len(row) < 15:
                rows.append(row)
                continue

            if row[3] != RU_SPOILER or row[8] != EN_SPOILER:
                rows.append(row)
                continue

            ru_expl = row[13]
            en_expl = row[14]

            ru_m = RU_ALBUM_RE.search(ru_expl)
            en_m = EN_ALBUM_RE.search(en_expl)

            if ru_m and en_m:
                ru_album = ru_m.group(1).strip().rstrip(',').strip()
                en_album = en_m.group(1).strip().rstrip(',').strip().rstrip('.')
                # Падежи: после «записал» нужен винительный
                # «записал альбом Divide» — норм
                row[3] = f"Кто из этих исполнителей записал альбом «{ru_album}»?"
                row[8] = f"Which of these artists recorded the album '{en_album}'?"
                changed += 1
            else:
                # fallback: тот же вопрос про исполнителя, но без спойлера
                row[3] = "Кто из этих исполнителей записал все эти песни?"
                row[8] = "Which of these artists recorded all of these songs?"
                fallback += 1

            rows.append(row)

    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerows(rows)

    return changed, fallback


def main():
    tsv_files = sorted(glob.glob(os.path.join(SCRIPT_DIR, "*.tsv")))
    total_fixed = 0
    total_fb = 0
    for path in tsv_files:
        c, fb = fix_tsv(path)
        if c or fb:
            print(f"  {os.path.basename(path)}: {c} fixed, {fb} fallback")
            total_fixed += c
            total_fb += fb

    print(f"\nTotal: {total_fixed} with album, {total_fb} fallback")

    # Пересобрать JSON
    print("\nRegenerating JSON...")
    sys.path.insert(0, SCRIPT_DIR)
    import compile_questions
    rows = compile_questions.compile_tsv(os.path.join(SCRIPT_DIR, "all_music.tsv"))
    compile_questions.write_packs(rows)
    compile_questions.verify(rows)

    # Финальная проверка
    print("\n=== Spot check ===")
    ru_path = os.path.join(ASSETS_DIR, "questions-ru.json")
    with open(ru_path, encoding='utf-8') as f:
        data = json.load(f)
    for q in data['questions']:
        if q['id'] in ('q2015', 'q519', 'q4053'):
            print(f"  {q['id']}: {q['text']}")
            print(f"    options: {q['options']}")
    old = [q['id'] for q in data['questions'] if 'записал все эти песни' in q['text']]
    print(f"\n  Осталось fallback-текста: {len(old)}")


if __name__ == "__main__":
    main()