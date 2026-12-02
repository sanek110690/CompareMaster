#!/usr/bin/env python3
import re, csv, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

RU_SPOILER = 'Все эти песни записал один исполнитель. Какой?'
RU_ALBUM_RE = re.compile(r'выпустивш[ая]я\s+(.+?)\s+в\s+\d{4}', re.UNICODE)
EN_ALBUM_RE = re.compile(r"released\s+'([^']+)'\s+in\s+\d{4}")

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    count = 0
    for row in reader:
        if len(row) < 15:
            continue
        if row[3] != RU_SPOILER:
            continue
        count += 1
        if count > 3:
            continue
        ru_expl = row[13]
        en_expl = row[14]
        print(f"q{row[0]} ({row[1]})")
        print(f"  RU: [{row[3]}]")
        print(f"  RU expl: [{ru_expl[:150]}]")
        ru_m = RU_ALBUM_RE.search(ru_expl)
        print(f"  RU regex: {repr(ru_m.group(1) if ru_m else 'NO MATCH')}")
        print(f"  EN expl: [{en_expl[:150]}]")
        en_m = EN_ALBUM_RE.search(en_expl)
        print(f"  EN regex: {repr(en_m.group(1) if en_m else 'NO MATCH')}")
        print()

print(f"Total spoiler questions in all_music.tsv: {count}")