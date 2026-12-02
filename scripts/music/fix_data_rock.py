# -*- coding: utf-8 -*-
"""Фиксит data_rock.py: заменяет \" в списках неверных ответов на " для корректного Python-синтаксиса.
Затем экспортирует в TSV."""
import re
import os
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(script_dir, "data_rock.py")
fixed_path = os.path.join(script_dir, "data_rock_fixed.py")
tsv_path = os.path.join(script_dir, "rock_001-500.tsv")

with open(src_path, "r", encoding="utf-8") as f:
    content = f.read()

# Заменяем \" на " (убираем экранирование кавычек)
content = content.replace('\\"', '"')

with open(fixed_path, "w", encoding="utf-8") as f:
    f.write(content)

# Пробуем импортировать
import importlib.util
spec = importlib.util.spec_from_file_location("data_rock_fixed", fixed_path)
data_rock = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(data_rock)
except SyntaxError as e:
    print(f"SYNTAX ERROR: {e}")
    # Покажем строку с ошибкой
    with open(fixed_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    lineno = int(str(e).split("line ")[1].split(")")[0]) if "line " in str(e) else 0
    if lineno:
        print(f"  Line {lineno}: {lines[lineno-1].rstrip()[:200]}")
    sys.exit(1)

# Экспорт в TSV
with open(tsv_path, "w", encoding="utf-8") as f:
    for q in data_rock.QUESTIONS:
        f.write("\t".join(str(v) for v in q) + "\n")

print(f"OK: {len(data_rock.QUESTIONS)} questions exported to {tsv_path}")