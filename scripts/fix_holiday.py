#!/usr/bin/env python3
"""Fix holiday questions with wrong correctIndex.

Strategy: explanation mentions exactly 1 option → set correctIndex to that option.
This catches φ-questions where the explanation clearly describes option[i] but
correctIndex points elsewhere.
"""

import json, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_holiday_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')
    try: print(msg)
    except: pass

fixed_total = 0

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-holiday-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    lang_fixed = 0
    
    for q in qs:
        expl = q.get('explanation', '')
        opts = q.get('options', [])
        ci = q.get('correctIndex', -1)
        
        if len(opts) != 4 or ci < 0 or ci >= 4:
            continue
        
        # Find which option the explanation mentions
        matched = []
        for i, opt in enumerate(opts):
            if len(opt) >= 3 and opt in expl:
                matched.append(i)
        
        if len(matched) == 1:
            correct_idx = matched[0]
            if ci != correct_idx:
                old_correct = opts[ci]
                new_correct = opts[correct_idx]
                q['correctIndex'] = correct_idx
                lang_fixed += 1
                log(f"  {lang} {q['id']}: ci {ci} -> {correct_idx} ('{old_correct}' -> '{new_correct}')")
    
    log(f"{lang}: {lang_fixed} fixes")
    fixed_total += lang_fixed
    
    # Save
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    
    # Verify
    remaining = 0
    for q in qs:
        expl = q.get('explanation', '')
        opts = q.get('options', [])
        ci = q.get('correctIndex', -1)
        if 0 <= ci < len(opts):
            for i, o in enumerate(opts):
                if i != ci and len(str(o)) >= 3 and str(o) in expl:
                    remaining += 1
                    if remaining <= 3:
                        log(f"    REMAINING: {q['id']}: ci={ci} correct='{opts[ci]}' but expl has '{o}'")
                    break
    
    log(f"  {lang}: remaining mismatches: {remaining}\n")

log(f"\nTotal fixes: {fixed_total}")
OUT.close()