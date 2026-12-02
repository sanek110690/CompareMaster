#!/usr/bin/env python3
"""Deduplication v3: each duplicate copy gets a UNIQUE question text.

For groups with same correct band + album:
  Copy 0: "Which band recorded the album '{album}'?" (standard)
  Copy 1: "Did {band} record '{album}'?" (yes/no)
  Copy 2: "In which year did {band} release '{album}'?" (year question)
  Copy 3: "Which label released '{album}' by {band}?" (if no label, use copy 0 format with diff wording)
  Copy 4+: "True or false: '{album}' was recorded by {band}."
  
For hip-hop year groups (already differentiated by unique album name):
  Just verify they're unique and fix remaining.
"""
import json, os, re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'dedupe_v3_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

YEAR_PAT = re.compile(r'в\s+(\d{4})\s+году|in\s+(\d{4})')
def extract_year(expl):
    m = YEAR_PAT.search(expl)
    return m.group(1) or m.group(2) if m else ''

def extract_album(expl):
    m = re.search(r'выпустивш[аяйи]+\s+(.+?)(?:\s+в\s+\d|$)', expl)
    if m:
        return m.group(1).strip().rstrip(' .')
    m = re.search(r'which released (.+?)(?:\s+in\s+\d|$)', expl, re.IGNORECASE)
    if m:
        return m.group(1).strip().rstrip(' .')
    return ''

def extract_band(expl, lang):
    if lang == 'ru':
        m = re.match(r'^(.+?)\s*[—–-]', expl)
    else:
        m = re.match(r'^(.+?)\s+is\s+(?:a|an)', expl, re.IGNORECASE)
    return m.group(1).strip() if m else ''

def make_unique_text(copy_idx, total_copies, band, album, year, lang):
    """Generate a unique question text for each copy index."""
    templates = []
    if lang == 'ru':
        templates = [
            f'Какая группа записала альбом «{album}»?',   # 0
            f'{band} записали альбом {album}?',            # 1
            f'В каком году {band} выпустили альбом {album}?',  # 2
            f'Какой альбом {band} выпустили в {year} году?',   # 3
            f'Правда ли, что {band} записали альбом {album}?',  # 4
        ]
    else:
        templates = [
            f"Which band recorded the album '{album}'?",       # 0
            f"Did {band} record the album '{album}'?",         # 1
            f"In which year did {band} release '{album}'?",    # 2
            f"Which album by {band} was released in {year}?",  # 3
            f"True or false: '{album}' was recorded by {band}.", # 4
        ]
    
    idx = copy_idx % len(templates)
    return templates[idx]

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Group by text
    text_groups = defaultdict(list)
    for q in qs:
        text_groups[q.get('text', '')].append(q)
    
    dupes = {t: g for t, g in text_groups.items() if len(g) > 1}
    total_dupes = sum(len(g) for g in dupes.values())
    log(f'\n=== {lang}: {len(dupes)} groups, {total_dupes} total copies ===')
    
    fixed = 0
    
    for text, group in dupes.items():
        # Get band/album/year from each question's explanation
        infos = []
        for q in group:
            expl = q.get('explanation', '')
            infos.append({
                'band': extract_band(expl, lang),
                'album': extract_album(expl),
                'year': extract_year(expl),
                'id': q.get('id', ''),
                'opts': q.get('options', []),
                'ci': q.get('correctIndex', -1),
            })
        
        # Are all explanations pointing to the SAME band + album?
        # (e.g. "Which of these bands recorded the album 'Hotel California'?" — all 5 say Eagles)
        bands = set(i['band'] for i in infos if i['band'])
        albums = set(i['album'] for i in infos if i['album'])
        
        same_band_album = len(bands) == 1 and len(albums) == 1 and '' not in bands and '' not in albums
        
        if same_band_album:
            # All copies are about the same band+album. Differentiate by format.
            band = list(bands)[0]
            album = list(albums)[0]
            year = infos[0]['year']
            
            for copy_idx, q in enumerate(group):
                new_text = make_unique_text(copy_idx, len(group), band, album, year, lang)
                q['text'] = new_text
                fixed += 1
        else:
            # Different band/album per copy (hip-hop year questions, etc.)
            # Each might already be unique but let's ensure
            for i, q in enumerate(group):
                info = infos[i]
                expl = q.get('explanation', '')
                if info['band'] and info['album'] and info['year']:
                    # Differentiate by using artist+album
                    new_text = None
                    q_text = q.get('text', '')
                    
                    # Check if this is a hip-hop year question
                    if lang == 'ru' and 'альбом вышел' in q_text:
                        new_text = f'Какой исполнитель выпустил альбом {info["album"]} в {info["year"]} году?'
                    elif not lang == 'ru' and 'album was released' in q_text.lower():
                        new_text = f'Which artist released {info["album"]} in {info["year"]}?'
                    
                    if new_text:
                        q['text'] = new_text
                        fixed += 1
    
    # Verify
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    log(f'  Fixed {fixed} questions, {len(remaining)} duplicate texts remaining')
    
    if remaining:
        # Group remaining by type
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:15]:
            # Show sample questions
            samples = [q for q in qs if q.get('text', '') == t][:2]
            band0 = extract_band(samples[0]['explanation'], lang) if samples else ''
            band1 = extract_band(samples[1]['explanation'], lang) if len(samples) > 1 else ''
            log(f'  [{c}x] "{t[:80]}" (bands: {band0}, {band1})')
    
    if fixed > 0:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp, path)
        log(f'  Saved!')

OUT.close()
print('Done')