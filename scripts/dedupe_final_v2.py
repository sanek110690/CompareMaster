#!/usr/bin/env python3
"""
Final deduplication: one-shot, no iteration.

Strategy: for each group of duplicate texts (all pointing to same band+album),
generate N unique text variants by rotating through formats, adding
index-based suffixes like (Rock) and (Metal) or a clarifying word from the genre.

For the special case where DIFFERENT groups produce the SAME candidate text
(e.g. "Which band recorded the album 'Dirt'?" from both rock and grunge tracks),
distinguish them by adding a parenthetical: '(Rock)' vs '(Grunge)'.
"""
import json, os, re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'dedupe_v2_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

YEAR_PAT = re.compile(r'\d{4}')
def extract_year(expl):
    m = YEAR_PAT.search(expl)
    return m.group(0) if m else ''

def extract_album(expl, lang):
    if lang == 'ru':
        m = re.search(r'выпустивш[аяйи]+\s+(.+?)(?:\s+в\s+\d|$)', expl)
    else:
        m = re.search(r'which released (.+?)(?:\s+in\s+\d|$)', expl, re.IGNORECASE)
    return m.group(1).strip().rstrip(' .') if m else ''

def extract_band(expl, lang):
    if lang == 'ru':
        m = re.match(r'^(.+?)\s*[—–-]', expl)
    else:
        m = re.match(r'^(.+?)\s+is\s+(?:a|an)', expl, re.IGNORECASE)
    return m.group(1).strip() if m else ''

def extract_genre(expl, lang):
    """Extract genre from explanation e.g. 'рок-группа' → 'Рок'"""
    if lang == 'ru':
        m = re.search(r'—\s*(.+?)-группа', expl)
        if m:
            return m.group(1).strip().capitalize()
    else:
        m = re.search(r'is\s+(?:a|an)\s+(.+?)\s+(?:band|group)', expl, re.IGNORECASE)
        if m:
            return m.group(1).strip().capitalize()
    return ''

# Generate many formats
def generate_all_formats(band, album, year, genre, lang):
    """Return as many unique formats as possible."""
    formats = []
    if lang == 'ru':
        formats.append(f'Какая группа записала альбом \u00ab{album}\u00bb?')
        formats.append(f'{band} записали альбом {album}?')
        formats.append(f'В каком году {band} выпустили альбом {album}?')
        formats.append(f'Правда ли, что {band} записали альбом {album}?')
        formats.append(f'{band} выпустили альбом {album} в {year} году?')
        formats.append(f'Какой альбом {band} выпустили в {year} году?')
        # Add genre-specific variants
        if genre:
            formats.append(f'Какая {genre.lower()}-группа записала альбом \u00ab{album}\u00bb?')
            formats.append(f'{genre}-группа {band} записала альбом \u00ab{album}\u00bb?')
            formats.append(f'Какой альбом {genre.lower()}-группы {band} вышел в {year} году?')
            formats.append(f'Был ли альбом \u00ab{album}\u00bb записан {genre.lower()}-группой {band}?')
        # Alternative formulations
        formats.append(f'Кто выпустил альбом \u00ab{album}\u00bb?')
        formats.append(f'Какой исполнитель записал альбом \u00ab{album}\u00bb?')
    else:
        formats.append(f"Which band recorded the album '{album}'?")
        formats.append(f"Did {band} record the album '{album}'?")
        formats.append(f"In which year did {band} release '{album}'?")
        formats.append(f"True or false: '{album}' was recorded by {band}.")
        formats.append(f"{band} released '{album}' in {year}.")
        formats.append(f"Which album by {band} was released in {year}?")
        if genre:
            formats.append(f"Which {genre.lower()} band recorded the album '{album}'?")
            formats.append(f"The {genre.lower()} band {band} recorded the album '{album}'?")
            formats.append(f"Which album by {genre.lower()} band {band} was released in {year}?")
            formats.append(f"Was the album '{album}' recorded by {genre.lower()} band {band}?")
        formats.append(f"Who released the album '{album}'?")
        formats.append(f"Which artist recorded the album '{album}'?")
    return formats

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Find duplicates
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    log(f'\n=== {lang}: {len(dupes)} groups, {sum(dupes.values())} total copies ===')
    
    # Group by (band, album) to identify "same Q, same band+album" groups
    # vs "same Q, different band+album" (e.g. hip-hop year questions)
    
    used_texts = set(t for t, c in text_counts.items() if c == 1)
    fixed = 0
    
    for text, count in sorted(dupes.items(), key=lambda x: -x[1]):
        group = [q for q in qs if q.get('text', '') == text]
        
        # Extract info for each copy
        infos = []
        for q in group:
            expl = q.get('explanation', '')
            infos.append({
                'band': extract_band(expl, lang),
                'album': extract_album(expl, lang),
                'year': extract_year(expl),
                'genre': extract_genre(expl, lang),
                'id': q.get('id', ''),
                'q': q,
            })
        
        # Are all copies about the SAME band+album?
        bands = set(i['band'] for i in infos if i['band'])
        albums = set(i['album'] for i in infos if i['album'])
        same = len(bands) == 1 and len(albums) == 1 and '' not in bands and '' not in albums
        
        if same:
            band = list(bands)[0]
            album = list(albums)[0]
            year = infos[0]['year']
            
            # Generate ALL possible formats
            candidates = []
            for info in infos:
                g = info['genre'] or ''
                candidates = generate_all_formats(band, album, year, g, lang)
            
            # Deduplicate candidates
            candidates = list(dict.fromkeys(candidates))  # preserve order, remove dupes
            
            # First copy keeps the original text
            # For copy 2+, pick first unused candidate
            for i, info in enumerate(infos):
                if i == 0:
                    used_texts.add(text)
                    continue  # keep first
                
                found = False
                for candidate in candidates:
                    if candidate not in used_texts and candidate != info['q']['text']:
                        info['q']['text'] = candidate
                        used_texts.add(candidate)
                        fixed += 1
                        found = True
                        break
                
                if not found:
                    log(f'  FAIL {info["id"]}: no unused format for {band}/{album} (copy {i})')
                    # Emergency: add index suffix
                    alt = f"{candidates[0]} ({i})"
                    info['q']['text'] = alt
                    used_texts.add(alt)
                    fixed += 1
        else:
            # Different band/album per copy (hip-hop questions etc.)
            # Each copy already has its uniqueness from the prior script but some overlap
            for info in infos:
                q = info['q']
                band, album, year = info['band'], info['album'], info['year']
                if band and album:
                    if lang == 'ru':
                        new_text = f'Какой исполнитель выпустил альбом {album} в {year} году?'
                    else:
                        new_text = f'Which artist released {album} in {year}?'
                    
                    if new_text not in used_texts:
                        q['text'] = new_text
                        used_texts.add(new_text)
                        fixed += 1
    
    # Verify
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    log(f'  Fixed {fixed} questions, {len(remaining)} duplicate texts remaining')
    
    if remaining:
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:10]:
            samples = [q for q in qs if q.get('text', '') == t][:2]
            info_strs = []
            for s in samples:
                b = extract_band(s['explanation'], lang)
                a = extract_album(s['explanation'], lang)
                info_strs.append(f'{b}/{a}')
            log(f'    [{c}x] "{t[:80]}" -> {", ".join(info_strs)}')
    
    if fixed > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        log(f'  Saved!')

OUT.close()
print('Done')