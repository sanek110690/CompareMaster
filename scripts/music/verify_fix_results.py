#!/usr/bin/env python3
import json, sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

ru_path = 'app/src/music/assets/questions-ru.json'
en_path = 'app/src/music/assets/questions-en.json'

with open(ru_path, encoding='utf-8') as f:
    ru_data = json.load(f)

with open(en_path, encoding='utf-8') as f:
    en_data = json.load(f)

# Check remaining broken patterns
print("=== Remaining broken patterns ===")
remaining = 0
for q in ru_data['questions']:
    t = q['text']
    if 'Сколько альбомов' in t:
        print(f"  HOW_MANY: {q['id']}: {t[:80]}")
        remaining += 1
    if 'участник' in t and 'стилем' in t:
        print(f"  PARTICIPANT: {q['id']}: {t[:80]}")
        remaining += 1
    if 'играл на гитара' in t:
        print(f"  GITARA: {q['id']}: {t[:80]}")
        remaining += 1
print(f"\n  Remaining broken: {remaining}")

# Show fixed examples
print("\n=== Fixed examples (RU) ===")
for qnum in ['q501', 'q512', 'q518', 'q514', 'q1010', 'q561', 'q5050']:
    for q in ru_data['questions']:
        if q['id'] == qnum:
            en_q = next((x for x in en_data['questions'] if x['id'] == qnum), None)
            print(f"  {q['id']} (old: {q.get('_genre','?')})")
            print(f"    RU: {q['text']}")
            print(f"    EN: {en_q['text'] if en_q else '?'}")
            print(f"    opts: {q['options']}")
            print(f"    correct: {q['options'][q['correctIndex']]}")
            print()

# Count how many questions have album references
album_refs = sum(1 for q in ru_data['questions'] if 'записала альбом' in q['text'] or 'альбом группы' in q['text'])
print(f"Questions with album reference: {album_refs}")

# Count instrument questions
inst_qs = sum(1 for q in ru_data['questions'] if 'гитаре' in q['text'] and 'группе' in q['text'])
print(f"Questions with 'гитаре' and 'группе': {inst_qs}")

# Count old-style questions
old = sum(1 for q in ru_data['questions'] if 
          'Сколько альбомов' in q['text'] or
          ('участник' in q['text'] and 'стилем' in q['text']) or
          'играл на гитара' in q['text'])
print(f"\nOld-style broken questions remaining: {old}")

print(f"\nTotal in JSON: {len(ru_data['questions'])}")