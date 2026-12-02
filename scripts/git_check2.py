import json, subprocess, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'git_h064_orig.txt'), 'w', encoding='utf-8')

# Get the original HEAD version
result = subprocess.run(
    ['git', 'show', 'HEAD:app/src/main/assets/questions-holiday-en.json'],
    capture_output=True, cwd=BASE,
    env={**os.environ, 'PYTHONIOENCODING': 'utf-8'}
)

orig = json.loads(result.stdout)
# Also load current
with open(os.path.join(BASE, 'app', 'src', 'main', 'assets', 'questions-holiday-en.json'), 'r', encoding='utf-8') as f:
    current = json.load(f)

orig_lookup = {q['id']: q for q in orig['questions']}
curr_lookup = {q['id']: q for q in current['questions']}

# Show original vs current for key questions
targets = ['h064', 'h417', 'h421', 'h433', 'h063', 'h160', 'h248', 'h288', 'h040', 'h174', 'h247', 'h251']
for qid in targets:
    oq = orig_lookup.get(qid)
    cq = curr_lookup.get(qid)
    if not oq or not cq:
        continue
    
    o_ci = oq['correctIndex']
    c_ci = cq['correctIndex']
    opts = oq['options']
    
    if o_ci != c_ci:
        out.write(f'{qid}: ORIG ci={o_ci}="{opts[o_ci]}" -> NOW ci={c_ci}="{opts[c_ci] if c_ci<len(opts) else "??"}"\n')
        out.write(f'  text: {oq["text"]}\n')
        out.write(f'  opts: {opts}\n')
        out.write(f'  expl: {oq["explanation"]}\n\n')
    else:
        out.write(f'{qid}: UNCHANGED ci={o_ci}="{opts[o_ci]}"\n')

# Show ALL London questions in original
out.write('\n=== ORIG: LONDON QUESTIONS ===\n')
for q in orig['questions']:
    opts = q.get('options', [])
    ci = q.get('correctIndex', -1)
    for i, opt in enumerate(opts):
        if 'london' in str(opt).lower():
            status = 'CORRECT' if i == ci else 'DISTRACTOR'
            out.write(f'  {q["id"]}: opt[{i}]="London" -> {status} (ci={ci})\n')

out.close()
print('Done - see scripts/git_h064_orig.txt')