import json
from collections import Counter

for lang, path in [('EN', 'app/src/music/assets/questions-en.json')]:
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    answers = [q['options'][q['correctIndex']].strip() for q in qs if q.get('correctIndex') is not None]
    counts = Counter(answers)
    # find anything with "Elliott" or "Smith" in context
    for q in qs:
        text = q.get('text', '') + ' | '.join(q['options'])
        if 'elliott' in text.lower() or 'elliott smith' in text.lower() or 'smith' in text.lower().split():
            pass  # just check
    
    # dump all Elliott-specific answer dupes
    for ans, cnt in counts.most_common(200):
        for q in qs:
            if q['options'][q['correctIndex']].strip() == ans:
                text = q.get('text', '')
                if 'elliott' in text.lower() or 'smith' in text.lower():
                    genre = q.get('genre', 'none')
                    print(f'{cnt}×: {ans}  [{q["id"]}] genre={genre}')
                    break

    print()
    
    # Also dump all unique artist answers that are Elliott-related
    for q in qs:
        text = q.get('text', '') + ' | '.join(q['options'])
        if 'elliott' in text.lower() and 'elliott smith' not in text.lower():
            pass  # just filtering
    
    print("=== All Elliott Smith questions ===")
    for q in qs:
        if 'elliott' in q['text'].lower() or 'smith' in q['text'].lower() or 'смит' in q['text'].lower() or 'эллиот' in q['text'].lower():
            ans = q['options'][q['correctIndex']].strip()
            print(f'  {q["id"]}: {q["text"][:60]} → {ans}')