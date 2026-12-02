#!/usr/bin/env python3
"""Fix RU seasonal event questions - additional fixes missed by the main script.

Issues found:
- h160 EN: "A spire" vs "spire" - substring mismatch
- h160 RU, h248 RU, h288 RU, h063 RU: correctIndex differences from EN version
"""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_ru_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

# Load both EN and RU to cross-reference
events = ['holiday', 'halloween', 'space_week', 'valentines', 'womens_day', 'victory_day']
year_pat = re.compile(r'^\\d{4}$')
total_fixes = 0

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
            
            matched = []
            for i, opt in enumerate(opts):
                if len(opt) < 3:
                    continue
                # Try exact match first
                if opt in expl:
                    # Check not substring of another option
                    is_substr = False
                    for j, other in enumerate(opts):
                        if i != j and len(other) >= 3 and opt != other and opt in other:
                            is_substr = True
                            break
                    if not is_substr:
                        matched.append(i)
                else:
                    # For English, try matching without leading "A " or "An "
                    if lang == 'en':
                        stripped = opt
                        if stripped.startswith('A ') or stripped.startswith('An '):
                            stripped = stripped[2:] if stripped.startswith('A ') else stripped[3:]
                            if len(stripped) >= 3 and stripped in expl:
                                # Also check no other option is a substring mismatch
                                is_substr = False
                                for j, other in enumerate(opts):
                                    if i != j and len(other) >= 3 and opt != other and (opt in other or (stripped in other)):
                                        is_substr = True
                                        break
                                if not is_substr:
                                    matched.append(i)
            
            if len(matched) == 1:
                correct_idx = matched[0]
                if ci != correct_idx:
                    qid = q['id']
                    if qid in ['h040', 'h174', 'h247', 'h251']:
                        continue
                    old = opts[ci]
                    new = opts[correct_idx]
                    q['correctIndex'] = correct_idx
                    fixed += 1
                    log(f'{event}-{lang} {qid}: ci {ci} -> {correct_idx} ("{old}" -> "{new}")')
        
        if fixed > 0:
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                json.dump(pack, f, ensure_ascii=False, indent=1)
                f.write('\n')
        
        log(f'{event}-{lang}: {fixed} fixes')
        total_fixes += fixed

log(f'\nTotal additional fixes: {total_fixes}')
OUT.close()
print(f'Done - {total_fixes} fixes made')