import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'remaining_cyr.txt'), 'w', encoding='utf-8')

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Check which fields have Cyrillic
text_count = 0
opt_count = 0
expl_count = 0
cyr_chars = Counter()

for q in pack['questions']:
    text = q.get('text', '')
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    
    if cyr.search(text):
        text_count += 1
        for c in text:
            if c in 'абвгдеёжзийклмнопрстуфхцчшщъыьэюяАБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ':
                cyr_chars[c] += 1
    
    if cyr.search(expl):
        expl_count += 1
        # Sample remaining explanation Cyrillic words
        # Find Cyrillic-containing words
        words = expl.split()
        cyr_words = [w for w in words if cyr.search(w)]
        
    for opt in opts:
        if cyr.search(opt):
            opt_count += 1

OUT.write(f"Remaining Cyrillic in text: {text_count}\n")
OUT.write(f"Remaining Cyrillic in options: {opt_count}\n")
OUT.write(f"Remaining Cyrillic in explanations: {expl_count}\n\n")

# Show first 30 questions with Cyrillic in text
shown = 0
for q in pack['questions']:
    text = q.get('text', '')
    if cyr.search(text):
        OUT.write(f'{q["id"]}: \"{text[:120]}\"\n')
        shown += 1
        if shown >= 30:
            break

# Show first 20 questions with Cyrillic in explanations
OUT.write(f'\n--- Explanations with Cyrillic (first 20) ---\n')
shown = 0
for q in pack['questions']:
    expl = q.get('explanation', '')
    if cyr.search(expl):
        OUT.write(f'{q["id"]}: \"{expl[:150]}\"\n')
        shown += 1
        if shown >= 20:
            break

OUT.close()
print(f'Remaining: {text_count} text, {opt_count} options, {expl_count} explanations')