import json, os, sys, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'holiday_check.txt'), 'w', encoding='utf-8')

def log(msg):
    OUT.write(msg + '\n')

year_pat = re.compile(r'^\d{4}$')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-holiday-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    log(f'\n=== {lang.upper()} === {len(qs)} total questions')
    
    # London questions
    london_qs = []
    for q in qs:
        text = q.get('text','')
        opts = q.get('options',[])
        ci = q.get('correctIndex',-1)
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        if any('лондон' in str(v).lower() or 'london' in str(v).lower() for v in [text]+opts+[q.get('explanation','')]):
            london_qs.append((q['id'], text, ci, correct, opts))
    
    log(f'London-related: {len(london_qs)}')
    for qid, text, ci, correct, opts in london_qs:
        log(f'  {qid}: ci={ci} correct="{correct}"')
        log(f'    text: {text}')
        log(f'    opts: {opts}')
    
    # Explanation-answer mismatches
    mismatches = 0
    for q in qs:
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        expl = q.get('explanation', '')
        if 0 <= ci < len(opts):
            correct = opts[ci]
            for i, o in enumerate(opts):
                if i != ci and len(str(o)) > 3 and str(o) in expl:
                    mismatches += 1
                    if mismatches <= 15:
                        log(f'  MISMATCH {q["id"]}: ci={ci} correct="{correct}" but expl has "{o}"')
                    break
    
    log(f'Explanation mentions wrong option: {mismatches}')
    
    # Year questions
    year_broken = 0
    for q in qs:
        text = q.get('text', '').lower()
        if any(p in text for p in ['when was', 'when did', 'what year', 'released in']):
            ci = q.get('correctIndex', -1)
            opts = q.get('options', [])
            if 0 <= ci < len(opts) and not year_pat.match(str(opts[ci])):
                year_broken += 1
                if year_broken <= 5:
                    log(f'  YEAR BROKEN {q["id"]}: ci={ci} val={opts[ci]}')
    log(f'Broken year questions: {year_broken}')
    
    # Check Cyrillic in EN
    if lang == 'en':
        cyr = re.compile(r'[а-яёА-ЯЁ]')
        cyr_count = sum(1 for q in qs if any(cyr.search(str(q.get(f,''))) or 
                        any(cyr.search(str(o)) for o in q.get('options',[])) 
                        for f in ('text','explanation')))
        log(f'Questions with Cyrillic: {cyr_count}')

OUT.close()
print('Done - see scripts/holiday_check.txt')