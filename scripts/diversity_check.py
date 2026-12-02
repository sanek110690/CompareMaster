#!/usr/bin/env python3
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'diversity_report.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    qs = pack['questions']
    texts = [q.get('text','') for q in qs]
    
    # Count unique texts
    unique = len(set(texts))
    OUT.write(f"\n=== {lang}: {len(qs)} questions, {unique} unique texts ===\n")
    
    # Show pattern breakdown by first 50 chars
    patterns = Counter(q.get('text','')[:50] for q in qs)
    OUT.write(f"  Patterns (first 50 chars): {len(patterns)} unique patterns\n")
    for p, cnt in patterns.most_common(15):
        OUT.write(f"    [{cnt}x] {p}...\n")
    
    # Show exact duplicates if any
    dupes = {t:c for t,c in Counter(texts).items() if c > 1}
    if dupes:
        OUT.write(f"  DUPLICATE TEXTS: {len(dupes)}\n")
        for t,c in sorted(dupes.items(), key=lambda x:-x[1])[:10]:
            OUT.write(f"    [{c}x] {t[:60]}\n")
    else:
        OUT.write(f"  NO DUPLICATE TEXTS\n")
    
    # Sample 20 random questions
    import random
    random.seed(44)
    OUT.write(f"\n  Sample questions:\n")
    for q in random.sample(qs, 20):
        opts = q.get('options',[])
        ci = q.get('correctIndex',-1)
        correct = opts[ci] if 0 <= ci < len(opts) else '?'
        OUT.write(f"    [{q['id']}] {q['text'][:65]} (ans: {correct})\n")

OUT.close()
print('Done')