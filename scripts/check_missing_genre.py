import json

d = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
miss = [q for q in d['questions'] if not q.get('genre')]
print(f'Missing genre in RU: {len(miss)}')
for q in miss[:20]:
    print(f"  {q['id']}: {q['text'][:80]}")

d = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
miss_en = [q for q in d['questions'] if not q.get('genre')]
print(f'\nMissing genre in EN: {len(miss_en)}')
for q in miss_en[:20]:
    print(f"  {q['id']}: {q['text'][:80]}")
    
# Also check which specific IDs have duplicates in text (groups >2)
from collections import defaultdict

for lang, path in [('RU', 'app/src/music/assets/questions-ru.json'), ('EN', 'app/src/music/assets/questions-en.json')]:
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    by_answer = defaultdict(list)
    for q in qs:
        ans = q['options'][q['correctIndex']].strip().lower()
        by_answer[ans].append(q)
    big_groups = {a: g for a, g in by_answer.items() if len(g) > 2 and not a.replace('.','').replace("'",'').isdigit()}
    print(f'\n=== {lang}: same answer >2 ===')
    for ans, group in sorted(big_groups.items()):
        print(f'  answer="{group[0]["options"][group[0]["correctIndex"]]}" ({len(group)}x):')
        print(f'    IDs: {[q["id"] for q in group]}')