import json, re, os
d = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
qs = {q['id']: q for q in d['questions']}

# find fix IDs with diff != 3
fix_ids = set()
for script in sorted([f for f in os.listdir('scripts') if f.startswith('fix_') and f.endswith('.py')]):
    content = open(f'scripts/{script}', encoding='utf-8').read()
    ids = re.findall(r'"id":\s*"(q\d+)"', content)
    fix_ids.update(ids)

for qid in sorted(fix_ids, key=lambda x: int(x[1:])):
    q = qs[qid]
    if q['difficulty'] != 3:
        print(f'{qid}: diff={q["difficulty"]} — {q["text"][:70]}')