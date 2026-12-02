import json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout = open(os.path.join(BASE, 'scripts', 'compare_holiday.txt'), 'w', encoding='utf-8')

with open(os.path.join(BASE, 'app', 'src', 'main', 'assets', 'questions-holiday-ru.json'), 'r', encoding='utf-8') as f:
    ru_pack = json.load(f)
with open(os.path.join(BASE, 'app', 'src', 'main', 'assets', 'questions-holiday-en.json'), 'r', encoding='utf-8') as f:
    en_pack = json.load(f)

ru_lookup = {q['id']: q for q in ru_pack['questions']}
en_lookup = {q['id']: q for q in en_pack['questions']}

print(f'RU: {len(ru_pack["questions"])} questions')
print(f'EN: {len(en_pack["questions"])} questions')

# Find questions where correctIndex differs between RU and EN
diff = []
for qid, en_q in en_lookup.items():
    ru_q = ru_lookup.get(qid)
    if not ru_q:
        continue
    en_ci = en_q['correctIndex']
    ru_ci = ru_q['correctIndex']
    en_opts = en_q.get('options', [])
    ru_opts = ru_q.get('options', [])
    
    en_correct = en_opts[en_ci] if 0 <= en_ci < len(en_opts) else '??'
    ru_correct = ru_opts[ru_ci] if 0 <= ru_ci < len(ru_opts) else '??'
    
    if en_ci != ru_ci:
        diff.append((qid, en_ci, ru_ci, en_correct, ru_correct, en_q.get('text','')[:60]))

print(f'\n=== Questions with different correctIndex (EN vs RU): {len(diff)} ===')
for qid, en_ci, ru_ci, en_c, ru_c, text in diff[:20]:
    print(f'\n{qid}: EN ci={en_ci}="{en_c}" vs RU ci={ru_ci}="{ru_c}"')
    print(f'  text: {text}')

# Also check: London questions
print('\n=== ALL LONDON QUESTIONS ===')
for lang, lookup in [('RU', ru_lookup), ('EN', en_lookup)]:
    for qid, q in lookup.items():
        text = q.get('text','')
        opts = q.get('options',[])
        ci = q.get('correctIndex',-1)
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        expl = q.get('explanation','')
        
        if any('лондон' in str(v).lower() or 'london' in str(v).lower() for v in [text]+opts+[expl]):
            print(f'  {lang} {qid}: ci={ci} correct="{correct}" opt_if_london={[i for i,v in enumerate(opts) if "лондон" in v.lower() or "london" in v.lower()]}')
            print(f'    text: {text}')
            print(f'    opts: {opts}')
            print(f'    expl: {expl}')
            print()