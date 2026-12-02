#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Фикс вопросов с подсказкой ответа и без перечисления песен.

Проблема: вопросы вида «Что объединяет эти песни? (все они — песни X)»
- Ответ (X) указан прямо в вопросе в скобках
- Нет перечисления самих песен

Фикс: заменяем на «Все эти песни записал один исполнитель. Какой?»
и «All these songs are by the same artist. Which one?»
"""

import re
import csv
import io
import os
import sys
import glob

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

RU_RE = re.compile(r'^Что объединяет эти песни\?.*$')
EN_RE = re.compile(r'^What do these songs have in common\?.*$')

RU_FIXED = "Все эти песни записал один исполнитель. Какой?"
EN_FIXED = "All these songs are by the same artist. Which one?"


def fix_tsv(path):
    rows = []
    changed = 0
    with io.open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f, delimiter="\t", quotechar=None)
        for row in reader:
            row = [r.strip() for r in row]
            if not row or row[0].startswith("#"):
                rows.append(row)
                continue
            if len(row) < 15:
                rows.append(row)
                continue
            # ru_text = column 3
            if RU_RE.match(row[3]):
                row[3] = RU_FIXED
                changed += 1
            # en_text = column 8
            if EN_RE.match(row[8]):
                row[8] = EN_FIXED
                changed += 1
            rows.append(row)

    # Write back
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        for row in rows:
            writer.writerow(row)
    return changed


def main():
    tsv_files = glob.glob(os.path.join(SCRIPT_DIR, "*.tsv"))
    total = 0
    for path in sorted(tsv_files):
        n = fix_tsv(path)
        if n > 0:
            print(f"  {os.path.basename(path)}: {n} fixes")
            total += n
    print(f"\nTotal: {total} questions fixed")

    # Пересобрать JSON
    print("\nRegenerating JSON...")
    sys.path.insert(0, SCRIPT_DIR)
    import compile_questions
    for tsv_path in sorted(tsv_files):
        if tsv_path.endswith("all_music.tsv"):
            compile_questions.main_for_path(tsv_path)


if __name__ == "__main__":
    main()