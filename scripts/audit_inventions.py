import json
from collections import Counter

for lang, path in [('RU', 'app/src/inventions/assets/questions-ru.json'),
                   ('EN', 'app/src/inventions/assets/questions-en.json')]:
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    answers = [q['options'][q['correctIndex']].strip()
               for q in qs if q.get('correctIndex') is not None]

    counts = Counter(answers)
    dupes = {k: v for k, v in counts.items() if v > 1}

    print(f'=== {lang} ({len(qs)} вопросов) ===')
    if not dupes:
        print('  ✅ Дублей нет')
    else:
        print(f'  ❌ Найдено {len(dupes)} групп дублей:\n')
        # ID вопросов для каждого дубля
        answer_to_ids = {}
        for q in qs:
            ans = q['options'][q['correctIndex']].strip()
            if ans in dupes:
                answer_to_ids.setdefault(ans, []).append(q['id'])
        for ans, cnt in sorted(dupes.items(), key=lambda x: -x[1]):
            ids = answer_to_ids[ans]
            sample = [q for q in qs if q['options'][q['correctIndex']].strip() == ans]
            genre = sample[0].get('genre', '?')
            print(f'  {cnt}×: {ans}  [{genre}]')
            # print sample question
            print(f'       ID: {", ".join(ids)}')
            print()
    print()

# Also check ID uniqueness
for lang, path in [('RU', 'app/src/inventions/assets/questions-ru.json'),
                   ('EN', 'app/src/inventions/assets/questions-en.json')]:
    d = json.load(open(path, encoding='utf-8'))
    ids = [q['id'] for q in d['questions']]
    dup_ids = [k for k, v in Counter(ids).items() if v > 1]
    print(f'{lang}: дубли ID: {dup_ids if dup_ids else "✅ нет"}')