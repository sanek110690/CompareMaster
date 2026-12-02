#!/usr/bin/env python3
import csv, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    for i, row in enumerate(reader):
        if len(row) >= 15 and ('Все эти песни' in row[3] or 'Какой?' in row[3]):
            print(f"q{row[0]} ({row[1]}) diff={row[2]}")
            print(f"  RU: {row[3][:70]}")
            print(f"  RU expl: {row[13][:100]}")
            print(f"  EN expl: {row[14][:100]}")
            print()