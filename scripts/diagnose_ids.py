#!/usr/bin/env python3
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    print(f"\n=== {lang}: {len(qs)} questions ===")
    
    # Find q6001+ IDs
    batch_ids = [q for q in qs if q.get('id','').startswith('q6')]
    print(f"  q6xxx IDs: {len(batch_ids)}")
    
    # Show first 20 q6xxx questions
    for q in batch_ids[:20]:
        print(f"    [{q['id']}] {q['text'][:60]}")
    
    # Check for duplicates
    texts = [q.get('text','') for q in qs]
    dupes = {t:c for t,c in Counter(texts).items() if c > 1}
    if dupes:
        print(f"  DUPLICATES: {len(dupes)}")
        for t,c in sorted(dupes.items(), key=lambda x:-x[1])[:10]:
            print(f"    [{c}x] {t[:60]}")
    else:
        print(f"  No duplicates!")