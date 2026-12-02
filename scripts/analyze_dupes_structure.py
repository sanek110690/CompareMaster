import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'dupes_structure.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    # Find duplicate texts and show structure
    text_qs = {}
    for q in pack['questions']:
        t = q.get('text', '')
        if t not in text_qs:
            text_qs[t] = []
        text_qs[t].append(q)
    
    dupes = {t: qs for t, qs in text_qs.items() if len(qs) > 1}
    
    OUT.write(f"\n=== {lang}: {len(dupes)} duplicate texts ===\n\n")
    
    # Show first 5 "plays" duplicates with their explanations
    for text, qs in sorted(dupes.items(), key=lambda x: -len(x[1])):
        if 'играет' in text or 'plays' in text.lower():
            OUT.write(f"[{len(qs)}x] \"{text}\"\n")
            for q in qs[:3]:
                OUT.write(f"  {q['id']}: ci={q['correctIndex']} expl=\"{q['explanation'][:120]}\"\n")
            if len(qs) > 3:
                OUT.write(f"  ... and {len(qs)-3} more\n")
            OUT.write("\n")
            break  # Just first one for now
    
    # Show explanation structure for the most frequent one
    text = max(dupes.keys(), key=lambda t: len(dupes[t]))
    qs = dupes[text]
    OUT.write(f"\nMOST FREQUENT: [{len(qs)}x] \"{text}\"\n")
    for q in qs[:5]:
        OUT.write(f"  {q['id']}: ci={q['correctIndex']} expl=\"{q['explanation'][:120]}\"\n")

OUT.close()
print('Done')