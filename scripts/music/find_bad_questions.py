#!/usr/bin/env python3
import csv, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    for row in reader:
        if len(row) < 15:
            continue
        ru = row[3]
        if 'гитара' in ru or 'гитаре' in ru:
            print(f"q{row[0]} ({row[1]} diff={row[2]}): {ru}")
            print(f"  options: {row[4:8]}")
            print(f"  correct: {row[4]} (index in TSV)")
            print(f"  expl: {row[13][:100]}")
            print()
        elif 'Сколько альбомов' in ru:
            print(f"q{row[0]} ({row[1]} diff={row[2]}): {ru}")
            print(f"  options: {row[4:8]}")
            print(f"  correct: {row[4]}")
            print(f"  expl: {row[13][:100]}")
            print()