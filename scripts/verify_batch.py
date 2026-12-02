import json
from collections import defaultdict

LO, HI = 2181, 2480

for lang in ['ru', 'en']:
    d = json.load(open(f'app/src/music/assets/questions-{lang}.json', encoding='utf-8'))
    qs = d['questions']
    ids = [q['id'] for q in qs]
    m = {q['id']: q for q in qs}
    print(f'[{lang}] total={len(qs)} unique={len(set(ids))}')
    for qid in ['q2421', 'q2431', 'q2474', 'q2480']:
        q = m[qid]
        print(f"  {qid}: {q['text']} | opts={q['options']} | ci={q['correctIndex']} diff={q['difficulty']} genre={q.get('genre')}")
    print()

print('=== repeated correct answers (non-numeric-ish) in range ===')
for lang in ['ru', 'en']:
    d = json.load(open(f'app/src/music/assets/questions-{lang}.json', encoding='utf-8'))
    qs = [q for q in d['questions'] if LO <= int(q['id'][1:]) <= HI]
    by_ans = defaultdict(list)
    for q in qs:
        by_ans[q['options'][q['correctIndex']].strip().lower()].append(q)
    print(f'[{lang}]')
    for ans, group in sorted(by_ans.items()):
        if len(group) > 1 and not ans.isdigit():
            print(f"  answer='{group[0]['options'][group[0]['correctIndex']]}'")
            for q in group:
                print(f"     {q['id']}: {q['text']}")
