import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'mismatch_details.txt'), 'w', encoding='utf-8')

def log(msg):
    OUT.write(msg + '\n')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-holiday-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    log(f'\n=== {lang.upper()} ===')
    for q in pack['questions']:
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        expl = q.get('explanation', '')
        text = q.get('text', '')
        
        if 0 <= ci < len(opts):
            correct = opts[ci]
            for i, o in enumerate(opts):
                if i != ci and len(str(o)) > 3 and str(o) in expl:
                    log(f'\n{q["id"]}:')
                    log(f'  text: {text}')
                    log(f'  ci={ci} correct="{correct}"')
                    log(f'  opts: {opts}')
                    log(f'  expl mentions wrong: "{o}" at idx {i}')
                    log(f'  expl: {expl}')
                    break

OUT.close()
print('Done - see scripts/mismatch_details.txt')