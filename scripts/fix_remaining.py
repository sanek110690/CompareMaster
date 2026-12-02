#!/usr/bin/env python3
"""Fix remaining 9+15 duplicate texts."""

import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_remaining_report.txt'), 'w', encoding='utf-8')

def extract_band(expl, lang):
    if lang == 'ru':
        m = re.match(r'^(.+?)\s*[—–-]', expl)
    else:
        m = re.match(r'^(.+?)\s+is\s+(?:a|an)', expl, re.IGNORECASE)
    return m.group(1).strip() if m else ''

def extract_album(expl, lang):
    if lang == 'ru':
        m = re.search(r'выпустивш[аяйи]+\s+(.+?)(?:\s+в\s+\d|$)', expl)
    else:
        m = re.search(r'which released (.+?)(?:\s+in\s+\d|$)', expl, re.IGNORECASE)
    return m.group(1).strip().rstrip(' .') if m else ''

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    OUT.write(f"\n=== {lang}: {len(dupes)} remaining ===\n")
    
    fixed = 0
    removed = 0
    
    for text, count in sorted(dupes.items(), key=lambda x: -x[1]):
        group = [q for q in qs if q.get('text', '') == text]
        OUT.write(f"\n[{count}x] \"{text[:80]}\"\n")
        
        for q in group:
            expl = q.get('explanation', '')
            band = extract_band(expl, lang)
            album = extract_album(expl, lang)
            OUT.write(f"  {q['id']}: correct={q['options'][q['correctIndex']]}, band={band}, album={album}\n")
        
        # Strategy: if all same band+album, keep first copy, remove rest
        # If different, differentiate by rewriting
        bands = set()
        albums = set()
        for q in group:
            expl = q.get('explanation', '')
            b = extract_band(expl, lang)
            a = extract_album(expl, lang)
            bands.add(b)
            albums.add(a)
        
        # Remove empty strings
        bands.discard('')
        albums.discard('')
        
        if len(bands) <= 1 and len(albums) <= 1 and '' not in bands and '' not in albums:
            band = list(bands)[0] if bands else ''
            album = list(albums)[0] if albums else ''
            OUT.write(f"  -> All same band={band}, album={album}. Keeping first, removing rest.\n")
            
            # Keep first, rewrite rest
            for i, q in enumerate(group):
                if i == 0:
                    continue  # keep
                
                # Try to find genre in explanation
                g = ''
                if lang == 'ru':
                    m = re.search(r'—\s*(.+?)-группа', q.get('explanation', ''))
                    if m:
                        g = m.group(1).strip()
                else:
                    m = re.search(r'is\s+(?:a|an)\s+(.+?)\s+band', q.get('explanation', ''), re.IGNORECASE)
                    if m:
                        g = m.group(1).strip().lower()
                
                if g:
                    if lang == 'ru':
                        q['text'] = f'{g.capitalize()}-группа {band} записала альбом \u00ab{album}\u00bb?'
                    else:
                        q['text'] = f'Did {g} band {band} record the album \'{album}\'?'
                else:
                    if lang == 'ru':
                        q['text'] = f'Был ли альбом \u00ab{album}\u00bb записан группой {band}?'
                    else:
                        q['text'] = f"Was the album '{album}' recorded by {band}?"
                fixed += 1
        else:
            # Different bands/albums
            OUT.write(f"  -> Different bands={bands}, albums={albums}. Rewriting each.\n")
            for i, q in enumerate(group):
                expl = q.get('explanation', '')
                b = extract_band(expl, lang)
                a = extract_album(expl, lang)
                if b and a:
                    yr = ''
                    m = re.search(r'\d{4}', expl)
                    if m:
                        yr = m.group(0)
                    if lang == 'ru':
                        q['text'] = f'Какой исполнитель выпустил альбом {a} в {yr} году?' if yr else f'Какой исполнитель выпустил альбом {a}?'
                    else:
                        q['text'] = f'Which artist released {a} in {yr}?' if yr else f'Which artist released {a}?'
                    fixed += 1
    
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    OUT.write(f"\nFixed {fixed}, {len(remaining)} still duplicate:\n")
    for t, c in sorted(remaining.items(), key=lambda x: -x[1]):
        OUT.write(f"  [{c}x] \"{t[:80]}\"\n")
    
    if fixed > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        OUT.write("Saved!\n")

OUT.close()
print('Done')