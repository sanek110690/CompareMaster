import json, os, sys

out = open('scripts/h160_check.txt', 'w', encoding='utf-8')
sys.stdout = out

path = 'app/src/main/assets/questions-holiday-en.json'
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

for q in pack['questions']:
    if q['id'] in ['h160', 'h063', 'h248', 'h288', 'h117', 'h152', 'h307', 'h308', 'h320', 'h324', 'h359', 'h366', 'h378']:
        ci = q['correctIndex']
        opts = q['options']
        expl = q['explanation']
        print(f'{q["id"]}: ci={ci} correct=\"{opts[ci] if 0<=ci<len(opts) else "??"}\"')
        print(f'  text: {q["text"][:70]}')
        print(f'  opts: {opts}')
        print(f'  expl: {expl}')
        print()