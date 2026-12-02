#!/usr/bin/env python3
"""Fix the last remaining Cyrillic strings in EN music pack."""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_cyr_last.txt'), 'w', encoding='utf-8')

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Check exact char codes of remaining Cyrillic
for q in pack['questions']:
    for i, opt in enumerate(q.get('options', [])):
        if cyr.search(opt):
            OUT.write(f'{q["id"]}: opt[{i}] = {repr(opt)}\n')
            for c in opt:
                if ord(c) > 127 or c in ' \'\"':
                    OUT.write(f'  char: {repr(c)} = U+{ord(c):04X}\n')

OUT.write("\n--- Fixing ---\n")

# Fix them
fixed = 0
cyr_str = re.compile(r'[а-яёА-ЯЁ]')
for q in pack['questions']:
    for i, opt in enumerate(q.get('options', [])):
        if cyr.search(opt):
            old = opt
            # "Doherty и Barat" - Cyrillic 'и'
            if 'Doherty' in opt:
                cyr_i = cyr.search(opt)
                if cyr_i:
                    span = cyr_i.span()
                    # The Cyrillic 'и' (U+0438) should become 'and'
                    opt = opt[:span[0]] + 'and' + opt[span[1]:]
            # Зигги Стардаст / Ziggy Stardust
            elif 'Зигги' in opt or 'ардаст' in opt:
                opt = 'Ziggy Stardust'
            
            if opt != old:
                q['options'][i] = opt
                fixed += 1
                OUT.write(f'Fixed {q["id"]}: old={repr(old)} -> new={repr(opt)}\n')

if fixed > 0:
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, path)
    OUT.write(f'Saved with {fixed} fixes\n')

# Verify
with open(path, 'r', encoding='utf-8') as f:
    pack2 = json.load(f)

remaining_q = 0
remaining_opts = set()
for q in pack2['questions']:
    text = q.get('text', '')
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    for o in opts:
        if cyr.search(o):
            remaining_opts.add(o)
    if cyr.search(text) or cyr.search(expl) or any(cyr.search(o) for o in opts):
        remaining_q += 1

OUT.write(f'\nRemaining questions: {remaining_q}\n')
OUT.write(f'Remaining distinct options: {len(remaining_opts)}\n')
for o in remaining_opts:
    OUT.write(f'  {repr(o)}\n')

OUT.close()
print('Done')