# -*- coding: utf-8 -*-
"""Одноразовый аудит фактов movies: язык полей, арность, длины, дубли.

Флаги:
  - кириллица в en-полях (title_en, director_en, blurp_en)
  - латиница в ru-полях допустима (цифры/бренды), но RU-буквы обязательны
  - blurp > 70 символов, арность != 10
Запуск: python scripts/movies/audit_lang.py
"""
import sys
import os
import re
import collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from facts_a import FACTS_A
from facts_b import FACTS_B
from facts_c import FACTS_C
from facts_d import FACTS_D
from facts_e import FACTS_E
from facts_f import FACTS_F
from facts_g import FACTS_G
from facts_tv import FACTS_TV
from facts_h import FACTS_H
from facts_i import FACTS_I
from facts_k import FACTS_K
from facts_j import FACTS_J

ALL = (("a", FACTS_A), ("b", FACTS_B), ("c", FACTS_C), ("d", FACTS_D),
       ("e", FACTS_E), ("f", FACTS_F), ("g", FACTS_G), ("tv", FACTS_TV),
       ("h", FACTS_H), ("i", FACTS_I), ("j", FACTS_J), ("k", FACTS_K))

CYR = re.compile(r"[а-яёА-ЯЁ]")
LAT = re.compile(r"[a-zA-Z]")

problems = 0
all_ids = []
all_titles = []

def flag(where, msg):
    global problems
    problems += 1
    print("%-8s %s" % (where, msg))

for tag, F in ALL:
    for f in F:
        fid, t_en, t_ru, d_en, d_ru, y, c, g, be, br = f
        where = "%s:%s" % (tag, fid)
        if len(f) != 10:
            flag(where, "ARITY %d" % len(f))
            continue
        all_ids.append(fid)
        all_titles.append(t_en)
        # title_en не должен содержать кириллицу (кавычки-ёлочки допустимы
        # только в ru-тайтле)
        for pos, val, name in ((1, t_en, "title_en"), (3, d_en, "dir_en"), (8, be, "blurb_en")):
            if CYR.search(str(val)):
                flag(where, "%s has CYRILLIC: %s" % (name, str(val)[:60]))
        # ru-тайтл обязан содержать кириллицу — кроме официальных названий
        LATIN_TITLES_OK = {"«Z»", "«1917»", "«CODA»"}
        if not CYR.search(str(t_ru)) and str(t_ru) not in LATIN_TITLES_OK:
            flag(where, "title_ru has NO CYRILLIC: %s" % str(t_ru)[:60])
        if len(str(be)) > 70:
            flag(where, "blurb_en %d chars" % len(str(be)))
        if len(str(br)) > 70:
            flag(where, "blurb_ru %d chars" % len(str(br)))
        if not (1880 <= int(y) <= 2026):
            flag(where, "year %s" % y)

dup_ids = [k for k, v in collections.Counter(all_ids).items() if v > 1]
# «Fargo»: фильм 1996 и сериал 2014 — разные произведения, тайтл сериала
# различён суффиксом (TV), так что дубликата be wellbeing больше нет
dup_titles = [k for k, v in collections.Counter(all_titles).items() if v > 1]
for k in dup_ids:
    flag("ALL", "dup id %s" % k)
for k in dup_titles:
    flag("ALL", "dup title %s" % k)

print("---")
print("total facts:", len(all_ids))
print("problems:", problems if problems else "NONE")
