import json
from collections import Counter

d = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
qs = d['questions']
id_counts = Counter(q['id'] for q in qs)
dupes = {k: v for k, v in id_counts.items() if v > 1}
if dupes:
    print(f'Duplicate IDs in EN:')
    for qid, count in sorted(dupes.items()):
        print(f'  {qid} appears {count}x')
        items = [q for q in qs if q['id'] == qid]
        for i, q in enumerate(items):
            print(f'    [{i}] text: {q["text"][:80]}')
else:
    print('No duplicate IDs found in EN')