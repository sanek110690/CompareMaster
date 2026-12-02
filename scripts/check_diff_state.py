import json
from collections import Counter

for lang, filename in [('RU', 'questions-ru.json'), ('EN', 'questions-en.json')]:
    d = json.load(open(f'app/src/music/assets/{filename}', encoding='utf-8'))
    qs = d['questions']
    diffs = Counter(q['difficulty'] for q in qs)
    print(f'{lang}: {dict(diffs)}')
    
    # Check the fix IDs
    import re, os
    fix_ids = set()
    for script in sorted([f for f in os.listdir('scripts') if f.startswith('fix_') and f.endswith('.py')]):
        content = open(f'scripts/{script}', encoding='utf-8').read()
        ids = re.findall(r'"id":\s*"(q\d+)"', content)
        fix_ids.update(ids)
    
    fix_questions = [q for q in qs if q['id'] in fix_ids]
    fix_diffs = Counter(q['difficulty'] for q in fix_questions)
    print(f'  Fix IDs ({len(fix_questions)} found): {dict(fix_diffs)}')
    
    # Show a few with different diff values
    for dval in [1, 2, 4]:
        samples = [q for q in fix_questions if q['difficulty'] == dval][:3]
        if samples:
            for s in samples:
                print(f'    {s["id"]}: diff={s["diff"]} — {s["text"][:60]}')
    print()