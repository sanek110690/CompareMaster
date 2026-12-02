#!/usr/bin/env python3
"""Make every duplicate question text unique by incorporating album name from explanation.

RU explanation format: "[Band] — [genre]-группа, выпустившая [Album] в [Year] году."
EN explanation format: "[Band] is a [genre] band, which released [Album] in [Year]."

Strategy: extract album name from explanation, rewrite the question text.
"""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'dedupe_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Find duplicate texts
    text_groups = {}
    for q in qs:
        t = q.get('text', '')
        if t not in text_groups:
            text_groups[t] = []
        text_groups[t].append(q)
    
    dupes = {t: g for t, g in text_groups.items() if len(g) > 1}
    
    if lang == 'ru':
        # RU album extraction: "выпустившая [Album] в " or "выпустивший [Album] в "
        # or "выпустившая [Album] (год)"  
        album_pat = re.compile(r'выпустивш[ая]+\s+(.+?)\s+в\s+\d')
        # Also handle "выпустивший"
        album_pat2 = re.compile(r'выпустивши[йя]\s+(.+?)\s+в\s+\d')
        # Fallback: after "выпустившая/выпустивший " to end
        album_pat3 = re.compile(r'выпустивш[аяйи]\s+(.+?)$')
    else:
        # EN album extraction: "which released [Album] in [Year]"
        album_pat = re.compile(r'which released (.+?) in \d')
        album_pat3 = re.compile(r'which released (.+?)$')
    
    fixed_texts = 0
    fixed_style = 0
    fixed_plays = 0
    
    for text, group in dupes.items():
        for q in group:
            expl = q.get('explanation', '')
            old_text = q.get('text', '')
            
            # Extract album name
            album = None
            if lang == 'ru':
                m = album_pat.search(expl)
                if not m:
                    m = album_pat2.search(expl)
                if not m:
                    m = album_pat3.search(expl)
            else:
                m = album_pat.search(expl)
                if not m:
                    m = album_pat3.search(expl)
            
            if m:
                album = m.group(1).strip()
                # Remove trailing punctuation
                album = album.rstrip(' .')
            
            if not album:
                log(f'  FAIL {q["id"]}: no album in "{expl[:80]}"')
                continue
            
            # Determine question type and rewrite
            new_text = None
            
            if lang == 'ru':
                # Style question
                if 'стилем и звучанием' in old_text:
                    if 'рок' in expl.lower() or 'рок-групп' in expl:
                        new_text = f'Какая рок-группа записала альбом {album}?'
                    elif 'поп' in expl.lower():
                        new_text = f'Какая поп-группа записала альбом {album}?'
                    elif 'джа��' in expl.lower():
                        new_text = f'Какая джаз-группа записала альбом {album}?'
                    else:
                        new_text = f'Какая группа записала альбом {album}?'
                    fixed_style += 1
                # Plays question
                elif 'играет' in old_text:
                    new_text = f'Какая группа записала альбом {album}?'
                    fixed_plays += 1
                # Album question (already has album name, may need fixing if still duplicate)
                elif 'записала альбом' in old_text:
                    # These should already be unique... check if still same
                    # Keep the original if it's already unique
                    continue
            else:
                # EN
                if 'style and sound' in old_text.lower():
                    if 'rock' in expl.lower():
                        new_text = f'Which rock band recorded the album {album}?'
                    elif 'pop' in expl.lower():
                        new_text = f'Which pop band recorded the album {album}?'
                    elif 'jazz' in expl.lower():
                        new_text = f'Which jazz band recorded the album {album}?'
                    else:
                        new_text = f'Which band recorded the album {album}?'
                    fixed_style += 1
                elif 'plays' in old_text.lower():
                    new_text = f'Which band recorded the album {album}?'
                    fixed_plays += 1
                elif 'recorded the album' in old_text.lower():
                    continue
            
            if new_text and new_text != old_text:
                q['text'] = new_text
                fixed_texts += 1
    
    log(f'\n{lang}: fixed {fixed_texts} texts ({fixed_style} style + {fixed_plays} plays)')
    
    # Verify remaining duplicates
    text_counts = {}
    for q in qs:
        t = q.get('text', '')
        text_counts[t] = text_counts.get(t, 0) + 1
    
    remaining = {t: c for t, c in text_counts.items() if c > 1}
    log(f'  Remaining duplicate texts: {len(remaining)}')
    
    if remaining:
        # Show the worst offenders
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:5]:
            log(f'    [{c}x] "{t[:80]}"')
    
    # Save
    if fixed_texts > 0:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp, path)
        log(f'  Saved!')

OUT.close()
print('Done')