import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('app/src/music/assets/questions-en.json', 'r', encoding='utf-8') as f:
    pack = json.load(f)

cyr = re.compile(r'[а-яёА-ЯЁ]')
phrases = {}

for q in pack['questions']:
    for opt in q.get('options', []):
        if cyr.search(opt):
            phrases[opt.strip()] = phrases.get(opt.strip(), 0) + 1
    for fld in ('text','explanation'):
        v = q.get(fld, '')
        if cyr.search(v):
            phrases[v.strip()] = phrases.get(v.strip(), 0) + 1

# Sort by frequency desc
for p, c in sorted(phrases.items(), key=lambda x: -x[1]):
    has_en = bool(re.search(r'[a-zA-Z]', p))
    print(f"[{c:4d}] {'MIX' if has_en else 'RU '} {p}")