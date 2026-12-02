import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'current_ru_pioneer.txt'), 'w', encoding='utf-8')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Check ALL questions for "пионер", "играет", and also check for duplicate texts
texts = Counter()
pioneer = []
plays = []

for q in pack['questions']:
    text = q.get('text', '')
    texts[text] += 1
    if 'пионер' in text.lower():
        pioneer.append(q)
    if 'играет' in text:
        plays.append(q)

OUT.write(f"Total questions: {len(pack['questions'])}\n")
OUT.write(f"Questions with 'пионер': {len(pioneer)}\n")
OUT.write(f"Questions with 'играет': {len(plays)}\n\n")

# Show duplicate texts
OUT.write(f"=== DUPLICATE TEXTS ({sum(1 for t,c in texts.items() if c > 1)}) ===\n")
for text, count in sorted(texts.items(), key=lambda x: -x[1]):
    if count > 1:
        OUT.write(f"  [{count}x] \"{text}\"\n")

# Show first few pioneer questions if any
if pioneer:
    OUT.write(f"\n=== PIONEER QUESTIONS ===\n")
    for q in pioneer[:5]:
        OUT.write(f"  {q['id']}: \"{q['text']}\" opts={q['options']}\n")

# Also check the EN file
path_en = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path_en, 'r', encoding='utf-8') as f:
    pack_en = json.load(f)

texts_en = Counter()
for q in pack_en['questions']:
    text = q.get('text', '')
    texts_en[text] += 1

OUT.write(f"\n=== EN DUPLICATE TEXTS ===\n")
for text, count in sorted(texts_en.items(), key=lambda x: -x[1]):
    if count > 1:
        OUT.write(f"  [{count}x] \"{text}\"\n")

OUT.close()
print('Done')