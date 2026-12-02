import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'final_verify.txt'), 'w', encoding='utf-8')

events = ['holiday', 'halloween', 'space_week', 'valentines', 'womens_day', 'victory_day']

for event in events:
    for lang in ['ru', 'en']:
        path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-{event}-{lang}.json')
        if not os.path.exists(path):
            continue
        with open(path, 'r', encoding='utf-8') as f:
            pack = json.load(f)
        
        qs = pack['questions']
        
        # Count mismatches where explanation mentions wrong option
        mismatches = 0
        for q in qs:
            expl = q.get('explanation', '')
            opts = q.get('options', [])
            ci = q.get('correctIndex', -1)
            if 0 <= ci < len(opts):
                for i, o in enumerate(opts):
                    if i != ci and len(str(o)) >= 4 and str(o) in expl:
                        mismatches += 1
                        break
        
        # Count year questions with non-year correct answer
        year_broken = 0
        year_pat = re.compile(r'^\d{4}$')
        for q in qs:
            text = q.get('text', '').lower()
            if any(p in text for p in ['when was', 'when did', 'what year']):
                ci = q.get('correctIndex', -1)
                opts = q.get('options', [])
                if 0 <= ci < len(opts) and not year_pat.match(str(opts[ci])):
                    year_broken += 1
        
        ci_dist = Counter(q['correctIndex'] for q in qs)
        
        out.write(f'{event}-{lang}: {len(qs)} qs, {mismatches} mismatches, {year_broken} year broken, ci={dict(sorted(ci_dist.items()))}\n')
        
        # List specific mismatches
        if mismatches > 0:
            for q in qs:
                expl = q.get('explanation', '')
                opts = q.get('options', [])
                ci = q.get('correctIndex', -1)
                if 0 <= ci < len(opts):
                    for i, o in enumerate(opts):
                        if i != ci and len(str(o)) >= 4 and str(o) in expl:
                            out.write(f'  {q["id"]}: ci={ci} correct="{opts[ci]}" but expl mentions "{o}"\n')
                            break

out.close()
print('Done')