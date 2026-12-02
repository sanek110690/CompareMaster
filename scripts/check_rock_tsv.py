import csv, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'rock_first_rows.txt'), 'w', encoding='utf-8')

# Check the TSV that likely generated the broken questions
for fname in ['rock_gen.tsv', 'all_music.tsv', 'rock_001-500.tsv']:
    path = os.path.join(BASE, 'scripts', 'music', fname)
    if not os.path.exists(path):
        continue
    
    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter='\t')
        fields = reader.fieldnames
        out.write(f'\n=== {fname} ===\n')
        out.write(f'Fields: {fields}\n')
        
        rows = list(reader)
        out.write(f'Total rows: {len(rows)}\n')
        
        # Find questions with instrument-like options
        for r in rows:
            opts_text = str(r.get('options_en', r.get('en_options', '')))
            if 'bass' in opts_text.lower() or 'drums' in opts_text.lower() or 'guitar' in opts_text.lower() or 'vocals' in opts_text.lower():
                if r.get('id', '').startswith('q05') or r.get('id', '').startswith('q06'):
                    out.write(f'\n  {r.get("id")}:\n')
                    for k, v in r.items():
                        out.write(f'    {k}: {v[:80] if v else "EMPTY"}\n')
                    break  # Just first one

out.close()
print('Done')