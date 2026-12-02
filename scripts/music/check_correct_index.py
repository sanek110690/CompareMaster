import json, os, sys

EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")
RU_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-ru.json")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'correct_index_check.txt')
sys.stdout = open(OUT, 'w', encoding='utf-8')

for label, path in [("EN", EN_PATH), ("RU", RU_PATH)]:
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    qs = pack['questions']
    
    # Count correctIndex distribution
    idx_dist = {0:0, 1:0, 2:0, 3:0}
    errors = []
    
    for q in qs:
        ci = q.get('correctIndex', -1)
        idx_dist[ci] = idx_dist.get(ci, 0) + 1
        opts = q.get('options', [])
        
        # Sanity: correctIndex should be 0..3
        if ci not in (0,1,2,3):
            errors.append(f"{q['id']}: correctIndex={ci} out of range")
            continue
        
        # Check explanation mentions the correct answer
        expl = q.get('explanation', '')
        correct_text = opts[ci] if ci < len(opts) else '??'
        
        # Only flag if options don't have 4 items
        if len(opts) != 4:
            errors.append(f"{q['id']}: {len(opts)} options instead of 4")
    
    print(f"\n=== {label} ({len(qs)} questions) ===")
    print(f"correctIndex distribution: {dict(sorted(idx_dist.items()))}")
    print(f"Errors: {len(errors)}")
    for e in errors[:10]:
        print(f"  {e}")
    if len(errors) > 10:
        print(f"  ... and {len(errors)-10} more")
    
    # Show first 20 questions with their correct answer
    print(f"\nFirst 20 questions with correct answer:")
    for q in qs[:20]:
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        print(f"  {q['id']}: idx={ci} correct='{correct}' text='{q['text'][:60]}...'")

    # Check for suspicious patterns: same correct answer repeated on same genre
    print(f"\nChecking for answers that seem wrong (correct named in wrong position):")
    suspicious = []
    for q in qs:
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        if len(opts) != 4:
            continue
        correct = opts[ci] if 0 <= ci < 4 else ''
        # If the correctIndex seems wrong: correct answer appears in another position too
        for i, o in enumerate(opts):
            if i != ci and o == correct:
                suspicious.append(f"{q['id']}: correct={correct} at idx={ci} but also at option[{i}]")
                break
    
    print(f"Suspicious (correct answer duplicated): {len(suspicious)}")
    for s in suspicious[:10]:
        print(f"  {s}")
    if len(suspicious) > 10:
        print(f"  ... and {len(suspicious)-10} more")