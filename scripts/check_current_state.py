import json
from collections import Counter

ru = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
en = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))

ru_d = Counter(q['difficulty'] for q in ru['questions'])
en_d = Counter(q['difficulty'] for q in en['questions'])
print(f'RU: {dict(sorted(ru_d.items()))}')
print(f'EN: {dict(sorted(en_d.items()))}')

ru_by_id = {q['id']: q for q in ru['questions']}
diff = sum(1 for q in en['questions'] if q['difficulty'] != ru_by_id[q['id']]['difficulty'])
print(f'Расхождений: {diff}')

# Show specific differences
if diff > 0:
    print('Примеры:')
    count = 0
    for q in en['questions']:
        ru_q = ru_by_id[q['id']]
        if q['difficulty'] != ru_q['difficulty'] and count < 5:
            print(f'  {q["id"]}: EN={q["difficulty"]} RU={ru_q["difficulty"]} — {q["text"][:50]}')
            count += 1