import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'ru_plays_samples.txt'), 'w', encoding='utf-8')
from collections import Counter

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find "играет" questions
plays_texts = Counter()
for q in pack['questions']:
    text = q.get('text', '')
    if 'играет' in text:
        plays_texts[text] += 1

OUT.write(f'Total "играет" questions: {sum(plays_texts.values())}\n')
OUT.write(f'Distinct texts: {len(plays_texts)}\n\n')
for text, count in sorted(plays_texts.items(), key=lambda x: -x[1])[:10]:
    OUT.write(f'  [{count:3d}x] "{text}"\n')

OUT.close()
print('Done')