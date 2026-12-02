import json
from collections import Counter

path = 'app/src/music/assets/questions-en.json'
d = json.load(open(path, encoding='utf-8'))
qs = d['questions']

id_counts = Counter(q['id'] for q in qs)
dupe_ids = {k for k, v in id_counts.items() if v > 1}

print(f'Duplicate IDs to fix: {sorted(dupe_ids)}')

seen = set()
new_qs = []
for q in qs:
    qid = q['id']
    if qid in dupe_ids:
        if qid in seen:
            # Second encounter — KEEP this (append)
            new_qs.append(q)
        else:
            # First encounter — SKIP
            seen.add(qid)
    else:
        new_qs.append(q)

d['questions'] = new_qs
with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(f'Before: {len(qs)} → After: {len(new_qs)}')
print(f'Unique IDs: {len(set(q["id"] for q in d["questions"]))}')