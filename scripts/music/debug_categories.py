#!/usr/bin/env python3
import csv, sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    for row in reader:
        if len(row) < 15:
            continue
        ru = row[3]
        opts = row[4:8]
        expl = row[13]
        en_expl = row[14]
        qnum = row[0]

        # Instrument question sample
        if 'играл на гитара' in ru and qnum in ('518', '561', '605', '617'):
            print(f"=== INSTRUMENT q{qnum} ({row[1]}) ===")
            print(f"  RU: {ru}")
            print(f"  EN: {row[8][:80]}")
            print(f"  opts: {opts}  correct={row[4]}")
            print(f"  RU expl: {expl}")
            print(f"  EN expl: {en_expl}")
            print()

        # How many albums sample
        if 'Сколько альбомов' in ru and qnum in ('512', '565', '585'):
            print(f"=== HOW_MANY q{qnum} ({row[1]}) ===")
            print(f"  RU: {ru}")
            print(f"  EN: {row[8][:80]}")
            print(f"  opts: {opts}  correct={row[4]}")
            print(f"  RU expl: {expl}")
            print(f"  EN expl: {en_expl}")
            print()

        # Vague album year sample
        if 'Какой рок альбом вышел в 1987 году' in ru:
            print(f"=== VAGUE q{qnum} ({row[1]}) ===")
            print(f"  RU: {ru}")
            print(f"  EN: {row[8][:80]}")
            print(f"  opts: {opts}  correct={row[4]}")
            print(f"  RU expl: {expl}")
            print(f"  EN expl: {en_expl}")
            print()
            
        # Check: do instrument questions always have гитара as correct?
        if 'Кто играл на' in ru and qnum == '518':
            break

print("--- Checking all instrument questions for option patterns ---")
with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    patterns = {}
    for row in reader:
        if len(row) < 15:
            continue
        if 'Кто играл на' in row[3]:
            opts = tuple(row[4:8])
            if opts not in patterns:
                patterns[opts] = 0
            patterns[opts] += 1

for opts, count in sorted(patterns.items(), key=lambda x: -x[1]):
    print(f"  {count}x : {list(opts)}")