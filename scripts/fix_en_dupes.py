import json
from collections import Counter

path = 'app/src/music/assets/questions-en.json'
d = json.load(open(path, encoding='utf-8'))
qs = d['questions']

id_counts = Counter(q['id'] for q in qs)
dupe_ids = {k for k, v in id_counts.items() if v > 1}

print(f'Duplicate IDs to fix: {sorted(dupe_ids)}')
print(f'Total before: {len(qs)}')

# Keep LAST occurrence of each dupe ID (most recent = rewritten version)
seen = {}
new_qs = []
for q in qs:
    qid = q['id']
    if qid in dupe_ids:
        if qid in seen:
            # Replace the first occurrence with the new one
            # Actually simpler: mark first as skip, keep second
            seen[qid] = (False, q)  # mark as to be replaced
        else:
            seen[qid] = (True, q)   # mark as keeper
    else:
        new_qs.append(q)

# For dupe IDs, keep only the LAST occurrence
last_seen = {}
for q in qs:
    qid = q['id']
    if qid in dupe_ids:
        last_seen[qid] = q

# Remove all copies of dupe IDs, then add back just one (the last one)
final_qs = [q for q in qs if q['id'] not in dupe_ids]
for qid in sorted(dupe_ids):
    final_qs.append(last_seen[qid])

# Sort by ID
def sort_key(q):
    return int(q['id'][1:])

final_qs.sort(key=sort_key)

d['questions'] = final_qs
with open(path, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

print(f'Total after: {len(final_qs)}')
print(f'Unique IDs: {len(set(q["id"] for q in final_qs))}')