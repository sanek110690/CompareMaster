import json

path = 'app/src/main/assets/questions-holiday-ru.json'
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

for q in pack['questions']:
    if q['id'] in ['h247', 'h251']:
        ci = q['correctIndex']
        opts = q['options']
        print(f'{q["id"]}: ci={ci} correct="{opts[ci]}"')
        print(f'  text: {q["text"]}')
        print(f'  opts: {opts}')
        print()