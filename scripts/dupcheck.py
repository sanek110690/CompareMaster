import json
from collections import defaultdict

LO, HI = 2181, 2420

for lang in ['ru', 'en']:
    d = json.load(open(f'app/src/music/assets/questions-{lang}.json', encoding='utf-8'))
    qs = [q for q in d['questions'] if LO <= int(q['id'][1:]) <= HI]
    by_ans = defaultdict(list)
    for q in qs:
        by_ans[q['options'][q['correctIndex']].strip().lower()].append(q)
    print(f'[{lang}] repeated correct answers within q{LO}-{HI}:')
    for ans, group in sorted(by_ans.items()):
        if len(group) > 1:
            # skip numeric coincidences (different questions, same number)
            print(f"  answer='{group[0]['options'][group[0]['correctIndex']]}'")
            for q in group:
                print(f"     {q['id']}: {q['text']}")
    print()
