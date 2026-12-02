#!/usr/bin/env python3
"""Merge RU and EN packs into one bilingual pack."""
import json, os, re, random
from collections import Counter

random.seed(20261128)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json'), 'r', encoding='utf-8') as f:
    ru = json.load(f)['questions']
with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json'), 'r', encoding='utf-8') as f:
    en = json.load(f)['questions']

# Both files have been through 3 passes of generation
# We'll merge them by creating a bilingual pack

# The old pack structure: we can't just merge because RU and EN have different IDs
# Better: create a new pack where each question has ru+en pairs

# Strategy: take ALL unique questions from both, create paired version
# For now: just write one file with bilingual content

# Actually simplest: keep JSON format as-is (ru and en separate),
# but ensure they have the same questions.
# Let's find which texts exist in both and fill gaps.

ru_texts = {q.get('text','') for q in ru}
en_texts = {q.get('text','') for q in en}

# Find common patterns: if RU has a text and EN doesn't,
# translate by extracting the artist name and using a generic template
# For now: just pad both to 6000 with the same generated questions

# Let's create a shared pool of question templates (artist name + type)
# that we can fill both languages from

TARGET = 6000

# For now: take what exists and extend to 6000
for lang, qs in [('ru', ru), ('en', en)]:
    current = len(qs)
    print(f"{lang}: {current}")
    needed = TARGET - current
    if needed > 0:
        print(f"  Need {needed} more")

# Since RU is already >6000 and EN is ~5000,
# let's just clean RU back to 6000 and use its texts as source,
# then generate EN from scratch matching those texts

# Actually simplest: Let's make a fresh start.
# Build a shared list of (ru_text, en_text) from BOTH files,
# removing any duplicate texts

print(f"\nRU unique texts: {len(ru_texts)}")
print(f"EN unique texts: {len(en_texts)}")
print(f"Overlap: {len(ru_texts & en_texts)}")