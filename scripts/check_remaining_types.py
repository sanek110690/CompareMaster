#!/usr/bin/env python3
"""Categorize remaining duplicate texts by type."""
import json, os, re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'remaining_types_report.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    OUT.write(f"\n=== {lang}: {len(dupes)} duplicate texts ===\n")
    
    # Sort by count descending
    sorted_dupes = sorted(dupes.items(), key=lambda x: -x[1])
    
    # Show counts >= 3 (significant duplicates)
    for text, count in sorted_dupes:
        if count >= 3:
            OUT.write(f"  [{count}x] \"{text[:100]}\"\n")
            samples = [q for q in qs if q.get('text', '') == text][:2]
            for s in samples:
                opts_str = ', '.join(str(o)[:30] for o in s['options'][:3])
                OUT.write(f"    {s['id']}: ci={s['correctIndex']} opts=[{opts_str}]\n")
                OUT.write(f"    expl=\"{s['explanation'][:80]}\"\n")
    
    # Show summary by count
    count_buckets = Counter()
    for text, count in dupes.items():
        count_buckets[count] += 1
    
    OUT.write(f"\n  Distribution by count:\n")
    for c in sorted(count_buckets.keys()):
        OUT.write(f"    {c}x: {count_buckets[c]} texts\n")

OUT.close()
print('Done')