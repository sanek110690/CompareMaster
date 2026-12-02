#!/usr/bin/env python3
"""Safe fix for all event questions - no broken newline params."""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_safe_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

events = ['holiday', 'halloween', 'space_week', 'valentines', 'womens_day', 'victory_day']
total = 0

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
                
                # Try full match
                if opt in expl:
                    is_substr = False
                    for j, other in enumerate(opts):
                        if i != j and len(other) >= 3 and opt != other and opt in other:
                            is_substr = True
                            break
                    if not is_substr:
                        matched.append(i)
                else:
                    # Try without "A " / "An " prefix
                    stripped = opt
                    if lang == 'en':
                        for prefix in ['A ', 'An ', 'The ']:
                            if stripped.startswith(prefix):
                                stripped2 = stripped[len(prefix):]
                                if len(stripped2) >= 3 and stripped2 in expl:
                                    is_substr = False
                                    for j, other in enumerate(opts):
                                        if i != j and len(other) >= 3 and opt != other and (opt in other or stripped2 in other):
                                            is_substr = True
                                            break
                                    if not is_substr:
                                        matched.append(i)
                                    break
            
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
            # Write to temp file first, then rename for safety
            tmp_path = path + '.tmp'
            with open(tmp_path, 'w', encoding='utf-8') as f:
                json.dump(pack, f, ensure_ascii=False, indent=1)
                f.write('\n')
            os.replace(tmp_path, path)
            # Verify
            with open(path, 'r', encoding='utf-8') as f:
                verify = json.load(f)
            log(f'  Verified: {len(verify["questions"])} questions')
        
        log(f'{event}-{lang}: {fixed} fixes')
        total += fixed

log(f'\nTotal: {total} fixes')
OUT.close()
print(f'Done - {total} fixes')