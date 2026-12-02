#!/usr/bin/env python3
import csv, sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

INSTRUMENT_NAMES = {'гитара', 'бас', 'барабаны', 'вокал', 'пианино', 'синтезатор', 
                    'бас-гитара', 'вертушки', 'продюсер', 'MC'}

how_many = 0
vague_year = 0
inst_inst_opts = 0
inst_mus_opts = 0
how_many_rows = []
vague_rows = []
inst_inst_rows = []

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    for row in reader:
        if len(row) < 15:
            continue
        ru = row[3]
        opts = row[4:8]
        expl = row[13]
        
        if 'Сколько альбомов' in ru:
            how_many += 1
            if len(how_many_rows) < 4:
                how_many_rows.append((ru, row[8], opts, row[4], expl, row[14]))

        if re.search(r'Какой\s+\w+\s+альбом\s+вышел\s+в\s+\d{4}', ru):
            vague_year += 1
            if len(vague_rows) < 4:
                vague_rows.append((ru, row[8], opts, row[4], expl, row[14]))

        if 'играл на' in ru and 'группе' in ru:
            opts_set = set(o.strip().lower() for o in opts)
            is_inst = len(opts_set & INSTRUMENT_NAMES) >= 3
            if is_inst:
                inst_inst_opts += 1
                if len(inst_inst_rows) < 6:
                    inst_inst_rows.append((ru, row[8], opts, row[4], expl, row[14]))
            else:
                inst_mus_opts += 1

print("=== HOW_MANY: %d questions ===" % how_many)
for ru, en, opts, correct, expl, en_expl in how_many_rows:
    print("  RU: %s" % ru[:80])
    print("  EN: %s" % en[:80])
    print("  opts: %s  correct=%s" % (opts, correct))
    print("  expl: %s" % expl[:100])
    print("  EN expl: %s" % en_expl[:100])
    print()

print("=== VAGUE_YEAR: %d questions ===" % vague_year)
for ru, en, opts, correct, expl, en_expl in vague_rows:
    print("  RU: %s" % ru[:80])
    print("  EN: %s" % en[:80])
    print("  opts: %s  correct=%s" % (opts, correct))
    print("  expl: %s" % expl[:100])
    print("  EN expl: %s" % en_expl[:100])
    print()

print("=== INSTRUMENT with instrument options: %d questions ===" % inst_inst_opts)
for ru, en, opts, correct, expl, en_expl in inst_inst_rows:
    print("  RU: %s" % ru[:80])
    print("  EN: %s" % en[:80])
    print("  opts: %s  correct=%s" % (opts, correct))
    print("  expl: %s" % expl[:100])
    print("  EN expl: %s" % en_expl[:100])
    print()

print("=== INSTRUMENT with musician options: %d questions ===" % inst_mus_opts)