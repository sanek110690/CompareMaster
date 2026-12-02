import json
from collections import Counter

for lang in ['ru', 'en']:
    d = json.load(open(f'app/src/music/assets/questions-{lang}.json', encoding='utf-8'))
    qs = d['questions']
    id_counts = Counter(q['id'] for q in qs)
    dupes = {k: v for k, v in id_counts.items() if v > 1}
    print(f'=== {lang.upper()} ===')
    print(f'Total: {len(qs)}, Unique IDs: {len(set(q["id"] for q in qs))}')
    if dupes:
        print(f'Duplicate IDs ({len(dupes)}):')
        for qid, count in sorted(dupes.items()):
            items = [q for q in qs if q['id'] == qid]
            print(f'  {qid} appears {count}x')
            for i, q in enumerate(items):
                print(f'    [{i}] {q["text"][:80]}')
    else:
        print('No duplicate IDs')
    print()