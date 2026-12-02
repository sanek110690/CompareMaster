import json

path = 'app/src/main/assets/questions-halloween-en.json'
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

for q in pack['questions']:
    if q['id'] == 'hw015':
        ci = q['correctIndex']
        opts = q['options']
        print(f'hw015 EN: ci={ci} correct="{opts[ci]}"')
        print(f'  text: {q["text"]}')
        print(f'  opts: {opts}')
        print(f'  expl: {q["explanation"]}')

path = 'app/src/main/assets/questions-halloween-ru.json'
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

for q in pack['questions']:
    if q['id'] == 'hw015':
        ci = q['correctIndex']
        opts = q['options']
        print(f'\nhw015 RU: ci={ci} correct="{opts[ci]}"')
        print(f'  text: {q["text"]}')
        print(f'  opts: {opts}')
        print(f'  expl: {q["explanation"]}')