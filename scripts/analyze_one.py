import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

targets = {
    'halloween': ['hw001', 'hw005', 'hw008', 'hw009'],
    'space_week': ['sp002', 'sp004', 'sp007', 'sp013'],
    'valentines': ['vl005', 'vl006', 'vl008', 'vl009'],
    'womens_day': ['wd001', 'wd003', 'wd005'],
    'victory_day': ['vd001', 'vd002', 'vd004'],
}

for event, ids in targets.items():
    for lang in ['en', 'ru']:
        path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-{event}-{lang}.json')
        if not os.path.exists(path):
            continue
        with open(path, 'r', encoding='utf-8') as f:
            pack = json.load(f)
        
        for q in pack['questions']:
            if q['id'] in ids:
                ci = q['correctIndex']
                opts = q['options']
                correct = opts[ci] if 0 <= ci < len(opts) else '??'
                print(f'{event}-{lang} {q["id"]}: ci={ci} correct="{correct}"')
                print(f'  text: {q["text"][:80]}')
                print(f'  opts: {opts}')
                print(f'  expl: {q["explanation"][:100]}')
                print()