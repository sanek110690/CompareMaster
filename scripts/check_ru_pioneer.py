import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find all pioneer questions and print their exact text
found = 0
for q in pack['questions']:
    text = q.get('text', '')
    if 'пионером жанра' in text:
        found += 1
        if found <= 3:
            print(repr(text))

print(f'Total RU pioneer questions: {found}')