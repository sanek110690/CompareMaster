import json, re, sys, os

with open('app/src/music/assets/questions-en.json', 'r', encoding='utf-8') as f:
    pack = json.load(f)

cyr = re.compile(r'[а-яёА-ЯЁ]')
phrases = {}

for q in pack['questions']:
    for opt in q.get('options', []):
        if cyr.search(opt):
            s = opt.strip()
            phrases[s] = phrases.get(s, 0) + 1
    for fld in ('text','explanation'):
        v = q.get(fld, '')
        if cyr.search(v):
            s = v.strip()
            phrases[s] = phrases.get(s, 0) + 1

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'remaining_cyrillic.txt')
with open(out, 'w', encoding='utf-8') as f:
    for p, c in sorted(phrases.items(), key=lambda x: -x[1]):
        f.write(f"[{c:4d}] {p}\n")
print(f"Written {len(phrases)} unique strings to {out}")