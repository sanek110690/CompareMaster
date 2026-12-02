import json, os, sys

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')

ru_path = os.path.join(base, 'app', 'src', 'music', 'assets', 'questions-ru.json')
en_path = os.path.join(base, 'app', 'src', 'music', 'assets', 'questions-en.json')

# Load RU
with open(ru_path, 'r', encoding='utf-8') as f:
    ru = json.load(f)
ru_by_id = {q['id']: q for q in ru['questions']}

# Load EN
with open(en_path, 'r', encoding='utf-8') as f:
    en = json.load(f)

# Sync difficulty: copy from RU to EN by ID
from collections import Counter
orig_diffs = Counter(q['difficulty'] for q in en['questions'])
changes = 0
for q in en['questions']:
    ru_q = ru_by_id.get(q['id'])
    if ru_q and q['difficulty'] != ru_q['difficulty']:
        changes += 1
        q['difficulty'] = ru_q['difficulty']

# Save EN
with open(en_path, 'w', encoding='utf-8') as f:
    json.dump(en, f, ensure_ascii=False, indent=2)

new_diffs = Counter(q['difficulty'] for q in en['questions'])
print(f'EN questions: {len(en["questions"])}')
print(f'Изменено difficulty: {changes}')
print(f'Было: {dict(sorted(orig_diffs.items()))}')
print(f'Стало: {dict(sorted(new_diffs.items()))}')

# Verify
from collections import Counter
mismatch = sum(1 for q in en['questions'] if q['difficulty'] != ru_by_id[q['id']]['difficulty'])
print(f'Расхождений RU/EN: {mismatch}')