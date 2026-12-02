#!/usr/bin/env python3
"""Fix 'pioneer' template questions: reword to neutral phrasing."""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_pioneer_report.txt'), 'w', encoding='utf-8')

# RU: "Какая группа стала пионером жанра [genre]?" → "Какая группа играет [genre]?"
ru_pattern = re.compile(r'^Какая группа стала пионером жанра (.+?)\?$')
ru_repl = r'Какая группа играет \1?'

# EN: "Which band pioneered the [genre] genre?" → "Which band plays [genre]?"
en_pattern = re.compile(r'^Which band pioneered the (.+?) genre\?$')
en_repl = r'Which band plays \1?'

for lang, pattern, repl in [('ru', ru_pattern, ru_repl), ('en', en_pattern, en_repl)]:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    fixed = 0
    for q in pack['questions']:
        text = q.get('text', '')
        m = pattern.match(text)
        if m:
            q['text'] = pattern.sub(repl, text)
            fixed += 1
    
    OUT.write(f'{lang}: {fixed} questions fixed\n')
    
    if fixed > 0:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp, path)
    
    # Verify 
    remaining = 0
    for q in pack['questions']:
        text = q.get('text', '')
        if 'пионером жанра' in text or 'pioneered the' in text.lower():
            remaining += 1
            if remaining <= 3:
                OUT.write(f'  STILL PIONEER: {q["id"]}: "{text[:80]}"\n')
    
    OUT.write(f'  Remaining with "pioneer": {remaining}\n\n')

OUT.close()
print('Done')