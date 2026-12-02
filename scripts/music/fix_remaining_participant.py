#!/usr/bin/env python3
"""Fix remaining 242 PARTICIPANT questions: add missing 'известен' verb."""
import re, csv, io, os, sys, json

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(SCRIPT_DIR)),
                          "app", "src", "music", "assets")

# Pattern: "Какой участник X своим стилем и звучанием?"
PART_RE = re.compile(r'^(Какой участник\s+.+?)\s+своим\s+стилем', re.UNICODE)

changed = 0
path = os.path.join(SCRIPT_DIR, "all_music.tsv")

rows = []
with open(path, encoding='utf-8', newline='') as f:
    reader = csv.reader(f, delimiter='\t')
    for row in reader:
        row = [r.strip() for r in row]
        if len(row) >= 15:
            ru = row[3]
            if 'участник' in ru and 'стилем' in ru:
                m = PART_RE.match(ru)
                if m:
                    band_part = m.group(1)
                    row[3] = f"{band_part} известен своим стилем и звучанием?"
                    changed += 1
                # Same for EN
                en = row[8]
                if 'member their style and sound' in en or 'member  their style' in en:
                    # "Which X member their style and sound?"
                    en_m = re.match(r'^Which\s+(.+?)\s+member\s+their\s+style', en)
                    if en_m:
                        band_en = en_m.group(1).strip()
                        row[8] = f"Which {band_en} member is known for their style and sound?"
        rows.append(row)

with open(path, 'w', encoding='utf-8', newline='\n') as f:
    writer = csv.writer(f, delimiter='\t', lineterminator='\n')
    writer.writerows(rows)

print(f"Fixed {changed} PARTICIPANT questions")

# Regenerate JSON
print("Regenerating JSON...")
sys.path.insert(0, SCRIPT_DIR)
import compile_questions
rows_data = compile_questions.compile_tsv(path)
compile_questions.write_packs(rows_data)
compile_questions.verify(rows_data)

# Spot check
with open(os.path.join(ASSETS_DIR, "questions-ru.json"), encoding='utf-8') as f:
    data = json.load(f)

remaining = [q for q in data['questions'] 
             if 'участник' in q['text'] and 'своим стилем' in q['text'] and 'известен' not in q['text']]
print(f"Still broken (no 'известен'): {len(remaining)}")

# Show first 3 fixed
shown = 0
for q in data['questions']:
    if 'участник' in q['text'] and shown < 3:
        print(f"  {q['id']}: {q['text']}")
        shown += 1