#!/usr/bin/env python3
"""Find all question patterns that look defective."""
import csv, sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

INSTRUMENT_NAMES = {'гитара', 'бас', 'барабаны', 'вокал', 'пианино', 'синтезатор',
                    'бас-гитара', 'вертушки', 'продюсер', 'MC', 'гитарист'}

with open('scripts/music/all_music.tsv', encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    
    patterns = {}
    
    for i, row in enumerate(reader):
        if len(row) < 15:
            continue
        ru = row[3]
        opts = row[4:8]
        
        # Check if options are instruments
        opts_lower = set(o.strip().lower() for o in opts)
        is_inst = len(opts_lower & INSTRUMENT_NAMES) >= 2
        
        # Categorize by keyword patterns
        cat = None
        subcat = None

        if 'Сколько альбомов' in ru:
            cat = 'HOW_MANY_ALBUMS'
        
        elif re.search(r'Какой\s+\w+\s+альбом\s+вышел\s+в\s+\d{4}', ru):
            cat = 'VAGUE_YEAR'
        
        elif 'играл на' in ru and 'группе' in ru and is_inst:
            cat = 'INSTRUMENT_BAD_OPTS'
            
        elif 'играл на' in ru and 'группе' in ru and not is_inst:
            cat = 'INSTRUMENT_GOOD_OPTS'
        
        elif re.search(r'Какой участник\s+.+?\s+своим\s+стилем', ru):
            cat = 'PARTICIPANT_STYLE_BAD'
        
        elif is_inst and ('участник' in ru or 'участница' in ru or 'исполнитель' in ru):
            cat = 'OTHER_BAD'
            subcat = ru[:50]
        
        if cat:
            key = cat
            if key not in patterns:
                patterns[key] = {'count': 0, 'samples': []}
            patterns[key]['count'] += 1
            if len(patterns[key]['samples']) < 3:
                patterns[key]['samples'].append({
                    'qnum': row[0],
                    'ru': ru[:100],
                    'en': row[8][:100],
                    'opts': opts,
                    'correct': row[4],
                    'expl': row[13][:100]
                })

print("=== BROKEN QUESTION PATTERNS ===\n")
for cat, data in sorted(patterns.items(), key=lambda x: -x[1]['count']):
    print(f"\n--- {cat}: {data['count']} questions ---")
    for s in data['samples']:
        print(f"  q{s['qnum']}: {s['ru']}")
        print(f"    opts: {s['opts']}  correct={s['correct']}")
        print(f"    en: {s['en']}")
        print(f"    expl: {s['expl']}")
    print()

print("=== TOTAL ===")
for cat, data in sorted(patterns.items(), key=lambda x: -x[1]['count']):
    print(f"  {cat}: {data['count']}")
print(f"  TOTAL: {sum(d['count'] for d in patterns.values())}")