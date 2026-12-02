import json, re, io, sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

with open('app/src/music/assets/questions-en.json', 'r', encoding='utf-8') as f:
    pack = json.load(f)

cyr = re.compile(r'[а-яёА-ЯЁ]+')

text_words = Counter()
opt_words = Counter()

for q in pack['questions']:
    for w in cyr.findall(str(q.get('text', ''))):
        text_words[w.lower()] += 1
    for w in cyr.findall(str(q.get('explanation', ''))):
        text_words[w.lower()] += 1
    for opt in q.get('options', []):
        for w in cyr.findall(str(opt)):
            opt_words[w.lower()] += 1

# Find 10+ char Russian words/phrases in options (likely full names)
long_options = Counter()
for q in pack['questions']:
    for opt in q.get('options', []):
        m = cyr.search(opt)
        if m and len(opt) >= 6:
            long_options[opt.strip()] += 1

print("=== Most common Cyrillic words in text ===")
for w, c in text_words.most_common(50):
    print(f"  {w}: {c}")

print("\n=== Most common Cyrillic words in options ===")
for w, c in opt_words.most_common(50):
    print(f"  {w}: {c}")

print("\n=== Full phrases in options (6+ chars, Cyrillic) ===")
for p, c in long_options.most_common(80):
    print(f"  '{p}': {c}")