import json

for lang in ['ru', 'en']:
    d = json.load(open(f'app/src/music/assets/questions-{lang}.json', encoding='utf-8'))
    m = {q['id']: q for q in d['questions']}
    q = m['q2342']
    print(f"[{lang}] {q['id']}: {q['text']} | ci={q['correctIndex']} opts={q['options']}")