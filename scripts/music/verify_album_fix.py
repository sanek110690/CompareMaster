#!/usr/bin/env python3
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('app/src/music/assets/questions-ru.json', encoding='utf-8') as f:
    data = json.load(f)

print("=== Sample fixed questions ===")
for qid in ['q2015', 'q519', 'q1021', 'q4053', 'q5000']:
    for q in data['questions']:
        if q['id'] == qid:
            print(f"{q['id']} ({q['genre']}): {q['text']}")
            print(f"  options: {q['options']}")
            print()

# Check how many questions mention album in text
fixed = sum(1 for q in data['questions'] if 'альбом' in q['text'])
print(f"Всего с 'альбом': {fixed}")

# Check remaining fallback
fallback = sum(1 for q in data['questions'] if 'все эти песни' in q['text'])
print(f"Осталось fallback (без альбома): {fallback}")