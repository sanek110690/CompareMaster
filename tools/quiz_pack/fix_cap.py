#!/usr/bin/env python
# -*- coding: utf-8 -*-
base = r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack\quiz_data'

with open(f'{base}\\tec_4.py', 'r', encoding='utf-8') as f:
    t4 = f.read()

# Fix CAP theorem option: too long (82 chars), trim to <=60
old = 'В распределённой системе — консистентность, доступность, устойчивость к разделению'
new = 'Консистентность, доступность, устойчивость к разделению'
t4 = t4.replace(old, new)

with open(f'{base}\\tec_4.py', 'w', encoding='utf-8') as f:
    f.write(t4)

# Re-validate
import sys
sys.path.insert(0, f'{base}\\..')
from quiz_data import tec_4

for i, q in enumerate(tec_4.QUESTIONS):
    ru = q['ru']
    opts_ru = ru[1]
    for j, o in enumerate(opts_ru):
        if len(o) > 60:
            print(f'tec_4[{i}] opt[{j}] len={len(o)}: {o}')

print('tec_4 CAP option fixed & validated')
