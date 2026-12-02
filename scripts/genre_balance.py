import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'genre_balance_report.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    p = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    d = json.load(open(p, 'r', encoding='utf-8'))
    qs = d['questions']
    
    RPT.write(f"\n=== {lang}: {len(qs)} questions ===\n")
    
    genres = Counter()
    no_genre = 0
    
    for q in qs:
        expl = q.get('explanation', '')
        genre = 'unknown'
        if lang == 'ru':
            gm = re.search(r'—\s*(.+?)-группа', expl)
        else:
            gm = re.search(r'is\s+(?:a|an)\s+(.+?)\s+band', expl, re.IGNORECASE)
        if gm:
            genre = gm.group(1).strip().lower()
        else:
            # Try keyword detection from text
            txt = q.get('text', '').lower()
            for kw in ['поп', 'рок', 'джаз', 'хип-хоп', 'электро', 'R&B']:
                if kw in txt or kw in expl.lower():
                    genre_map = {'поп':'pop','рок':'rock','джаз':'jazz','хип-хоп':'hip-hop','электро':'electronic','r&b':'rnb'}
                    if lang == 'ru':
                        genre = genre_map.get(kw, kw)
                    else:
                        genre = kw
                    break
            else:
                no_genre += 1
                genre = 'unknown'
        genres[genre] += 1
    
    RPT.write(f"  Genres:\n")
    for g, cnt in genres.most_common(30):
        RPT.write(f"    {g}: {cnt}\n")
    RPT.write(f"  No genre detected: {no_genre}\n")
    
    # Also check difficulty balance
    diffs = Counter(q.get('difficulty', 0) for q in qs)
    RPT.write(f"  Difficulty: {dict(diffs)}\n")
    
    ci = Counter(q.get('correctIndex', -1) for q in qs)
    RPT.write(f"  CorrectIndex: {dict(ci)}\n")

RPT.close()
print('Done')