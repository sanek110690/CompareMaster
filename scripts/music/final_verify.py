#!/usr/bin/env python3
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('app/src/music/assets/questions-ru.json', encoding='utf-8') as f:
    data = json.load(f)

# Все виды брака
print("=== Проверка остаточного брака ===")

patterns = {
    'Сколько альбомов': 'HOW_MANY_ALBUMS',
    'участник' : 'PARTICIPANT',
    'играл на гитара': 'GITARA_GRAMMAR',
}

for pat, name in patterns.items():
    count = sum(1 for q in data['questions'] if pat in q['text'])
    print(f"  {name} ('{pat}'): {count}")

# Покажу 5 случайных вопросов разных типов
print("\n=== Примеры исправленных ===")
import random
random.seed(42)
questions = data['questions']

# Ищем вопросы с альбомным форматом
album_qs = [q for q in questions if 'записала альбом' in q['text']]
participant_qs = [q for q in questions if 'участник' in q['text'] and 'известен' in q['text']]
instrument_qs = [q for q in questions if 'гитаре' in q['text'] and 'группе' in q['text']]
vague_qs = [q for q in questions if 'альбом группы' in q['text']]

for name, qs in [('Альбомные', album_qs), ('Участник', participant_qs), 
                 ('Инструмент', instrument_qs), ('Год+группа', vague_qs)]:
    if qs:
        q = random.choice(qs)
        print(f"\n  [{name}] {q['id']}: {q['text']}")
        print(f"    opts: {q['options']}  correct: {q['options'][q['correctIndex']]}")

# Bulk stats
print(f"\n=== Статистика ===")
print(f"Всего: {len(questions)}")
print(f"С 'записала альбом': {len(album_qs)}")
print(f"С 'известен своим стилем': {len(participant_qs)}")
print(f"С 'гитаре' + 'группе': {len(instrument_qs)}")
print(f"С 'альбом группы': {len(vague_qs)}")
total_fixed = len(album_qs) + len(participant_qs) + len(instrument_qs) + len(vague_qs)
print(f"Итого исправлено/валидно: {total_fixed}")