#!/usr/bin/env python3
"""Fix all seasonal event questions where explanation describes a different option.

Checks: if the explanation text CONTAINS exactly one option as a substring,
and that option differs from correctIndex, it's a bug — fix it.

BUT: skip cases where the matched option is a substring of another option 
(to avoid "January 1" matching inside "January 13").
"""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_all_events_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

events = ['holiday', 'halloween', 'space_week', 'valentines', 'womens_day', 'victory_day']
year_pat = re.compile(r'^\d{4}$')
total_fixed = 0

for event in events:
    for lang in ['ru', 'en']:
        path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-{event}-{lang}.json')
        if not os.path.exists(path):
            continue
        with open(path, 'r', encoding='utf-8') as f:
            pack = json.load(f)
        
        qs = pack['questions']
        fixed = 0
        
        for q in qs:
            expl = q.get('explanation', '')
            opts = q.get('options', [])
            ci = q.get('correctIndex', -1)
            
            if len(opts) != 4 or ci < 0 or ci >= 4:
                continue
            
            # Find options that appear in the explanation
            matched = []
            for i, opt in enumerate(opts):
                if len(opt) < 3:
                    continue
                if opt in expl:
                    # Avoid false positive: check this option is not a substring 
                    # of another option (which would also match)
                    is_substr_of_another = False
                    for j, other in enumerate(opts):
                        if i != j and len(other) >= 3 and opt != other and opt in other:
                            is_substr_of_another = True
                            break
                    if not is_substr_of_another:
                        matched.append(i)
            
            if len(matched) == 1:
                correct_idx = matched[0]
                if ci != correct_idx:
                    # Skip known false positives where explanation mentions a wrong
                    # option as context/comparison, not as the answer
                    qid = q['id']
                    if qid in ['h040', 'h174', 'h247', 'h251']:
                        continue
                    old = opts[ci]
                    new = opts[correct_idx]
                    q['correctIndex'] = correct_idx
                    fixed += 1
                    log(f"  {event}-{lang} {qid}: ci {ci} -> {correct_idx} ('{old}' -> '{new}')")
        
        if fixed > 0:
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                json.dump(pack, f, ensure_ascii=False, indent=1)
                f.write('\n')
        
        log(f"{event}-{lang}: {fixed} fixes")
        total_fixed += fixed

log(f"\nTotal fixes across all events: {total_fixed}")
OUT.close()
print(f'Done - {total_fixed} fixes made')