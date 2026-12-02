import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'pioneer_count.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Count by exact text
    text_counts = Counter()
    for q in qs:
        t = q.get('text', '')
        text_counts[t] += 1
    
    # Show texts that appear more than once
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    out.write(f'\n=== {lang}: {len(dupes)} duplicate texts ===\n')
    
    for text, count in sorted(dupes.items(), key=lambda x: -x[1])[:30]:
        out.write(f'  [{count}x] {text[:80]}\n')

out.close()
print('Done')