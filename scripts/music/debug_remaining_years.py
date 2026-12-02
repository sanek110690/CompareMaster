import json, os, sys, re

EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")
RU_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-ru.json")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'debug_remaining.txt')
sys.stdout = open(OUT, 'w', encoding='utf-8')

with open(EN_PATH, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)
with open(RU_PATH, 'r', encoding='utf-8') as f:
    ru_pack = json.load(f)

en_qs = en_pack['questions']
ru_qs = ru_pack['questions']
ru_lookup = {q['id']: q for q in ru_qs}

year_pat = re.compile(r'^\d{4}$')

# Check all questions where EN correct is an album name but RU correct is a year
for q in en_qs:
    qid = q['id']
    ru_q = ru_lookup.get(qid)
    if not ru_q:
        continue
    
    ru_ci = ru_q.get('correctIndex', -1)
    ru_opts = ru_q.get('options', [])
    if not (0 <= ru_ci < len(ru_opts)):
        continue
    
    ru_correct = str(ru_opts[ru_ci])
    if not year_pat.match(ru_correct):
        continue  # Not a year question in RU
    
    # Found a year question - check EN
    en_ci = q.get('correctIndex', -1)
    en_opts = q.get('options', [])
    if not (0 <= en_ci < len(en_opts)):
        continue
    
    en_correct = str(en_opts[en_ci])
    if year_pat.match(en_correct):
        continue  # Already fixed
    
    # This one is still broken
    text = q['text']
    print(f"{qid}: ci={en_ci} correct='{en_correct}' text='{text[:100]}' opts={en_opts} RU_year={ru_correct}")