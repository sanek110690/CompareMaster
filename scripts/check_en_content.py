import json
d = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
qs = d['questions']

# Show a full sample question
for i in range(5):
    q = qs[i]
    print(f'ID: {q["id"]}')
    print(f'Text: {q["text"]}')
    print(f'Options: {q["options"]}')
    print(f'Correct: {q["correctIndex"]} → {q["options"][q["correctIndex"]]}')
    print()

# Count how many have Russian chars
import re
has_rus = sum(1 for q in qs if re.search(r'[а-яё]', q['text'], re.IGNORECASE))
has_rus_opts = sum(1 for q in qs if any(re.search(r'[а-яё]', o, re.IGNORECASE) for o in q['options']))
print(f'Questions with Russian chars: {has_rus} / {len(qs)}')
print(f'Questions with Russian options: {has_rus_opts} / {len(qs)}')

# Check what the correct answers look like
from collections import Counter
correct_answers = [q['options'][q['correctIndex']] for q in qs]
print(f'\nTop correct answers:')
for ans, cnt in Counter(correct_answers).most_common(10):
    print(f'  {cnt}× {ans}')