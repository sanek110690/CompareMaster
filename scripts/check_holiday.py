import json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-holiday-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    found = []
    for q in pack['questions']:
        text = q.get('text','')
        opts = q.get('options',[])
        ci = q.get('correctIndex',-1)
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        expl = q.get('explanation','')
        
        if any('лондон' in str(v).lower() or 'london' in str(v).lower() for v in [text] + opts + [expl]):
            found.append((q['id'], text, ci, correct, opts, expl))
    
    out = open(os.path.join(BASE, 'scripts', f'holiday_{lang}_london.txt'), 'w', encoding='utf-8')
    out.write(f'=== {lang.upper()} === {len(pack["questions"])} total, {len(found)} London-related\n\n')
    for qid, text, ci, correct, opts, expl in found:
        out.write(f'{qid}: ci={ci} correct="{correct}"\n')
        out.write(f'  text: {text}\n')
        out.write(f'  opts: {opts}\n')
        out.write(f'  expl: {expl[:80]}\n\n')
    out.close()
    print(f'{lang}: {len(found)} London questions')

    # Also check all explanations vs correct answer
    mismatches = []
    for q in pack['questions']:
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        expl = q.get('explanation', '')
        if 0 <= ci < len(opts):
            correct = opts[ci]
            # Check if explanation mentions any OTHER option
            for i, o in enumerate(opts):
                if i != ci and len(str(o)) > 3 and str(o) in expl:
                    mismatches.append((q['id'], correct, o, i, ci, expl[:60]))
                    break
    
    print(f'  Explanation mentions wrong option: {len(mismatches)}')
    for qid, correct, wrong_opt, wrong_idx, ci, expl in mismatches[:10]:
        print(f'    {qid}: ci={ci} correct="{correct}" but expl mentions "{wrong_opt}"')
        print(f'      expl: {expl}')
    
    # Check for "When was" year questions
    year_pat = __import__('re').compile(r'^\d{4}$')
    year_broken = 0
    for q in pack['questions']:
        text = q.get('text', '').lower()
        if any(p in text for p in ['when was', 'when did', 'what year', 'released in']):
            ci = q.get('correctIndex', -1)
            opts = q.get('options', [])
            if 0 <= ci < len(opts) and not year_pat.match(str(opts[ci])):
                year_broken += 1
                if year_broken <= 5:
                    print(f'    YEAR BROKEN {q["id"]}: ci={ci} val={opts[ci]} text={q["text"][:60]}')
    
    print(f'  Broken year questions: {year_broken}')
    
    out.close()