#!/usr/bin/env python3
"""Final deduplication: make every remaining duplicate question text unique.

Strategy per type:
1. "Which hip-hop album was released in YYYY?" / "Какой хип-хоп альбом вышел в YYYY?"
   → Extract album + band from explanation, rewrite: "Какой альбом {band} выпустили в YYYY?"

2. "Какая из этих групп записала альбом «X»?" / "Which of these bands recorded album 'X'?"
   → Rewrite as "Какая группа записала альбом «X» ({year})?"
     and add a variant that asks about the correct band: "Какой альбом {band} вышел в {year}?"

3. "Какая группа записала альбом X?" / "Which band recorded album X?" (no quotes)
   → Same as #2

Goal: no duplicate text has more than 1 copy.
"""
import json, os, re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'dedupe_final_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

YEAR_PAT = re.compile(r'в\s+(\d{4})\s+году|in\s+(\d{4})')

def extract_year(expl: str) -> str:
    m = YEAR_PAT.search(expl)
    return m.group(1) or m.group(2) if m else ''

def extract_album(expl: str) -> str:
    """Extract album name from explanation."""
    # RU: выпустившая/выпустивший [Album] в YYYY or выпустившая/выпустивший [Album]
    m = re.search(r'выпустивш[аяйи]+\s+(.+?)(?:\s+в\s+\d|$)', expl)
    if m:
        return m.group(1).strip().rstrip(' .')
    m = re.search(r'which released (.+?)(?:\s+in\s+\d|$)', expl, re.IGNORECASE)
    if m:
        return m.group(1).strip().rstrip(' .')
    return ''

def extract_band(expl: str, lang: str) -> str:
    """Extract band name from start of explanation."""
    if lang == 'ru':
        m = re.match(r'^(.+?)\s*[—–-]', expl)
    else:
        m = re.match(r'^(.+?)\s+is\s+(?:a|an)', expl, re.IGNORECASE)
    if m:
        return m.group(1).strip()
    return ''

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Find duplicates
    text_groups = defaultdict(list)
    for q in qs:
        text_groups[q.get('text', '')].append(q)
    
    dupes = {t: g for t, g in text_groups.items() if len(g) > 1}
    total_dupes = sum(len(g) for g in dupes.values())
    log(f'\n=== {lang}: {len(dupes)} duplicate texts ({total_dupes} total copies) ===')
    
    fixed = 0
    
    if lang == 'ru':
        hiphop_pat = re.compile(r'^Какой хип-хоп альбом вышел в (\d{4}) году\?$')
    else:
        hiphop_pat = re.compile(r'^Which hip-hop album was released in (\d{4})\?$', re.IGNORECASE)
    
    for text, group in dupes.items():
        # TYPE 1: Hip-hop year questions
        m = hiphop_pat.match(text)
        if m:
            year = m.group(1)
            for q in group:
                expl = q.get('explanation', '')
                band = extract_band(expl, lang)
                album = extract_album(expl)
                if band and album:
                    if lang == 'ru':
                        q['text'] = f'Какой исполнитель выпустил альбом {album} в {year} году?'
                    else:
                        q['text'] = f'Which artist released {album} in {year}?'
                    fixed += 1
            continue
        
        # TYPE 2: "Which of these bands recorded album 'X'?" / "Какая из этих групп записала альбом «X»?"
        album_q_pat = None
        if lang == 'ru':
            album_q_pat = re.compile(r'Какая из этих групп записала альбом «(.+?)»\?$')
        else:
            album_q_pat = re.compile(r"Which of these bands recorded the album '(.+?)'?\?$", re.IGNORECASE)
        
        m = album_q_pat.match(text) if album_q_pat else None
        if m:
            album_name = m.group(1).strip()
            for i, q in enumerate(group):
                expl = q.get('explanation', '')
                band = extract_band(expl, lang)
                year = extract_year(expl)
                if band:
                    # First copy: keep the album-based question
                    if i == 0:
                        if lang == 'ru':
                            q['text'] = f'Какая группа записала альбом «{album_name}»?'
                        else:
                            q['text'] = f"Which band recorded the album '{album_name}'?"
                    # Subsequent copies: ask about the band's album from a different year
                    else:
                        if lang == 'ru':
                            q['text'] = f'Какой альбом {band} выпустили в {year} году?' if year else f'Какой альбом записала группа {band}?'
                        else:
                            q['text'] = f"Which album by {band} was released in {year}?" if year else f"Which album did {band} record?"
                    fixed += 1
            continue
        
        # TYPE 3: "Какая группа записала альбом X?" (no guillemets)
        if lang == 'ru':
            album_q_pat2 = re.compile(r'^Какая группа записала альбом (.+?)\?$')
        else:
            album_q_pat2 = re.compile(r"^Which band recorded the album (.+?)\?$", re.IGNORECASE)
        
        m = album_q_pat2.match(text)
        if m:
            album_first_part = m.group(1).strip()
            for i, q in enumerate(group):
                expl = q.get('explanation', '')
                band = extract_band(expl, lang)
                year = extract_year(expl)
                if band and i > 0:
                    if lang == 'ru':
                        q['text'] = f'Какой альбом {band} выпустили в {year} году?' if year else f'Какой альбом записала группа {band}?'
                    else:
                        q['text'] = f"Which album by {band} was released in {year}?" if year else f"Which album did {band} record?"
                    fixed += 1
                elif band and i == 0:
                    fixed += 1  # count as kept but already unique-ish
            continue
        
        # TYPE 4: Pairs — find any text with just 2 copies
        # For these, differentiate by incorporating info from explanation
        if len(group) == 2:
            for i, q in enumerate(group):
                expl = q.get('explanation', '')
                band = extract_band(expl, lang)
                album = extract_album(expl)
                year = extract_year(expl)
                if i > 0 and band and year:
                    if lang == 'ru':
                        q['text'] = f'В каком году {band} выпустили альбом {album}?' if album else f'В каком году {band} выпустили {text.lower()}?'
                    else:
                        q['text'] = f'When did {band} release {album}?' if album else f'When did {band} release their album?'
                    fixed += 1
                elif i == 0 and band and year:
                    # First of pair — keep but ensure it has album name if possible
                    if album and lang == 'ru':
                        q['text'] = f'Группа {band} выпустила альбом {album} в {year} году?'
                    elif album:
                        q['text'] = f'Did {band} release {album} in {year}?'
                    fixed += 1
    
    # Verify
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    log(f'  Fixed {fixed} questions, {len(remaining)} duplicate texts remaining')
    
    if remaining:
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:10]:
            log(f'    [{c}x] "{t[:90]}"')
    
    if fixed > 0:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp, path)
        log(f'  Saved!')

OUT.close()
print('Done')