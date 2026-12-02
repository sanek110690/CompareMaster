import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'remaining_v3.txt'), 'w', encoding='utf-8')

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find DISTINCT option strings with Cyrillic
cyr_opts = Counter()
cyr_qs = []

for q in pack['questions']:
    text = q.get('text', '')
    has_cyr = False
    for opt in q.get('options', []):
        if cyr.search(opt):
            cyr_opts[opt] += 1
            has_cyr = True
    if has_cyr:
        cyr_qs.append((q['id'], text[:80], q.get('options', [])))

OUT.write(f"Distinct Cyrillic option strings: {len(cyr_opts)}\n\n")

for opt, count in sorted(cyr_opts.items(), key=lambda x: -x[1]):
    OUT.write(f'  [{count:4d}x] "{opt}"\n')

OUT.write(f"\n\n=== Questions ({len(cyr_qs)}) ===\n")
for qid, text, opts in cyr_qs[:30]:
    OUT.write(f'  {qid}: "{text}"\n')
    for opt in opts:
        if cyr.search(opt):
            OUT.write(f'    OPT: {opt}\n')

OUT.close()
print(f'Distinct Cyrillic options: {len(cyr_opts)}')