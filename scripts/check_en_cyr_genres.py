import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'en_cyr_genres.txt'), 'w', encoding='utf-8')

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find Cyrillic in question texts
cyr_in_text = []
for q in pack['questions']:
    text = q.get('text', '')
    if cyr.search(text):
        cyr_in_text.append(q)

out.write(f'EN questions with Cyrillic in text: {len(cyr_in_text)}\n\n')

# Show distinct texts
seen = set()
for q in cyr_in_text:
    text = q.get('text', '')
    if text not in seen:
        seen.add(text)
        out.write(f'  "{text}"\n')

# Also check EN options for Cyrillic
cyr_in_opts = 0
for q in pack['questions']:
    for opt in q.get('options', []):
        if cyr.search(opt):
            cyr_in_opts += 1
            break

out.write(f'\nEN questions with Cyrillic in options: {cyr_in_opts}\n')

out.close()
print('Done')