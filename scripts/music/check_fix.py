#!/usr/bin/env python3
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('app/src/music/assets/questions-ru.json', encoding='utf-8') as f:
    data = json.load(f)

fixed_ids = ['q2015', 'q519', 'q1021', 'q4053', 'q5000']
for q in data['questions']:
    if q['id'] in fixed_ids:
        print(f"{q['id']}: {q['text']}")
        print(f"  options: {q['options']}")
        print(f"  correctIndex: {q['correctIndex']}, difficulty: {q['difficulty']}")
        print()

bad = [q['id'] for q in data['questions'] if 'Что объединяет' in q['text'] or '(все они' in q['text']]
print(f"Осталось со старым текстом: {len(bad)} вопросов")
if bad:
    for b in bad[:5]:
        print(f"  {b}")