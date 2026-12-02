#!/usr/bin/env python3
"""Final check."""
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'final_check.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    OUT.write(f"\n=== {lang}: {len(dupes)} duplicates ===\n")
    for t, c in sorted(dupes.items(), key=lambda x: -x[1])[:15]:
        OUT.write(f"  [{c}x] \"{t[:80]}\"\n")
    
    if not dupes:
        OUT.write("  ALL CLEAN!\n")

OUT.close()
print('Done')