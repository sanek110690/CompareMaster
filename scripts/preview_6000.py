import json, random
ru = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
en = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
random.seed(42)
print('=== 15 random questions (RU + EN pair) ===')
pairs = list(zip(ru['questions'], en['questions']))
sample = random.sample(pairs, min(15, len(pairs)))
for q, eq in sample:
    t = q['text']
    opts = ' | '.join(f"{o}" for o in q['options'])
    et = eq['text']
    eopts = ' | '.join(f"{o}" for o in eq['options'])
    print(f"{q['id']}: {t}")
    print(f"  EN: {et}")
    print(f"  [{opts}] ci={q['correctIndex']} diff={q['difficulty']}")
    print(f"  [{eopts}] ci_en={eq['correctIndex']}")
    print(f"  exp: {q['explanation']}")
    print()