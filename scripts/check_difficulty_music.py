import json
from collections import Counter

for lang, path in [('RU', 'app/src/music/assets/questions-ru.json'),
                   ('EN', 'app/src/music/assets/questions-en.json')]:
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    diffs = Counter(q.get('difficulty', 0) for q in qs)
    print(f'=== {lang} ({len(qs)} вопросов) ===')
    for diff in sorted(diffs.keys()):
        print(f'  difficulty {diff}: {diffs[diff]} ({diffs[diff]*100//len(qs)}%)')
    print()
    
    # Also check how many questions have no difficulty set
    no_diff = sum(1 for q in qs if q.get('difficulty') is None)
    print(f'  без difficulty: {no_diff}')
    print()

# Also check the questions we replaced - what difficulty did we assign?
print('--- Наши замены ---')
# Let me check what difficulty distribution we've been using
# Most of our facts were difficulty 2-3