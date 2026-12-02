#!/usr/bin/env python3
"""Debug: show all copies of specific remaining duplicate texts."""
import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'debug_remaining_out.txt'), 'w', encoding='utf-8')

lang = 'ru'
path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

qs = pack['questions']

for text_key in [
    'Какая группа записала альбом \u00abMadvillainy\u00bb?',
    'Trivium записали альбом Shogun?',
    'Pink Floyd записали альбом The Dark Side of the Moon?',
]:
    samples = [q for q in qs if q.get('text', '') == text_key]
    OUT.write(f"Found {len(samples)} copies of:\n  \"{text_key}\"\n")
    for s in samples:
        OUT.write(f"  {s['id']}: ci={s['correctIndex']} opts={s['options']}\n")
        OUT.write(f"    expl={s['explanation']}\n")
    OUT.write("\n")

OUT.close()
print('Done')