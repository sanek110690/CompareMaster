#!/usr/bin/env python3
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('app/src/music/assets/questions-ru.json', encoding='utf-8') as f:
    data = json.load(f)

# Find remaining PARTICIPANT questions
remaining = [q for q in data['questions'] 
             if 'участник' in q['text'] and 'стилем' in q['text']]

print(f"Осталось: {len(remaining)} вопросов\n")

# Show some samples
for q in remaining[:5]:
    print(f"  {q['id']}: {q['text']}")
    print(f"    opts: {q['options']}")
    print(f"    correct: {q['options'][q['correctIndex']]}")
    print(f"    difficulty: {q['difficulty']}")
    print()

# Check: are the options musician names or instrument names?
INST_NAMES = {'гитара', 'бас', 'барабаны', 'вокал', 'пианино', 'синтезатор',
              'бас-гитара', 'вертушки', 'MC'}
inst_count = 0
mus_count = 0
for q in remaining:
    opts_set = set(q['options'])
    is_inst = len(opts_set & INST_NAMES) >= 2
    if is_inst:
        inst_count += 1
    else:
        mus_count += 1

print(f"С инструментами в опциях: {inst_count}")
print(f"С именами музыкантов: {mus_count}")

# Show one with musician options
if mus_count > 0:
    for q in remaining:
        opts_set = set(q['options'])
        if not (len(opts_set & INST_NAMES) >= 2):
            print(f"\nПример с музыкантами:")
            print(f"  {q['id']}: {q['text']}")
            print(f"    opts: {q['options']}")
            print(f"    correct: {q['options'][q['correctIndex']]}")
            break

# Show one with instrument options
if inst_count > 0:
    for q in remaining:
        opts_set = set(q['options'])
        if len(opts_set & INST_NAMES) >= 2:
            print(f"\nПример с инструментами:")
            print(f"  {q['id']}: {q['text']}")
            print(f"    opts: {q['options']}")
            print(f"    correct: {q['options'][q['correctIndex']]}")
            break