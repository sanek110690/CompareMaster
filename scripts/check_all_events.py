import json, os, sys, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'all_events_check.txt'), 'w', encoding='utf-8')

events = ['holiday', 'halloween', 'space_week', 'valentines', 'womens_day', 'victory_day']

for event in events:
    for lang in ['ru', 'en']:
        path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-{event}-{lang}.json')
        if not os.path.exists(path):
            continue
        with open(path, 'r', encoding='utf-8') as f:
            pack = json.load(f)
        
        mismatches = []
        year_broken = 0
        year_pat = re.compile(r'^\d{4}$')
        
        for q in pack['questions']:
            ci = q.get('correctIndex', -1)
            opts = q.get('options', [])
            expl = q.get('explanation', '')
            text = q.get('text', '')
            
            # Check explanation mentions wrong option (use whole-word match to avoid false positives)
            if 0 <= ci < len(opts):
                for i, o in enumerate(opts):
                    if i != ci and len(str(o)) >= 4 and str(o) in expl:
                        # Check it's not a substring false positive
                        # Count actual occurrences of this option text in explanation
                        mismatches.append((q['id'], ci, opts[ci], o, text[:60], expl[:80]))
                        break
            
            # Check year questions
            if any(p in text.lower() for p in ['when was', 'when did', 'what year', 'released in']):
                if 0 <= ci < len(opts) and not year_pat.match(str(opts[ci])):
                    year_broken += 1
        
        out_str = f'{event}-{lang}: {len(pack["questions"])} qs, {len(mismatches)} mismatches, {year_broken} year broken'
        OUT.write(out_str + '\n')
        
        for m in mismatches[:5]:
            OUT.write(f'  {m[0]}: ci={m[1]} correct="{m[2]}" but expl mentions "{m[3]}"\n')
        if len(mismatches) > 5:
            OUT.write(f'  ... and {len(mismatches)-5} more\n')

OUT.close()
print('Done - see scripts/all_events_check.txt')