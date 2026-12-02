#!/usr/bin/env python3
"""Fix the last 2 remaining Cyrillic strings in EN music pack."""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Check exact bytes of these two strings
cyr = re.compile(r'[а-яёА-ЯЁ]')

for q in pack['questions']:
    for i, opt in enumerate(q.get('options', [])):
        if cyr.search(opt):
            print(f'{q["id"]}: opt[{i}] = {repr(opt)}')
            print(f'  hex: {" ".join(hex(ord(c)) for c in opt)}')

print("---")

# Fix them
fixed = 0
for q in pack['questions']:
    for i, opt in enumerate(q.get('options', [])):
        if 'и ' in opt and 'Doherty' in opt:
            q['options'][i] = opt.replace('и ', 'and ')
            fixed += 1
            print(f'Fixed {q["id"]}: {opt} -> {q["options"][i]}')
        # Зигги with any Cyrillic
        if 'Зигги' in opt or 'ардаст' in opt:
            if cyr.search(opt):
                q['options'][i] = 'Ziggy Stardust'
                fixed += 1
                print(f'Fixed {q["id"]}: {opt} -> {q["options"][i]}')

if fixed > 0:
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, path)
    print(f'Saved with {fixed} fixes')

# Verify
with open(path, 'r', encoding='utf-8') as f:
    pack2 = json.load(f)

remaining = 0
for q in pack2['questions']:
    text = q.get('text', '')
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    if cyr.search(text) or cyr.search(expl) or any(cyr.search(o) for o in opts):
        remaining += 1

print(f'Remaining: {remaining}')