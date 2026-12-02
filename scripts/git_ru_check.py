import json, subprocess, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'git_ru_orig.txt'), 'w', encoding='utf-8')

# Get original HEAD version of RU
result = subprocess.run(
    ['git', 'show', 'HEAD:app/src/main/assets/questions-holiday-ru.json'],
    capture_output=True, cwd=BASE
)
orig = json.loads(result.stdout)

# Get current RU
with open(os.path.join(BASE, 'app', 'src', 'main', 'assets', 'questions-holiday-ru.json'), 'r', encoding='utf-8') as f:
    curr = json.load(f)

orig_lookup = {q['id']: q for q in orig['questions']}
curr_lookup = {q['id']: q for q in curr['questions']}

# London questions in original RU
out.write('=== ORIGINAL RU: LONDON QUESTIONS ===\n')
for q in orig['questions']:
    opts = q.get('options', [])
    ci = q.get('correctIndex', -1)
    for i, opt in enumerate(opts):
        if 'лондон' in str(opt).lower():
            correct = opts[ci] if 0 <= ci < len(opts) else '??'
            status = 'CORRECT' if i == ci else 'DISTRACTOR'
            out.write(f'  {q["id"]}: opt[{i}]="{opt}" -> {status} (ci={ci}, correct="{correct}")\n')

# Compare RU changes
out.write('\n=== RU CHANGES ===\n')
for qid, oq in orig_lookup.items():
    cq = curr_lookup.get(qid)
    if not cq:
        continue
    if oq['correctIndex'] != cq['correctIndex']:
        opts = oq['options']
        out.write(f'{qid}: {oq["correctIndex"]}->{cq["correctIndex"]} ("{opts[oq["correctIndex"]]}"->"{opts[cq["correctIndex"]]}")\n')

out.close()
print('Done')