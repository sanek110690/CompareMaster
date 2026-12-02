# -*- coding: utf-8 -*-
"""Экспортирует QUESTIONS из data_rock.py в TSV."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import data_rock

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rock_001-500.tsv"), "w", encoding="utf-8") as f:
    for q in data_rock.QUESTIONS:
        f.write("\t".join(str(v) for v in q) + "\n")

print(f"Exported {len(data_rock.QUESTIONS)} rock questions")