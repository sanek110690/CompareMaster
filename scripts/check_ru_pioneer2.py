import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'ru_pioneer_samples.txt'), 'w', encoding='utf-8')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find all pioneer questions and print their exact text with repr
found = 0
for q in pack['questions']:
    text = q.get('text', '')
    if 'пионер' in text.lower():
        found += 1
        if found <= 5:
            OUT.write(f'{q["id"]}: {repr(text)}\n')

OUT.write(f'\nTotal RU pioneer questions: {found}\n')
OUT.close()
print('Done')