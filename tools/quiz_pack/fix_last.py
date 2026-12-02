#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys

# tec_4 fix
p4 = r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack\quiz_data\tec_4.py'
with open(p4, 'r', encoding='utf-8') as f:
    t = f.read()
t = t.replace(
    '"Consistency, availability, partition tolerance in a distributed system"',
    '"Consistency, availability, partition tolerance (distributed sys.)"'
)
with open(p4, 'w', encoding='utf-8') as f:
    f.write(t)
print('tec_4 done')

# tec_6 fix
p6 = r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack\quiz_data\tec_6.py'
with open(p6, 'r', encoding='utf-8') as f:
    t = f.read()
t = t.replace(
    '"The LLM finds facts in a database and answers grounded in them"',
    '"The LLM retrieves facts from a DB and answers based on them"'
)
with open(p6, 'w', encoding='utf-8') as f:
    f.write(t)
print('tec_6 done')

# Re-validate
sys.path.insert(0, r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack')
from quiz_data import tec_4, tec_5, tec_6
all_ok = True
for name, mod in [('tec_4', tec_4), ('tec_5', tec_5), ('tec_6', tec_6)]:
    for i, q in enumerate(mod.QUESTIONS):
        ru = q['ru']
        en = q['en']
        opts_ru = ru[1]
        opts_en = en[1]
        for j, o in enumerate(opts_ru):
            if len(o) > 60:
                print(f'{name}[{i}] ru opt[{j}] len={len(o)}: {o}')
                all_ok = False
        for j, o in enumerate(opts_en):
            if len(o) > 60:
                print(f'{name}[{i}] en opt[{j}] len={len(o)}: {o}')
                all_ok = False
if all_ok:
    print('ALL OPTIONS WITHIN LIMITS [60]')
else:
    print('STILL VIOLATIONS')
    sys.exit(1)
