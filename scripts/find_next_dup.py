import json
from collections import Counter

for lang, path in [('EN', 'app/src/music/assets/questions-en.json')]:
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    answers = [q['options'][q['correctIndex']].strip() for q in qs if q.get('correctIndex') is not None]
    counts = Counter(answers)
    multi = [(a, c) for a, c in counts.items() if c >= 8 and c < 12]
    multi.sort(key=lambda x: -x[1])
    print(f'=== {lang} (8-11 copies) ===')
    for ans, cnt in multi[:30]:
        print(f'  {cnt}×: {ans}')
    print()