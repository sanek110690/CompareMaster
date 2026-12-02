#!/usr/bin/env python3
"""Fix remaining Cyrillic in EN questions: mixed-script genres + transliterated names.

The generator wrote some names in phonetic Cyrillic transcription instead of
the original English names. Fix them.
"""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_en_cyrillic_v2_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

# === PART 1: Mixed-script genre fixes (Latin + Cyrillic) ===
# These are partial matches: 'electronicника' (Latin 'electronic' + Cyrillic 'ника')
MIXED_GENRE_MAP = {
    'electronicника': 'electronic',
    'metalкор': 'metalcore',
    'латинjazz': 'Latin jazz',
    'jazz-фьюжн': 'jazz fusion',
    'пост-bop': 'post-bop',
    'холодный wave': 'cold wave',
    'электро-поп': 'electro-pop',
}
MIXED_GENRE_RE = re.compile('|'.join(re.escape(k) for k in MIXED_GENRE_MAP.keys()))

# === PART 2: Full Cyrillic words that appear in EN (transliterated names) ===
# These are names the generator wrote in Russian phonetic transliteration
# Used for first/last name matching
TRANSLIT_MAP = {
    'арти': 'Artie',
    'бад': 'Bud',
    'бенни': 'Benny',
    'кетиль': 'Ketil',
    'стейси': 'Stacey',
    'гленн': 'Glenn',
    'арильд': 'Arild',
    'тигран': 'Tigran',
    'рональд': 'Ronald',
    'шеннон': 'Shannon',
    'крис': 'Chris',
    'бугге': 'Bugge',
    'декстер': 'Dexter',
    'кенни': 'Kenny',
    'шоу': 'Shaw',
    'пауэлл': 'Powell',
    'джошуа': 'Joshua',
    'гудмен': 'Goodman',
    'миллер': 'Miller',
    'мадлен': 'Madeleine',
    'мелоди': 'Melody',
    'эния': 'Enya',
    'гораций': 'Horace',
    'бьёрнстад': 'Bjørnstad',
    'редман': 'Redman',
    'кент': 'Kent',
    'андерсен': 'Andersen',
    'джексон': 'Jackson',
    'поттер': 'Potter',
    'жилберту': 'Gilberto',
    'весселтофт': 'Wesseltoft',
    'гарретт': 'Garrett',
    'гардо': 'Gardo',
    'гордон': 'Gordon',
    'амасян': 'Amasyan',
    'силвер': 'Silver',
    'пейру': 'Peiru',
    'латин': 'Latin',
}

# Sort by length desc for proper matching
translit_items = sorted(TRANSLIT_MAP.items(), key=lambda x: -len(x[0]))
TRANSLIT_RE = re.compile('|'.join(re.escape(k) for k, _ in translit_items))
translit_lookup = dict(translit_items)

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

qs = pack['questions']

fixes = {"text": 0, "expl": 0, "opt": 0}

def fix_field(text):
    """Apply both mixed-genre and translit fixes."""
    new = MIXED_GENRE_RE.sub(lambda m: MIXED_GENRE_MAP[m.group(0)], text)
    new = TRANSLIT_RE.sub(lambda m: translit_lookup[m.group(0)], new)
    return new

for q in qs:
    text = q.get('text', '')
    if cyr.search(text):
        new_text = fix_field(text)
        if new_text != text:
            q['text'] = new_text
            fixes['text'] += 1

    expl = q.get('explanation', '')
    if cyr.search(expl):
        new_expl = fix_field(expl)
        if new_expl != expl:
            q['explanation'] = new_expl
            fixes['expl'] += 1

    for i, opt in enumerate(q.get('options', [])):
        if cyr.search(opt):
            new_opt = fix_field(opt)
            if new_opt != opt:
                q['options'][i] = new_opt
                fixes['opt'] += 1

log(f"Fixes: text={fixes['text']}, options={fixes['opt']}, explanations={fixes['expl']}")

# Verify remaining
remaining = 0
for q in qs:
    text = q.get('text', '')
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    if cyr.search(text) or cyr.search(expl) or any(cyr.search(o) for o in opts):
        remaining += 1
        if remaining <= 15:
            log(f'  Still has Cyrillic: {q["id"]} text="{text[:80]}" opts={opts[:3]}')

log(f"\nQuestions with remaining Cyrillic: {remaining}")

if fixes['text'] + fixes['expl'] + fixes['opt'] > 0:
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, path)
    log('Saved!')

OUT.close()
print(f'Done - text={fixes["text"]}, options={fixes["opt"]}, remaining={remaining}')