import json, os, sys

EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")
RU_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-ru.json")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spotcheck.txt')
sys.stdout = open(OUT, 'w', encoding='utf-8')

for label, path in [("EN", EN_PATH), ("RU", RU_PATH)]:
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    qs = pack['questions']
    
    print(f"=== {label} spotcheck ===")
    
    # Pick 10 questions from each genre for manual verification
    genres = {}
    for q in qs:
        g = q.get('genre', 'unknown')
        if g not in genres:
            genres[g] = []
        genres[g].append(q)
    
    for genre, grp in sorted(genres.items()):
        print(f"\n--- {genre} ({len(grp)} questions) ---")
        # Check first, middle, last of each genre
        for idx in [0, 1, len(grp)//4, len(grp)//2, 3*len(grp)//4, len(grp)-2, len(grp)-1]:
            if idx >= len(grp):
                continue
            q = grp[idx]
            ci = q.get('correctIndex', -1)
            opts = q.get('options', [])
            correct = opts[ci] if 0 <= ci < len(opts) else '??'
            print(f"  {q['id']} (qnum from genre sort): ci={ci} correct='{correct}'")
            print(f"    text: {q['text'][:80]}")
            print(f"    opts: {opts}")
    
    # Check a few specific questions where correct answer might be wrong
    # If the explanation mentions the correct answer, it should match option[correctIndex]
    print(f"\n--- Checking explanation vs correct answer ---")
    mismatches = 0
    for q in qs[:200]:  # First 200 only
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        if not (0 <= ci < len(opts)):
            continue
        correct = opts[ci]
        expl = q.get('explanation', '')
        
        # If explanation mentions an option that isn't the correct one, flag it
        for i, o in enumerate(opts):
            if i != ci and o and len(o) > 3 and o in expl:
                mismatches += 1
                if mismatches <= 5:
                    print(f"  WARN {q['id']}: correct={correct}[{ci}] but expl mentions '{o}'[{i}]")
                    print(f"    expl: {expl[:80]}")
                    break
    
    print(f"\nExplanation mismatches in first 200: {mismatches}")