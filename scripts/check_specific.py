import json, os

path = 'app/src/main/assets/questions-holiday-en.json'
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

targets = ['h040', 'h174', 'h247', 'h251']
for q in pack['questions']:
    if q['id'] in targets:
        ci = q['correctIndex']
        opts = q['options']
        print(f'{q["id"]}: ci={ci} correct="{opts[ci] if 0<=ci<len(opts) else "??"}"')
        print(f'  text: {q["text"]}')
        print(f'  opts: {opts}')
        print(f'  expl: {q["explanation"]}')
        print()