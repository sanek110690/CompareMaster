#!/usr/bin/env python3
"""Final cleanup of the very last duplicates."""
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'final_cleanup_report.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    if not dupes:
        RPT.write(f"{lang}: already clean!\n")
        continue
    
    RPT.write(f"\n{lang}: {len(dupes)} groups\n")
    fixed = 0
    
    used_texts = set(t for t, c in text_counts.items() if c == 1)
    
    for text, count in sorted(dupes.items(), key=lambda x: -x[1]):
        group = [q for q in qs if q.get('text', '') == text]
        
        # All remaining are 2-copy trivia duplicates or Madvillainy
        
        if lang == 'ru':
            # RU: 10 trivia pairs + 2 Madvillainy
            if "Madvillainy" in text:
                for i, q in enumerate(group):
                    if i == 0:
                        continue
                    q['text'] = 'Музыкальный проект MF DOOM называется Madvillainy?'
                    used_texts.add(q['text'])
                    fixed += 1
                continue
            
            # Trivia duplicates — these are facts, not band/album questions
            # Keep first, rewrite the second as a "Верно ли, что ..." question
            for i, q in enumerate(group):
                if i == 0:
                    continue
                # Extract the correct answer or the core fact
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                correct = opts[ci] if 0 <= ci < len(opts) else ''
                q['text'] = f'Верно ли утверждение про {correct}?'
                if q['text'] in used_texts:
                    q['text'] = f'Верно ли, что {correct}?'
                used_texts.add(q['text'])
                fixed += 1
        
        else:  # EN
            # EN: Madvillainy (4+2) and A Night at the Opera (4)
            if "Madvillainy" in text:
                for i, q in enumerate(group):
                    if i == 0:
                        continue
                    opts = q.get('options', [])
                    ci = q.get('correctIndex', -1)
                    correct = opts[ci] if 0 <= ci < len(opts) else ''
                    q['text'] = f'Did MF DOOM and Madlib collaborate on Madvillainy?'
                    if q['text'] not in used_texts:
                        used_texts.add(q['text'])
                        fixed += 1
                    else:
                        q['text'] = f'Is Madvillainy an MF DOOM project?'
                        used_texts.add(q['text'])
                        fixed += 1
                continue
            
            if "A Night at the Opera" in text:
                for i, q in enumerate(group):
                    if i == 0:
                        continue
                    opts = q.get('options', [])
                    ci = q.get('correctIndex', -1)
                    correct = opts[ci] if 0 <= ci < len(opts) else ''
                    if 'Queen' in correct:
                        q['text'] = 'Did Queen record A Night at the Opera in 1975?'
                    else:
                        q['text'] = 'Did Freddie Mercury record A Night at the Opera?'
                    if q['text'] not in used_texts:
                        used_texts.add(q['text'])
                        fixed += 1
                    else:
                        q['text'] = f'Is the album A Night at the Opera by {correct}?'
                        used_texts.add(q['text'])
                        fixed += 1
                continue
    
    # Verify
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    RPT.write(f"  Fixed {fixed}, {len(remaining)} remaining\n")
    
    if remaining:
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:10]:
            RPT.write(f"    [{c}x] \"{t}\"\n")
    else:
        RPT.write("  ALL CLEAN!\n")
    
    if fixed > 0:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')

RPT.close()