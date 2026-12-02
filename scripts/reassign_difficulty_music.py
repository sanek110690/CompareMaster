#!/usr/bin/env python3
"""
Reassign difficulty for ALL 6000 music questions based on question TYPE.

RU: uses pattern matching on ru text
EN: copies difficulty from the matching RU question (same ID)

The English file is user-crafted and won't match pattern-based classifiers.
"""

import json, os, re, sys
from collections import Counter

# ============================================================
# RUSSIAN CLASSIFIER (same as before)
# ============================================================
def classify_ru(text: str) -> str:
    t = text.strip()

    if re.match(r'^Кто имеет \d+ Грэмми\?', t):
        return 'reverse_grammy'
    if re.match(r'^В какой группе \d+ участников\?', t):
        return 'reverse_members'
    if t.startswith('О ком эта правда:'):
        return 'reverse_fact'
    if t.startswith('Кто исполняет песню'):
        return 'reverse_song'
    if t.startswith('Кто выпустил альбом'):
        return 'reverse_album'

    if re.match(r'^Сколько участников в', t) or re.match(r'^Сколько человек в составе', t):
        return 'members'
    if re.match(r'^Сколько (премий )?Грэмми', t):
        return 'grammy'
    if re.match(r'^Сколько лет было .* на момент смерти', t) or \
       re.match(r'^В каком возрасте умер', t) or \
       re.match(r'^Сколько лет было .* когда он(а)? умер', t):
        return 'death'
    if re.match(r'^В каком десятилетии (был популярен|прославился|.*достиг пика)', t):
        return 'decade'
    if re.match(r'^В каком году .* (добился успеха|стал известен|началась карьера)\?', t):
        return 'yearpeak'
    if re.match(r'^Какая песня (принадлежит|исполняется)', t) or \
       re.match(r'^Какую песню (исполняет|поёт)', t) or \
       re.match(r'^Какая из этих песен', t):
        return 'song'
    if re.match(r'^Какой альбом (выпустил|записал|принадлежит)', t):
        return 'album'
    if re.match(r'^Какой факт о', t) or \
       re.match(r'^Что из перечисленного (правда|верно) о', t) or \
       re.match(r'^Какой факт соответствует', t):
        return 'fact'
    return 'fact'


DIFFICULTY_MAP = {
    'members': 1,
    'decade': 1,
    'song': 1,
    'album': 2,
    'grammy': 2,
    'yearpeak': 2,
    'death': 2,
    'fact': 3,
    'reverse_fact': 4,
    'reverse_song': 4,
    'reverse_album': 4,
    'reverse_grammy': 3,
    'reverse_members': 1,
}


def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.stdout.reconfigure(encoding='utf-8')

    # 1. Classify RU
    ru_path = os.path.join(base, 'app', 'src', 'music', 'assets', 'questions-ru.json')
    with open(ru_path, 'r', encoding='utf-8') as f:
        ru_pack = json.load(f)

    ru_qs = ru_pack['questions']
    type_counts = Counter()
    for q in ru_qs:
        qtype = classify_ru(q['text'])
        new_diff = DIFFICULTY_MAP.get(qtype, 3)
        type_counts[qtype] += 1
        q['difficulty'] = new_diff

    # Save RU
    with open(ru_path, 'w', encoding='utf-8') as f:
        json.dump(ru_pack, f, ensure_ascii=False, indent=2)

    new_diffs = Counter(q['difficulty'] for q in ru_qs)

    print('=== RU ===')
    print(f'Типы: {dict(sorted(type_counts.items(), key=lambda x: -x[1]))}')
    print(f'Difficulty: {dict(sorted(new_diffs.items()))}')
    print()

    # 2. Copy difficulty from RU to EN (same IDs)
    en_path = os.path.join(base, 'app', 'src', 'music', 'assets', 'questions-en.json')
    with open(en_path, 'r', encoding='utf-8') as f:
        en_pack = json.load(f)

    ru_by_id = {q['id']: q for q in ru_qs}
    en_qs = en_pack['questions']
    changes = 0
    for q in en_qs:
        ru_q = ru_by_id.get(q['id'])
        if ru_q and q['difficulty'] != ru_q['difficulty']:
            changes += 1
            q['difficulty'] = ru_q['difficulty']

    # Save EN
    with open(en_path, 'w', encoding='utf-8') as f:
        json.dump(en_pack, f, ensure_ascii=False, indent=2)

    en_diffs = Counter(q['difficulty'] for q in en_qs)
    print('=== EN ===')
    print(f'Difficulty: {dict(sorted(en_diffs.items()))}')
    print(f'Изменено: {changes}')

    # 3. Verify alignment
    misaligned = 0
    for q in en_qs:
        ru_q = ru_by_id.get(q['id'])
        if ru_q and q['difficulty'] != ru_q['difficulty']:
            misaligned += 1
    print(f'\nРасхождений RU/EN: {misaligned}')


if __name__ == '__main__':
    main()