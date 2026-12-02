import csv, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'rock_tsv_broken.txt'), 'w', encoding='utf-8')

# The question IDs that are broken: q0522 to roughly q0994
# Extract from the file without assuming header
path = os.path.join(BASE, 'scripts', 'music', 'rock_gen.tsv')
with open(path, 'r', encoding='utf-8') as f:
    reader = csv.reader(f, delimiter='\t')
    rows = list(reader)

out.write(f'Total rows: {len(rows)}\n')
out.write(f'First row columns: {len(rows[0])}\n')
out.write(f'First row: {rows[0]}\n\n')

# Find rows with "стилем" or "style" 
for r in rows:
    # Column 3 = RU question (index 3)
    if len(r) < 10:
        continue
    ru_q = r[3] if len(r) > 3 else ''
    en_q = r[8] if len(r) > 8 else ''
    
    if 'стилем' in ru_q or 'style' in en_q.lower():
        ru_opts = r[4:8] if len(r) > 8 else []
        en_opts = r[9:13] if len(r) > 13 else []
        out.write(f'ID: {r[0]} | Genre: {r[1]} | Diff: {r[2]}\n')
        out.write(f'  RU: "{ru_q}"\n')
        out.write(f'  RU opts: {ru_opts}\n')
        out.write(f'  EN: "{en_q}"\n')
        out.write(f'  EN opts: {en_opts}\n')
        out.write(f'  RU expl: {r[13][:80] if len(r) > 13 else "N/A"}\n')
        out.write(f'  EN expl: {r[14][:80] if len(r) > 14 else "N/A"}\n\n')

out.close()
print('Done')