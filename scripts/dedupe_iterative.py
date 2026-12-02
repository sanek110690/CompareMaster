#!/usr/bin/env python3
"""
Iterative deduplication: loop until no duplicate texts remain.

For each group of duplicate texts, make each copy unique using a rotating set of formats.
Track all USED texts globally to avoid cross-group collisions.
"""
import json, os, re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'dedupe_iter_report.txt'), 'w', encoding='utf-8')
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

def make_unique_formats(copy_idx, band, album, year, lang):
    """Return a list of candidate formats for this copy, in priority order."""
    if lang == 'ru':
        candidates = [
            f'Какая группа записала альбом \u00ab{album}\u00bb?',
            f'{band} записали альбом {album}?',
            f'В каком году {band} выпустили альбом {album}?',
            f'Правда ли, что {band} записали альбом {album}?',
            f'Какой альбом {band} выпустили в {year} году?',
            f'{band} выпустили альбом {album} в {year} году?',
        ]
    else:
        candidates = [
            f"Which band recorded the album '{album}'?",
            f"Did {band} record the album '{album}'?",
            f"In which year did {band} release '{album}'?",
            f"True or false: '{album}' was recorded by {band}.",
            f"Which album by {band} was released in {year}?",
            f"{band} released '{album}' in {year}.",
        ]
    # Cycle through candidates based on copy_idx, then try offset if needed
    return candidates, copy_idx % len(candidates)

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    loop_count = 0
    
    while True:
        # Find duplicates
        text_counts = Counter(q.get('text', '') for q in qs)
        dupes = {t: c for t, c in text_counts.items() if c > 1}
        
        if not dupes:
            log(f'{lang}: Iteration {loop_count} — done! No duplicates.')
            break
        
        loop_count += 1
        fixed = 0
        
        log(f'\n{lang} Iteration {loop_count}: {len(dupes)} groups, {sum(dupes.values())} copies')
        
        # Track texts already in use (non-duplicate texts)
        used_texts = set(t for t, c in text_counts.items() if c == 1)
        
        # Process each group
        for text, count in sorted(dupes.items(), key=lambda x: -x[1]):
            group = [q for q in qs if q.get('text', '') == text]
            
            for copy_idx, q in enumerate(group):
                if copy_idx == 0:
                    # First copy keeps the text, unless it's a clear format to improve
                    # Actually, keep it as-is to minimize changes
                    continue
                
                expl = q.get('explanation', '')
                band = extract_band(expl, lang)
                album = extract_album(expl)
                year = extract_year(expl)
                
                if not band or not album:
                    # Can't differentiate without band/album info
                    continue
                
                candidates, start_idx = make_unique_formats(copy_idx, band, album, year, lang)
                
                # Try each candidate starting from the preferred index
                found = False
                for offset in range(len(candidates)):
                    idx = (start_idx + offset) % len(candidates)
                    candidate = candidates[idx]
                    if candidate not in used_texts and candidate != q.get('text', ''):
                        q['text'] = candidate
                        used_texts.add(candidate)
                        fixed += 1
                        found = True
                        break
                
                if not found:
                    log(f'  WARN: could not find unique text for {q["id"]}')
        
        if fixed > 0:
            # Write to temp file first, then copy (Windows-safe)
            import tempfile, shutil
            os.makedirs(os.path.join(BASE, 'scripts', 'tmp'), exist_ok=True)
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', delete=False, dir=os.path.join(BASE, 'scripts', 'tmp'), suffix='.json') as f:
                json.dump(pack, f, ensure_ascii=False, indent=1)
                f.write('\n')
                tmp_path = f.name
            shutil.copy(tmp_path, path)
            os.unlink(tmp_path)
            log(f'  Iteration {loop_count}: fixed {fixed}')
        else:
            log(f'  Iteration {loop_count}: could not fix any more')
            break
    
    # Final verification
    text_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in text_counts.items() if c > 1}
    if remaining:
        log(f'\n  FINAL remaining: {len(remaining)} groups')
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:10]:
            log(f'    [{c}x] "{t[:80]}"')
    else:
        log(f'\n  FINAL: ALL CLEAN!')

OUT.close()
print('Done')