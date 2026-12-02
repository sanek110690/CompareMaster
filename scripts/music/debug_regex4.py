#!/usr/bin/env python3
# Check what text is in all_music.tsv for the questions that should have been fixed
import re, csv, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

CHECK_IDS = {'2015', '519', '1021', '4053', '5000'}

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    for row in reader:
        if len(row) < 4:
            continue
        if row[0] in CHECK_IDS:
            print(f"q{row[0]} ({row[1]})")
            print(f"  RU: [{row[3][:100]}]")
            print(f"  EN: [{row[8][:100]}]")
            print()