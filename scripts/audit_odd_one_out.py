import json, re
from collections import Counter

editions = ['classic', 'animals', 'famous', 'inventions', 'movies', 'music']

for ed in editions:
    path = f'app/src/{ed}/assets/questions-ru.json'
    if ed == 'classic':
        path = 'app/src/classic/assets/questions-ru.json'
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
    except FileNotFoundError:
        print(f'{ed}: файл не найден')
        continue

    qs = d['questions']
    print(f'\n{"="*50}')
    print(f'{ed.upper()} — {len(qs)} вопросов')

    # Show first 3 questions to understand structure
    print(f'\nСтруктура (первые 3 вопроса):')
    for q in qs[:3]:
        print(f'  id={q["id"]} diff={q.get("difficulty","?")}')
        print(f'  text: {q["text"][:70]}')
        print(f'  opts: {q["options"]}')
        print(f'  ci={q["correctIndex"]} → {q["options"][q["correctIndex"]]}')
        expl = q.get('explanation', '')
        print(f'  expl: {str(expl)[:60]}')
        # Check for extra fields
        extra = {k: v for k, v in q.items() if k not in ['id','text','options','correctIndex','difficulty','explanation']}
        if extra:
            print(f'  extra: {extra}')
        print()

    # Check for extra fields across all questions
    all_keys = set()
    for q in qs:
        all_keys.update(q.keys())
    extra_keys = all_keys - {'id','text','options','correctIndex','difficulty','explanation'}
    if extra_keys:
        print(f'Дополнительные поля: {extra_keys}')
        # Show values for one question
        for k in extra_keys:
            vals = Counter(str(q.get(k, '')) for q in qs)
            print(f'  {k}: {len(vals)} уникальных значений (топ-5: {[v for v,_ in vals.most_common(5)]})')
    print()

    # Analyse question starters to infer types
    starters = Counter()
    for q in qs:
        s = q['text'][:30]
        starters[s] += 1

    print(f'Типы вопросов (по началу текста):')
    for s, c in starters.most_common(10):
        print(f'  {c:5d}× {s}')
    print()