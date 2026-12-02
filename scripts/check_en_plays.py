import json, os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'en_plays_samples.txt'), 'w', encoding='utf-8')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find "plays" questions
plays_texts = Counter()
for q in pack['questions']:
    text = q.get('text', '')
    if 'plays' in text.lower():
        plays_texts[text] += 1

OUT.write(f'Total "plays" questions: {sum(plays_texts.values())}\n')
OUT.write(f'Distinct texts: {len(plays_texts)}\n\n')
for text, count in sorted(plays_texts.items(), key=lambda x: -x[1])[:15]:
    OUT.write(f'  [{count:3d}x] "{text}"\n')

# Also check for any remaining "pioneered"
pioneer_count = 0
for q in pack['questions']:
    if 'pioneered' in q.get('text', '').lower():
        pioneer_count += 1

OUT.write(f'\nRemaining "pioneered" texts: {pioneer_count}\n')
OUT.close()
print('Done')