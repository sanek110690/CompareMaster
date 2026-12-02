#!/usr/bin/env python3
import re, csv, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

RU_ALBUM_RE = re.compile(r'выпустивш[ая]я\s+(.+?)\s+в\s+\d{4}', re.UNICODE)
EN_ALBUM_RE = re.compile(r"released\s+'([^']+)'\s+in\s+\d{4}")

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    for i, row in enumerate(reader):
        if i < 5:
            continue
        if len(row) >= 15 and 'Какой?' in row[3]:
            ru_expl = row[13]
            en_expl = row[14]
            print(f"q{row[0]}: {row[3][:70]}")
            print(f"  RU expl: [{ru_expl[:100]}]")
            ru_m = RU_ALBUM_RE.search(ru_expl)
            print(f"  RU match: {ru_m.group(1) if ru_m else 'NO MATCH'}")
            print(f"  EN expl: [{en_expl[:100]}]")
            en_m = EN_ALBUM_RE.search(en_expl)
            print(f"  EN match: {en_m.group(1) if en_m else 'NO MATCH'}")
            print()
            break