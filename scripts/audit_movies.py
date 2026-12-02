import json
from collections import Counter
import re, os

for lang, filename in [('RU', 'questions-ru.json'), ('EN', 'questions-en.json')]:
    path = f'app/src/movies/assets/{filename}'
    with open(path, encoding='utf-8') as f:
        d = json.load(f)
    qs = d['questions']
    print(f'=== {lang} ({len(qs)} вопросов) ===')

    # 1. Duplicate IDs
    ids = [q['id'] for q in qs]
    dup_ids = {k: v for k, v in Counter(ids).items() if v > 1}
    if dup_ids:
        print(f'\n❌ Дубли ID: {dup_ids}')
    else:
        print(f'\n✅ ID — уникальны')

    # 2. Duplicate texts
    texts = [q['text'] for q in qs]
    dup_texts = {k: v for k, v in Counter(texts).items() if v > 1}
    if dup_texts:
        print(f'\n❌ Дубли текстов: {len(dup_texts)} групп')
        for txt, cnt in sorted(dup_texts.items(), key=lambda x: -x[1])[:20]:
            ids_sample = [q['id'] for q in qs if q['text'] == txt][:5]
            print(f'  {cnt}×: {txt[:70]}')
            print(f'    ID: {", ".join(ids_sample)}')
    else:
        print(f'\n✅ Тексты — уникальны')

    # 3. Check correctIndex balance (0..3)
    ci = Counter(q['correctIndex'] for q in qs)
    print(f'\nBalans correctIndex: {dict(sorted(ci.items()))}')

    # 4. Check difficulty distribution
    diff = Counter(q.get('difficulty', 0) for q in qs)
    print(f'Difficulty распределение: {dict(sorted(diff.items()))}')

    # 5. Check explanation length
    long_expl = [q for q in qs if len(q.get('explanation', '')) > 70]
    if long_expl:
        print(f'\n⚠️ {len(long_expl)} объяснений >70 символов')
        for q in long_expl[:3]:
            print(f'  {q["id"]}: ({len(q["explanation"])}зн) {q["explanation"][:70]}')
    else:
        print(f'\n✅ Все объяснения ≤70')

    # 6. Check each question has exactly 4 options
    bad_opts = [q for q in qs if len(q.get('options', [])) != 4]
    if bad_opts:
        print(f'\n❌ {len(bad_opts)} вопросов не с 4 опциями:')
        for q in bad_opts[:5]:
            print(f'  {q["id"]}: {len(q["options"])} опций')
    else:
        print(f'\n✅ Все вопросы с 4 опциями')

    # 7. Check correctIndex is valid (0..3)
    bad_ci = [q for q in qs if q.get('correctIndex') not in [0,1,2,3]]
    if bad_ci:
        print(f'\n❌ {len(bad_ci)} вопросов с некорректным correctIndex')
    else:
        print(f'\n✅ Все correctIndex 0..3')

    print('\n' + '='*50 + '\n')