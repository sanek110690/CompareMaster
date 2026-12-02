import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find DISTINCT option strings with Cyrillic
cyr_opts = Counter()

for q in pack['questions']:
    for opt in q.get('options', []):
        if cyr.search(opt):
            cyr_opts[opt] += 1

print(f"Distinct Cyrillic option strings: {len(cyr_opts)}")

# Show them sorted by frequency
for opt, count in sorted(cyr_opts.items(), key=lambda x: -x[1]):
    print(f'  [{count:4d}x] "{opt}"')