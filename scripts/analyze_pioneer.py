import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'pioneer_analysis.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    # Find all pioneer questions
    # RU: стал пионером, EN: pioneered
    pioneer_qs = []
    for q in pack['questions']:
        text = q.get('text', '')
        if 'пионер' in text.lower() or 'pioneered' in text.lower():
            pioneer_qs.append(q)
    
    # Group by text
    by_text = Counter(q.get('text', '') for q in pioneer_qs)
    
    OUT.write(f"\n=== {lang}: {len(pioneer_qs)} pioneer questions, {len(by_text)} distinct texts ===\n")
    for text, count in sorted(by_text.items(), key=lambda x: -x[1]):
        OUT.write(f'  [{count:3d}x] "{text}"\n')

OUT.close()
print('Done')