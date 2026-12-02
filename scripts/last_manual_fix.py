#!/usr/bin/env python3
"""Fix the very last EN duplicate."""
import json, os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')

with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

qs = pack['questions']

# Find the Madvillainy triple
text = "Is Madvillainy an MF DOOM project?"
samples = [q for q in qs if q.get('text', '') == text]
print(f"Found {len(samples)} copies of '{text}':")
for s in samples:
    ci = s.get('correctIndex', -1)
    correct = s['options'][ci] if 0 <= ci < len(s['options']) else ''
    print(f"  {s['id']}: correct={correct}, expl={s['explanation']}")

# Fix 2nd and 3rd copies
if len(samples) >= 2:
    samples[1]['text'] = 'Is Madvillainy a collaboration between DOOM and Madlib?'
if len(samples) >= 3:
    samples[2]['text'] = 'Did MF DOOM create the album Madvillainy?'

# Verify
text_counts = Counter(q.get('text', '') for q in qs)
remaining = {t: c for t, c in text_counts.items() if c > 1}
print(f"\nRemaining: {len(remaining)}")
if remaining:
    for t, c in remaining.items():
        print(f"  [{c}x] \"{t}\"")

with open(path, 'w', encoding='utf-8') as f:
    json.dump(pack, f, ensure_ascii=False, indent=1)
    f.write('\n')
print("Saved!")