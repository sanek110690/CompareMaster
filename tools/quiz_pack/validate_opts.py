#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack')
from quiz_data import tec_4, tec_5, tec_6
import collections

all_ok = True
for name, mod in [('tec_4', tec_4), ('tec_5', tec_5), ('tec_6', tec_6)]:
    for i, q in enumerate(mod.QUESTIONS):
        ru = q['ru']
        en = q['en']
        text_ru, opts_ru, idx_ru, expl_ru = ru
        text_en, opts_en, idx_en, expl_en = en
        if len(text_ru) > 200:
            print(f'{name}[{i}] text_ru len={len(text_ru)}')
            all_ok = False
        if len(expl_ru) > 300:
            print(f'{name}[{i}] expl_ru len={len(expl_ru)}')
            all_ok = False
        if len(expl_en) > 300:
            print(f'{name}[{i}] expl_en len={len(expl_en)}')
            all_ok = False
        for j, o in enumerate(opts_ru):
            if len(o) > 60:
                print(f'{name}[{i}] opts_ru[{j}] len={len(o)}: \"{o}\"')
                all_ok = False
        for j, o in enumerate(opts_en):
            if len(o) > 60:
                print(f'{name}[{i}] opts_en[{j}] len={len(o)}: \"{o}\"')
                all_ok = False
    print(f'{name}: checked {len(mod.QUESTIONS)} questions')

if all_ok:
    print('ALL OPTIONS WITHIN LIMITS')
else:
    print('SOME VIOLATIONS FOUND')
    sys.exit(1)
