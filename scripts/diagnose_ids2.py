#!/usr/bin/env python3
import json, os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    qs = pack['questions']
    ids = [q.get('id','') for q in qs]
    # sort them
    ids_sorted = sorted(ids)
    print(f"{lang}: {len(qs)} questions")
    print(f"  ID range: {ids_sorted[0]} .. {ids_sorted[-1]}")
    print(f"  First 5: {ids_sorted[:5]}")
    print(f"  Last 5: {ids_sorted[-5:]}")
    
    # Find IDs not in q0001-q5999 range
    strange = [i for i in ids if not i[1:].isdigit() or int(i[1:]) < 1 or int(i[1:]) > 5999]
    print(f"  IDs outside q0001..q5999: {len(strange)}")
    if strange:
        for s in strange[:10]:
            q = next((q for q in qs if q['id']==s), None)
            if q:
                print(f"    {s}: {q['text'][:40]}")