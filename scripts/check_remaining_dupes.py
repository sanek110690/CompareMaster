import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'remaining_dupes.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    OUT.write(f"\n=== {lang}: {len(dupes)} remaining duplicate texts ===\n\n")
    
    # Show each duplicate with sample explanations
    for text, count in sorted(dupes.items(), key=lambda x: -x[1])[:20]:
        OUT.write(f"[{count}x] \"{text[:90]}\"\n")
        shown = 0
        for q in qs:
            if q.get('text', '') == text:
                correct = q['options'][q['correctIndex']] if 0 <= q['correctIndex'] < len(q['options']) else '??'
                OUT.write(f"  {q['id']}: correct=\"{correct}\" expl=\"{q['explanation'][:100]}\"\n")
                shown += 1
                if shown >= 3:
                    break
        if count > 3:
            OUT.write(f"  ... {count-3} more\n")
        OUT.write("\n")

OUT.close()
print('Done')