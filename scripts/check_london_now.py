import json, os

path = 'app/src/main/assets/questions-holiday-en.json'
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

print(f'Total: {len(pack["questions"])} questions')

found = []
for q in pack['questions']:
    text = q.get('text','')
    opts = q.get('options',[])
    ci = q.get('correctIndex',-1)
    correct = opts[ci] if 0 <= ci < len(opts) else '??'
    expl = q.get('explanation','')
    
    if any('london' in str(v).lower() for v in [text] + opts + [expl]):
        found.append((q['id'], text, ci, correct, opts, expl))

print(f'\n=== London-related: {len(found)} ===')
for qid, text, ci, correct, opts, expl in found:
    print(f'\n{qid}: ci={ci} correct="{correct}"')
    print(f'  text: {text}')
    print(f'  opts: {opts}')
    print(f'  expl: {expl}')