#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys
base = r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack\quiz_data'

# tec_4 fixes
with open(f'{base}\\tec_4.py', 'r', encoding='utf-8') as f:
    t4 = f.read()

# [58] en opt[0] "In a distributed system — consistency, availability, partition tolerance" -> shorten
t4 = t4.replace(
    '"In a distributed system — consistency, availability, partition tolerance"',
    '"Consistency, availability, partition tolerance in a distributed system"'
)

# [72] ru opt[0] "Системы с экспоненциальной чувствительностью к начальным условиям" -> shorten
t4 = t4.replace(
    '"Системы с экспоненциальной чувствительностью к начальным условиям"',
    '"Чувствительность к начальным условиям — экспоненциальна"'
)

with open(f'{base}\\tec_4.py', 'w', encoding='utf-8') as f:
    f.write(t4)
print('tec_4 fixed')

# tec_5 fixes
with open(f'{base}\\tec_5.py', 'r', encoding='utf-8') as f:
    t5 = f.read()

# [57] ru opt[0] "Проблема: можно ли быстро проверять = можно ли быстро решать?" -> shorten
t5 = t5.replace(
    '"Проблема: можно ли быстро проверять = можно ли быстро решать?"',
    '"Можно ли быстро проверять = можно ли быстро решать?"'
)

# [59] en opt[0] "Managing infrastructure via Git as the single source of truth" -> shorten
t5 = t5.replace(
    '"Managing infrastructure via Git as the single source of truth"',
    '"Managing infrastructure via Git as the single source of truth (declarative)"'
)
# Hmm that's longer. Let me do:
t5 = t5.replace(
    '"Managing infrastructure via Git as the single source of truth (declarative)"',
    '"Managing infra via Git as the single source of truth"'
)

# [62] ru opt[0] "Источник питания на радиоактивном распаде — десятилетия работы" -> shorten
t5 = t5.replace(
    '"Источник питания на радиоактивном распаде — десятилетия работы"',
    '"Питание от радиоактивного распада — десятилетия работы"'
)

with open(f'{base}\\tec_5.py', 'w', encoding='utf-8') as f:
    f.write(t5)
print('tec_5 fixed')

# tec_6 fixes
with open(f'{base}\\tec_6.py', 'r', encoding='utf-8') as f:
    t6 = f.read()

# [39] en opt[0] "A description of the database structure: tables, columns, types" -> shorten
t6 = t6.replace(
    '"A description of the database structure: tables, columns, types"',
    '"Database structure description: tables, columns, types"'
)

# [57] en opt[0] "The LLM looks up facts in a database and answers based on them" -> shorten
t6 = t6.replace(
    '"The LLM looks up facts in a database and answers based on them"',
    '"The LLM finds facts in a database and answers grounded in them"'
)

# [63] ru opt[0] "Дообучение LLM через маленькие вставки — без полного пересчёта" -> shorten
t6 = t6.replace(
    '"Дообучение LLM через маленькие вставки — без полного пересчёта"',
    '"Дообучение LLM через маленькие вставки — без пересчёта всего"'
)

with open(f'{base}\\tec_6.py', 'w', encoding='utf-8') as f:
    f.write(t6)
print('tec_6 fixed')

# Re-validate
sys.path.insert(0, base + '\\..')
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
                print(f'{name}[{i}] opts_ru[{j}] len={len(o)}: \"{o}\"')
                all_ok = False
        for j, o in enumerate(opts_en):
            if len(o) > 60:
                print(f'{name}[{i}] opts_en[{j}] len={len(o)}: \"{o}\"')
                all_ok = False
if all_ok:
    print('ALL OPTIONS WITHIN LIMITS')
else:
    print('STILL VIOLATIONS')
