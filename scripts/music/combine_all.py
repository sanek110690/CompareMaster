# -*- coding: utf-8 -*-
"""Склеивает все TSV в один файл, отсортированный по qnum."""
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
tsv_files = [
    "rock_001-500.tsv",
    "rock_gen.tsv",
    "metal_gen.tsv",
    "pop_gen.tsv",
    "hiphop_gen.tsv",
    "electronic_gen.tsv",
    "jazz_gen.tsv",
]

all_rows = []
for fname in tsv_files:
    path = os.path.join(script_dir, fname)
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split("\t")
            if len(parts) < 2:
                continue
            qnum = int(parts[0])
            all_rows.append((qnum, line))

all_rows.sort(key=lambda x: x[0])

out_path = os.path.join(script_dir, "all_music.tsv")
with open(out_path, "w", encoding="utf-8") as f:
    for _, line in all_rows:
        f.write(line + "\n")

print(f"Combined {len(all_rows)} rows into {out_path}")
print(f"Qnum range: {all_rows[0][0]} - {all_rows[-1][0]}")

# Check for gaps
qnums = [r[0] for r in all_rows]
for i in range(len(qnums) - 1):
    if qnums[i+1] - qnums[i] != 1:
        print(f"  Gap: {qnums[i]} -> {qnums[i+1]}")

# Check genres
from collections import Counter
genres = Counter()
for _, line in all_rows:
    genre = line.split("\t")[1]
    genres[genre] += 1
print(f"Genres: {dict(genres)}")