import json
d = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
qs = d['questions']

# Check distinct question starters
starters = {}
for q in qs:
    s = q['text'][:30]
    starters[s] = starters.get(s, 0) + 1

for s, c in sorted(starters.items(), key=lambda x: -x[1])[:40]:
    print(f'{c:5d}× {s}')