import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'h064_check.txt'), 'w', encoding='utf-8')

# Check backup if exists
baks = [
    'app/src/main/assets/questions-holiday-en.json.bak',
    'app/src/main/assets/questions-holiday-ru.json.bak',
]

for bak_path in baks:
    full = os.path.join(BASE, bak_path)
    if os.path.exists(full):
        with open(full, 'r', encoding='utf-8') as f:
            pack = json.load(f)
        for q in pack['questions']:
            if q['id'] in ['h064', 'h417', 'h421', 'h433']:
                ci = q['correctIndex']
                opts = q['options']
                correct = opts[ci] if 0 <= ci < len(opts) else '??'
                out.write(f'BACKUP {bak_path} {q["id"]}: ci={ci} correct="{correct}"\n')
                out.write(f'  text: {q["text"]}\n')
                out.write(f'  opts: {opts}\n')
                out.write(f'  expl: {q["explanation"]}\n\n')

# Also check: show ALL questions where "London"/"Лондон" is in options but is NOT the correct answer
for lang, fname in [('EN', 'questions-holiday-en.json'), ('RU', 'questions-holiday-ru.json')]:
    path = os.path.join(BASE, 'app', 'src', 'main', 'assets', fname)
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    for q in pack['questions']:
        opts = q.get('options', [])
        ci = q.get('correctIndex', -1)
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        
        for i, opt in enumerate(opts):
            if ('london' in str(opt).lower() or 'лондон' in str(opt).lower()) and i == ci:
                out.write(f'{lang} {q["id"]}: London IS correct (ci={ci})\n')
                out.write(f'  text: {q["text"]}\n\n')
            elif ('london' in str(opt).lower() or 'лондон' in str(opt).lower()) and i != ci:
                out.write(f'{lang} {q["id"]}: London IS a DISTRACTOR at idx {i} (correct={correct} ci={ci})\n')
                out.write(f'  text: {q["text"]}\n')
                out.write(f'  opts: {opts}\n')
                out.write(f'  expl: {q["explanation"]}\n\n')

out.close()
print('Done - see scripts/h064_check.txt')