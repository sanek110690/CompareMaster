import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'en_style_q.txt'), 'w', encoding='utf-8')

# Get the broken RU IDs
ru_path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json')
en_path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')

with open(ru_path, 'r', encoding='utf-8') as f:
    ru_pack = json.load(f)
with open(en_path, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)

ru_lookup = {q['id']: q for q in ru_pack['questions']}
en_lookup = {q['id']: q for q in en_pack['questions']}

instruments = {'бас', 'барабаны', 'вокал', 'гитара'}

# Find broken RU questions
broken_ids = [q['id'] for q in ru_pack['questions'] 
              if set(o.lower() for o in q.get('options', [])) == instruments
              and 'своим стилем' in q.get('text', '').lower()]

out.write(f'Found {len(broken_ids)} broken RU questions\n\n')

# Show what EN has for same IDs
for qid in broken_ids[:10]:
    ru_q = ru_lookup[qid]
    en_q = en_lookup.get(qid)
    
    out.write(f'{qid}:\n')
    out.write(f'  RU: text="{ru_q["text"]}" opts={ru_q["options"]}\n')
    if en_q:
        out.write(f'  EN: text="{en_q["text"]}" opts={en_q["options"]} ci={en_q["correctIndex"]}\n')
        out.write(f'  EN expl: {en_q["explanation"]}\n')
    else:
        out.write(f'  EN: MISSING\n')

# Check if EN has similar pattern
en_broken = [q for q in en_pack['questions']
             if set(o.lower() for o in q.get('options', [])) == {'bass', 'drums', 'vocals', 'guitar'}]
out.write(f'\nEN questions with instrument options: {len(en_broken)}\n')

# Look at CI distribution for broken RU questions
from collections import Counter
ci_dist = Counter()
for qid in broken_ids:
    ru_q = ru_lookup[qid]
    ci_dist[ru_q['correctIndex']] += 1
out.write(f'\nCI distribution in broken RU questions: {dict(sorted(ci_dist.items()))}\n')

# Check: does RU have any GOOD style questions (with real names)?
good_style = [q for q in ru_pack['questions'] 
              if 'своим стилем' in q.get('text', '').lower()
              and not (set(o.lower() for o in q.get('options', [])) == instruments)]
out.write(f'\nStyle questions WITH real musician names (not instruments): {len(good_style)}\n')
for q in good_style[:3]:
    out.write(f'  {q["id"]}: opts={q["options"][:2]}...\n')

out.close()
print('Done')