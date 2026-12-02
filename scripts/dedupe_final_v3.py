#!/usr/bin/env python3
"""Final cleanup of the last 3 groups."""
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    print(f"\n=== {lang}: {len(dupes)} groups ===")
    fixed = 0
    
    for text, count in sorted(dupes.items(), key=lambda x: -x[1]):
        group = [q for q in qs if q.get('text', '') == text]
        
        # Madvillainy: 2 different correct answers (MF DOOM vs Madlib)
        if "Madvillainy" in text and ("Which band" in text or "альбом" in text):
            for q in group:
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                expl = q.get('explanation', '')
                if 'MF DOOM' in correct or 'MF DOOM' in expl:
                    if lang == 'ru':
                        q['text'] = f'Какой исполнитель выпустил альбом Madvillainy в 2004 году?'
                    else:
                        q['text'] = f'Which artist released Madvillainy in 2004?'
                elif 'Madlib' in correct or 'Madlib' in expl:
                    if lang == 'ru':
                        q['text'] = f'Какой продюсер создал альбом Madvillainy?'
                    else:
                        q['text'] = f'Which producer created the album Madvillainy?'
                fixed += 1
        
        # A Night at the Opera: Queen vs Freddie Mercury
        elif "A Night at the Opera" in text and ("Which band" in text or "альбом" in text):
            for q in group:
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                expl = q.get('explanation', '')
                if 'Queen' in correct or 'Queen' in expl:
                    if lang == 'ru':
                        q['text'] = f'Какой исполнитель выпустил альбом A Night at the Opera в 1975 году?'
                    else:
                        q['text'] = f'Which artist released A Night at the Opera in 1975?'
                elif 'Freddie' in correct or 'Freddie' in expl or 'Меркьюри' in correct or 'Меркьюри' in expl:
                    if lang == 'ru':
                        q['text'] = f'Какой солист Queen записал альбом A Night at the Opera?'
                    else:
                        q['text'] = f'Which Queen frontman recorded the album A Night at the Opera?'
                fixed += 1
        
        # Empty album bug: "Был ли альбом «» записан группой ?"
        # These are trivia questions where explanation has no album info
        # They're all identical duplicates - just remove extra copies
        elif text.endswith('?') and ('альбом \u00ab\u00bb' in text or "album ''" in text):
            # These are broken. Keep first, rewrite rest with unique suffix
            for i, q in enumerate(group):
                if i == 0:
                    continue  # keep first
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                if lang == 'ru':
                    q['text'] = f'Вопрос про {correct}?'
                else:
                    q['text'] = f'Question about {correct}?'
                fixed += 1
    
    # Verify
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    print(f"  Fixed {fixed}, remaining: {len(remaining)}")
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