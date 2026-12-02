import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'cyr_variants.txt'), 'w', encoding='utf-8')

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Find ALL distinct Cyrillic substrings in texts
cyr_phrases = Counter()
cyr_words_set = set()

for q in pack['questions']:
    text = q.get('text', '')
    if cyr.search(text):
        # Extract Cyrillic/Latin mixed words
        words = text.split()
        for w in words:
            if cyr.search(w):
                cyr_words_set.add(w)
                # Normalize to lower for counting
                cyr_phrases[w.lower()] += 1

OUT.write(f"Distinct Cyrillic-containing words: {len(cyr_words_set)}\n\n")

# Show frequency
for w, count in sorted(cyr_phrases.items(), key=lambda x: -x[1]):
    # Also show hex representation
    hex_repr = ' '.join(f'U+{ord(c):04X}' for c in w if ord(c) > 127 or c in 'metalcor')
    OUT.write(f'  [{count:4d}x] {w}  ({hex_repr})\n')

OUT.close()
print('Done')