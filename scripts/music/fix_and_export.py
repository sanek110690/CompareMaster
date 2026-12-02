# -*- coding: utf-8 -*-
"""Фиксит экранированные кавычки в data_rock.py и экспортирует в TSV."""
import re
import sys
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(script_dir, "data_rock.py")
dst_path = os.path.join(script_dir, "data_rock_fixed.py")
tsv_path = os.path.join(script_dir, "rock_001-500.tsv")

# Читаем исходник
with open(src_path, "r", encoding="utf-8") as f:
    content = f.read()

# Заменяем \" (экранированная кавычка внутри строк) на одинарные кавычки-заменители
# Проблема: в Python "a\"b" это строка "a"b", но нам нужно "a'b"
# Фикс: all `\"` → `'` внутри строковых литералов
# Проще: заменить \" на ' во всём файле (коллизий нет — нет нужных \" вне списков)
fixed = content.replace('\\"', "'")

with open(dst_path, "w", encoding="utf-8") as f:
    f.write(fixed)

# Теперь импортируем исправленную версию
sys.path.insert(0, script_dir)

# Удаляем старый кеш data_rock
for key in list(sys.modules.keys()):
    if 'data_rock' in key:
        del sys.modules[key]

import importlib.util
spec = importlib.util.spec_from_file_location("data_rock_fixed", dst_path)
data_rock = importlib.util.module_from_spec(spec)
spec.loader.exec_module(data_rock)

# Экспорт
with open(tsv_path, "w", encoding="utf-8") as f:
    for q in data_rock.QUESTIONS:
        f.write("\t".join(str(v) for v in q) + "\n")

print(f"Exported {len(data_rock.QUESTIONS)} rock questions to {tsv_path}")