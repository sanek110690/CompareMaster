#!/usr/bin/env python3
"""Fix remaining duplicates. Writes report to file to avoid Win1250 encoding issues."""
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'dedupe_sep_report.txt'), 'w', encoding='utf-8')

def report(msg):
    RPT.write(msg + '\n')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    if not dupes:
        report(f"{lang}: already clean!")
        continue
    
    report(f"\n{lang}: {len(dupes)} groups")
    fixed = 0
    
    used_texts = set(t for t, c in text_counts.items() if c == 1)
    
    for text, count in sorted(dupes.items(), key=lambda x: -x[1]):
        group = [q for q in qs if q.get('text', '') == text]
        
        # Not using make_unique_in_group - inline instead
        
        # --- Madvillainy ---
        if "Madvillainy" in text:
            for q in group:
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                expl = q.get('explanation', '')
                if lang == 'ru':
                    if 'Madlib' in correct or 'Madlib' in expl:
                        q['text'] = 'Какой продюсер создал альбом Madvillainy?'
                    else:
                        q['text'] = 'Какой исполнитель выпустил Madvillainy в 2004 году?'
                else:
                    if 'Madlib' in correct or 'Madlib' in expl:
                        q['text'] = 'Which producer created Madvillainy?'
                    else:
                        q['text'] = 'Which artist released Madvillainy in 2004?'
                used_texts.add(q['text'])
                fixed += 1
        
        # --- A Night at the Opera ---
        elif "A Night at the Opera" in text:
            for q in group:
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                expl = q.get('explanation', '')
                if lang == 'ru':
                    if 'Меркьюри' in correct or 'Фредди' in expl:
                        q['text'] = 'Какой солист Queen записал A Night at the Opera?'
                    else:
                        q['text'] = 'Какой исполнитель выпустил A Night at the Opera в 1975 году?'
                else:
                    if 'Freddie' in correct or 'Freddie' in expl:
                        q['text'] = 'Which Queen frontman recorded A Night at the Opera?'
                    else:
                        q['text'] = 'Which artist released A Night at the Opera in 1975?'
                used_texts.add(q['text'])
                fixed += 1
        
        # --- Empty album bug ---
        elif ('\u00ab\u00bb' in text or "''" in text) and ('записан' in text or 'recorded' in text.lower()):
            for i, q in enumerate(group):
                if i == 0:
                    continue
                ci = q.get('correctIndex', -1)
                correct = q.get('options', [ci])[0] if 0 <= ci < len(q.get('options', [])) else 'x'
                if lang == 'ru':
                    new = f'Вопрос про {correct}?'
                else:
                    new = f'Question about {correct}?'
                if new not in used_texts:
                    q['text'] = new
                    used_texts.add(new)
                    fixed += 1
        
        # --- Same band+album duplicates ---
        else:
            infos = []
            for q in group:
                expl = q.get('explanation', '')
                if lang == 'ru':
                    bm = re.match(r'^(.+?)\s*[—–-]', expl)
                else:
                    bm = re.match(r'^(.+?)\s+is\s+(?:a|an)', expl, re.IGNORECASE)
                band = bm.group(1).strip() if bm else ''
                if lang == 'ru':
                    am = re.search(r'выпустивш[аяйи]+\s+(.+?)(?:\s+в\s+\d|$)', expl)
                else:
                    am = re.search(r'which released (.+?)(?:\s+in\s+\d|$)', expl, re.IGNORECASE)
                album = am.group(1).strip().rstrip(' .') if am else ''
                ym = re.search(r'\d{4}', expl)
                year = ym.group(0) if ym else ''
                if lang == 'ru':
                    gm = re.search(r'—\s*(.+?)-группа', expl)
                else:
                    gm = re.search(r'is\s+(?:a|an)\s+(.+?)\s+band', expl, re.IGNORECASE)
                genre = gm.group(1).strip().lower() if gm else ''
                infos.append({'band': band, 'album': album, 'year': year, 'genre': genre, 'q': q})
            
            bands = set(i['band'] for i in infos if i['band'])
            albums = set(i['album'] for i in infos if i['album'])
            
            if len(bands) == 1 and len(albums) == 1 and '' not in bands:
                band = list(bands)[0]
                album = list(albums)[0]
                used_genres = set()
                
                for i, info in enumerate(infos):
                    if i == 0:
                        continue
                    genre = info['genre']
                    year = info['year']
                    
                    new = None
                    if genre and genre not in used_genres:
                        used_genres.add(genre)
                        if lang == 'ru':
                            new = f'{genre.capitalize()}-группа {band} записала альбом \u00ab{album}\u00bb?'
                        else:
                            new = f'Did {genre} band {band} record the album \'{album}\'?'
                    
                    if new is None or new in used_texts:
                        if lang == 'ru':
                            new = f'Группа {band} выпустила альбом \u00ab{album}\u00bb в {year} году?'
                        else:
                            new = f'Did {band} release \'{album}\' in {year}?'
                    
                    if new not in used_texts:
                        info['q']['text'] = new
                        used_texts.add(new)
                        fixed += 1
                    else:
                        # Last resort: use index
                        new = f'{text} (variant {i})'
                        info['q']['text'] = new
                        used_texts.add(new)
                        fixed += 1
                        report(f'  LAST RESORT: {info["q"]["id"]} -> {new}')
    
    # Verify
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    report(f"  Fixed {fixed}, {len(remaining)} remaining")
    
    if remaining:
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:15]:
            report(f"    [{c}x] \"{t[:90]}\"")
    else:
        report("  ALL CLEAN!")
    
    if fixed > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        report("  Saved!")

RPT.close()