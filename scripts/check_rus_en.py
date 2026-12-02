import json, re

with open('app/src/music/assets/questions-en.json', encoding='utf-8') as f:
    d = json.load(f)

qs = d['questions']

# Find all questions with Russian chars in text or options
bad = []
for q in qs:
    txt_has_rus = bool(re.search(r'[а-яё]', q['text'], re.IGNORECASE))
    opts_has_rus = bool(re.search(r'[а-яё]', ' '.join(q['options']), re.IGNORECASE))
    if txt_has_rus or opts_has_rus:
        bad.append(q)

print(f'Всего вопросов: {len(qs)}')
print(f'С русскими символами: {len(bad)}')
print()

# Show first 20 bad questions
print('=== Первые 20 проблемных ===')
for q in bad[:20]:
    rus_in_text = '🔴' if re.search(r'[а-яё]', q['text'], re.IGNORECASE) else '✅'
    rus_in_opts = '🔴' if re.search(r'[а-яё]', ' '.join(q['options']), re.IGNORECASE) else '✅'
    print(f'{q["id"]}  text:{rus_in_text}  opts:{rus_in_opts}')
    print(f'  T: {q["text"][:80]}')
    # Show which options have rus
    for i, o in enumerate(q['options']):
        has = '🔴' if re.search(r'[а-яё]', o, re.IGNORECASE) else '✅'
        marker = ' ← correct' if i == q['correctIndex'] else ''
        print(f'  {i}: [{has}] {o[:40]}{marker}')
    print()

# What kind of Russian chars are present? Sample patterns
print('=== Типы проблем ===')
# Genre in Russian: "Which поп band..."
genre_pat = re.compile(r'\b(поп|рок|хип-хоп|джаз|метал|электрон|техно|блюз|фанк|соул|регги|кантри|латина|поп-рок|альтернатив|инди|панк|скримо|металкор|дэт-метал|блэк-метал|трэш-метал|пауэр-метал|прогрессив|симфо|фолк|пост-панк|нойз|индастриал|эмбиент|хаус|транс|дабстеп|дже-поп|к-поп)\b', re.IGNORECASE)
genre_bad = sum(1 for q in qs if genre_pat.search(q['text']))
print(f'Вопросы с русскими жанрами: {genre_bad}')

# Russian artist names in English text: "Which Зигги Стардаст..."
# Check for other Russian words
rus_words = set()
for q in qs:
    # Find all russian words (2+ chars)
    words = re.findall(r'[а-яё]{2,}', q['text'], re.IGNORECASE)
    rus_words.update(w.lower() for w in words)
print(f'\nУникальных русских слов в текстах: {len(rus_words)}')
# Show top 30
from collections import Counter
rus_word_counts = Counter()
for q in qs:
    words = re.findall(r'[а-яё]{2,}', q['text'], re.IGNORECASE)
    for w in words:
        rus_word_counts[w.lower()] += 1
print(f'Топ-30:')
for w, c in rus_word_counts.most_common(30):
    print(f'  {c:5d}× {w}')

print(f'\n=== Опции с русскими ===')
rus_opts_words = Counter()
for q in qs:
    for o in q['options']:
        words = re.findall(r'[а-яё]{2,}', o, re.IGNORECASE)
        for w in words:
            rus_opts_words[w.lower()] += 1
for w, c in rus_opts_words.most_common(30):
    print(f'  {c:5d}× {w}')