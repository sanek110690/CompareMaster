import json
from collections import Counter

d = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
qs = d['questions']
answers = [q['options'][q['correctIndex']].strip() for q in qs if q.get('correctIndex') is not None]
counts = Counter(answers)

# Find groups with 7-9 copies that are actual album/song names (not numbers/years)
# Skip ones we already cleaned
done_groups = {'The Girl from Ipanema', 'Hotel California', 'Switched-On Bach', 
               'The Köln Concert', 'Either/Or', 'Toxicity', 'Space Is the Place',
               'Pink Moon', 'Mama Said Knock You Out', 'Operation: Mindcrime',
               'Odyssey'}

for ans, cnt in sorted(counts.items(), key=lambda x: -x[1]):
    if cnt >= 7 and cnt <= 9 and ans not in done_groups:
        # skip numeric answers
        if ans.replace(',', '').replace(' ', '').replace('.','').isdigit():
            continue
        print(f'{cnt}×: {ans}')
        for q in qs:
            if q['options'][q['correctIndex']].strip() == ans:
                print(f'    {q["id"]}: {q["text"][:70]}')
                break
        print()