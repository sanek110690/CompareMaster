import json, re, sys

sys.stdout.reconfigure(encoding='utf-8')

with open('app/src/music/assets/questions-en.json', 'r', encoding='utf-8') as f:
    pack = json.load(f)

cyr = re.compile(r'[а-яёА-ЯЁ]')
phrases = set()

for q in pack['questions']:
    for field in ('text', 'explanation'):
        v = q.get(field, '')
        if cyr.search(v):
            phrases.add(v.strip())
    for opt in q.get('options', []):
        if cyr.search(opt):
            phrases.add(opt.strip())

for p in sorted(phrases):
    print(p)