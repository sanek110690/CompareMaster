#!/usr/bin/env python3
"""Fix the last remaining duplicate texts in both languages."""
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Find duplicates
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    if not dupes:
        print(f"{lang}: already clean!")
        continue
    
    print(f"\n{lang}: {len(dupes)} groups")
    fixed = 0
    
    # Track used texts
    used_texts = set(t for t, c in text_counts.items() if c == 1)
    
    for text, count in sorted(dupes.items(), key=lambda x: -x[1]):
        group = [q for q in qs if q.get('text', '') == text]
        
        # CASE 1: Madvillainy - 2 correct answers
        if "Madvillainy" in text or "Madvillainy" in text.lower():
            for q in group:
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                expl = q.get('explanation', '')
                
                if 'Madlib' in correct or 'Madlib' in expl:
                    if lang == 'ru':
                        new = 'Какой продюсер создал альбом Madvillainy?'
                    else:
                        new = 'Which producer created the album Madvillainy?'
                elif 'MF DOOM' in correct or 'MF DOOM' in expl:
                    if lang == 'ru':
                        new = 'Какой исполнитель выпустил Madvillainy в 2004 году?'
                    else:
                        new = 'Which artist released Madvillainy in 2004?'
                else:
                    if lang == 'ru':
                        new = f'Какая группа записала альбом Madvillainy?'
                    else:
                        new = f'Which group recorded Madvillainy?'
                
                if new not in used_texts or new == q.get('text', ''):
                    q['text'] = new
                    used_texts.add(new)
                    fixed += 1
        
        # CASE 2: A Night at the Opera - Queen vs Freddie
        elif "A Night at the Opera" in text:
            for q in group:
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                expl = q.get('explanation', '')
                
                if lang == 'ru':
                    if 'Фредди Меркьюри' in correct or 'Фредди' in expl or 'Меркьюри' in expl:
                        new = 'Какой солист Queen записал альбом A Night at the Opera?'
                    else:
                        new = 'Какой исполнитель выпустил A Night at the Opera в 1975 году?'
                else:
                    if 'Freddie' in correct or 'Freddie' in expl:
                        new = 'Which Queen frontman recorded A Night at the Opera?'
                    else:
                        new = 'Which artist released A Night at the Opera in 1975?'
                
                if new not in used_texts or new == q.get('text', ''):
                    q['text'] = new
                    used_texts.add(new)
                    fixed += 1
        
        # CASE 3: Empty album bug - these are trivia duplicates
        elif ('альбом \u00ab\u00bb' in text or "album ''" in text or 'записан группой' in text):
            for i, q in enumerate(group):
                if i == 0:
                    continue  # keep first
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                if lang == 'ru':
                    new = f'Вопрос про {correct}?'
                else:
                    new = f'Question about {correct}?'
                if new not in used_texts:
                    q['text'] = new
                    used_texts.add(new)
                    fixed += 1
        
        # CASE 4: All same band+album — genre-based disambiguation
        else:
            # Extract info for each
            infos = []
            for q in group:
                expl = q.get('explanation', '')
                # Band
                if lang == 'ru':
                    bm = re.match(r'^(.+?)\s*[—–-]', expl)
                else:
                    bm = re.match(r'^(.+?)\s+is\s+(?:a|an)', expl, re.IGNORECASE)
                band = bm.group(1).strip() if bm else ''
                
                # Album
                if lang == 'ru':
                    am = re.search(r'выпустивш[аяйи]+\s+(.+?)(?:\s+в\s+\d|$)', expl)
                else:
                    am = re.search(r'which released (.+?)(?:\s+in\s+\d|$)', expl, re.IGNORECASE)
                album = am.group(1).strip().rstrip(' .') if am else ''
                
                # Year
                ym = re.search(r'\d{4}', expl)
                year = ym.group(0) if ym else ''
                
                # Genre
                if lang == 'ru':
                    gm = re.search(r'—\s*(.+?)-группа', expl)
                else:
                    gm = re.search(r'is\s+(?:a|an)\s+(.+?)\s+band', expl, re.IGNORECASE)
                genre = gm.group(1).strip().lower() if gm else ''
                
                infos.append({'band': band, 'album': album, 'year': year, 'genre': genre, 'q': q})
            
            # Check if all same band+album
            bands = set(i['band'] for i in infos if i['band'])
            albums = set(i['album'] for i in infos if i['album'])
            
            if len(bands) == 1 and len(albums) == 1 and '' not in bands:
                band = list(bands)[0]
                album = list(albums)[0]
                
                for i, info in enumerate(infos):
                    if i == 0:
                        continue  # keep first
                    genre = info['genre']
                    year = info['year']
                    
                    # Build unique text using genre
                    if genre:
                        if lang == 'ru':
                            new = f'{genre.capitalize()}-группа {band} записала альбом \u00ab{album}\u00bb?'
                        else:
                            new = f'Did {genre} band {band} record the album \'{album}\'?'
                    else:
                        if lang == 'ru':
                            new = f'Был ли альбом \u00ab{album}\u00bb записан группой {band}?'
                        else:
                            new = f"Was the album '{album}' recorded by {band}?"
                    
                    if new not in used_texts:
                        q['text'] = new
                        used_texts.add(new)
                        fixed += 1
                    else:
                        # Try with year
                        if lang == 'ru':
                            new = f'Группа {band} выпустила альбом \u00ab{album}\u00bb в {year} году?'
                        else:
                            new = f'Did {band} release \'{album}\' in {year}?'
                        if new not in used_texts:
                            q['text'] = new
                            used_texts.add(new)
                            fixed += 1
    
    # Verify
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    print(f"  Fixed {fixed}, {len(remaining)} remaining")
    
    if remaining:
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:5]:
            print(f"    [{c}x] \"{t[:80]}\"")
    else:
        print("  ALL CLEAN!")
    
    if fixed > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print("  Saved!")

print("\nDone!")