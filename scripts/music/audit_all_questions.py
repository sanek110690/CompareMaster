#!/usr/bin/env python3
"""Full audit of all music questions for known defect patterns."""
import csv, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    results = []
    for row in reader:
        if len(row) < 15:
            continue
        qnum, genre, diff = row[0], row[1], row[2]
        ru_text = row[3]
        ru_opts = row[4:8]
        ru_expl = row[13]

        # 1. "играл на гитара/барабане/пианино" — wrong grammar, answer is instrument not person
        if 'играл на' in ru_text and 'группе' in ru_text:
            results.append(('INSTRUMENT_QUESTION', qnum, genre, ru_text, ru_opts, ru_expl[:100]))

        # 2. "Какой ... альбом вышел в 20XX" — no artist hint
        if 'альбом вышел в' in ru_text or 'альбом вышел в' in ru_text.lower():
            results.append(('VAGUE_ALBUM_YEAR', qnum, genre, ru_text, ru_opts, ru_expl[:100]))

        # 3. "Сколько альбомов из списка принадлежат" — answer is artist not number
        if 'Сколько альбомов' in ru_text or 'сколько альбомов' in ru_text.lower():
            results.append(('HOW_MANY_ALBUMS', qnum, genre, ru_text, ru_opts, ru_expl[:100]))

        # 4. "Какой поп/рок/джаз альбом" — vague genre-only reference
        genre_patterns = ['поп альбом', 'рок альбом', 'джаз альбом', 'метал альбом', 'электронный альбом', 'хип-хоп альбом', 'электро альбом']
        for gp in genre_patterns:
            if gp in ru_text.lower():
                results.append(('VAGUE_GENRE_ALBUM', qnum, genre, ru_text, ru_opts, ru_expl[:100]))
                break

for cat, qnum, genre, ru, opts, expl in results[:50]:
    print(f"  [{cat}] q{qnum} ({genre}): {ru[:90]}")
    print(f"    options: {opts}")
    print()

# Summary
from collections import Counter
cats = Counter(r[0] for r in results)
print("=== SUMMARY ===")
for cat, count in sorted(cats.items()):
    print(f"  {cat}: {count}")
print(f"  TOTAL: {len(results)}")