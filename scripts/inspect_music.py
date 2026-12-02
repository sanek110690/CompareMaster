import json

ru = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
en = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))

print(f'RU questions: {len(ru["questions"])}')
print(f'EN questions: {len(en["questions"])}')

# Check for questions without 'id'
print('\n--- EN questions WITHOUT id ---')
for i, q in enumerate(en['questions']):
    if 'id' not in q:
        print(f'  index {i}: keys={list(q.keys())}')
        print(f'    text={q.get("text","?")[:70]}')

print('\n--- RU questions WITHOUT id ---')
for i, q in enumerate(ru['questions']):
    if 'id' not in q:
        print(f'  index {i}: keys={list(q.keys())}')

# Compare ID sequences
ru_ids = [q.get('id') for q in ru['questions']]
en_ids = [q.get('id') for q in en['questions']]
print(f'\nRU first 5 ids: {ru_ids[:5]}')
print(f'EN first 5 ids: {en_ids[:5]}')
print(f'RU last 5 ids: {ru_ids[-5:]}')
print(f'EN last 5 ids: {en_ids[-5:]}')

# Find which IDs are missing in EN vs RU
ru_set = set(x for x in ru_ids if x)
en_set = set(x for x in en_ids if x)
missing_in_en = sorted(ru_set - en_set)
extra_in_en = sorted(en_set - ru_set)
print(f'\nMissing in EN ({len(missing_in_en)}): {missing_in_en[:20]}')
print(f'Extra in EN ({len(extra_in_en)}): {extra_in_en[:20]}')

# Check 'genre' presence — user's manual questions have genre, auto ones may not
print('\n--- Questions WITHOUT genre ---')
ru_no_genre = [q.get('id','?') for q in ru['questions'] if 'genre' not in q]
en_no_genre = [q.get('id','?') for q in en['questions'] if 'genre' not in q]
print(f'RU without genre: {len(ru_no_genre)}  (first: {ru_no_genre[:5]})')
print(f'EN without genre: {len(en_no_genre)}  (first: {en_no_genre[:5]})')

# Check for Cyrillic in EN
import re
cyr = re.compile('[\u0400-\u04FF]')
en_cyr = [q.get('id','?') for q in en['questions'] if cyr.search(q.get('text','') + ' '.join(q.get('options',[])))]
print(f'\nEN with Cyrillic: {len(en_cyr)} (first: {en_cyr[:5]})')