import json
from collections import Counter

done = {
    'The Girl from Ipanema', 'Hotel California', 'Switched-On Bach',
    'The Köln Concert', 'Either/Or', 'Toxicity', 'Space Is the Place',
    'Pink Moon', 'Mama Said Knock You Out', 'Operation: Mindcrime',
    'Born to Run', 'Aqualung', 'Mr. Tambourine Man', 'Balls to the Wall',
    'Follow the Leader', 'The Art of War', 'Begin the Beguine',
    'Getz/Gilberto', 'Paranoid', 'West End Girls', 'Sweet Dreams (Are Made of This)'
}

d = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
qs = d['questions']
answers = [q['options'][q['correctIndex']].strip() for q in qs if q.get('correctIndex') is not None]
counts = Counter(answers)

remaining_7plus = []
for ans, cnt in sorted(counts.items(), key=lambda x: -x[1]):
    if cnt >= 7 and ans not in done:
        if ans.replace(',', '').replace(' ', '').replace('.','').isdigit():
            continue
        # get sample
        sample = None
        for q in qs:
            if q['options'][q['correctIndex']].strip() == ans:
                sample = q
                break
        genre = sample.get('genre', '?') if sample else '?'
        remaining_7plus.append((cnt, ans, genre))

total_replacements = 0
for cnt, ans, genre in remaining_7plus:
    needed = cnt - 1
    total_replacements += needed
    print(f'{cnt}× ({needed} замен): {ans}  [{genre}]')

print(f'\nВсего групп: {len(remaining_7plus)}')
print(f'Всего осталось сделать замен: {total_replacements}')