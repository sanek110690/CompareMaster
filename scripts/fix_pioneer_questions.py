#!/usr/bin/env python3
"""Fix 'pioneer' template questions: reword to neutral phrasing.

'Какая группа стала пионером жанра [genre]?' → 'Какая группа играет [genre]?'
'Which band pioneered the [genre] genre?' → 'Which band plays [genre]?'
"""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_pioneer_report.txt'), 'w', encoding='utf-8')

for lang, ru_pat, en_pat in [
    ('ru', r'Какая группа стала пионером жанра (.+?)\?$', r'Какая группа играет \1?'),
    ('en', r'Which band pioneered the (.+?) genre\?$', r'Which band plays \1?'),
]:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    re_pat = re.compile(ru_pat if lang == 'ru' else en_pat[0] if isinstance(en_pat, tuple) else en_pat)
    # Actually let me be explicit
    
    if lang == 'ru':
        pattern = re.compile(r'Какая группа стала пионером жанра (.+?)\?$')
        replacement = r'Какая группа играет \1?'
    else:
        pattern = re.compile(r'Which band pioneered the (.+?) genre\?$')
        replacement = r'Which band plays \1?'
    
    fixed = 0
    for q in pack['questions']:
        text = q.get('text', '')
        new_text = pattern.sub(replacement, text)
        if new_text != text:
            q['text'] = new_text
            fixed += 1
    
    # Also handle rare variant: "Какой пионер соула записал..." — leave as-is
    OUT.write(f'{lang}: {fixed} questions fixed\n')
    
    if fixed > 0:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp, path)
    
    # Verify no remaining "pioneered" in questions
    remaining = 0
    for q in pack['questions']:
        text = q.get('text', '')
        if 'пионер' in text.lower() or 'pioneered' in text.lower():
            remaining += 1
            if remaining <= 3:
                OUT.write(f'  STILL PIONEER: {q["id"]}: "{text[:80]}"\n')
    
    OUT.write(f'  Remaining questions with "pioneer": {remaining}\n\n')

OUT.close()
print('Done')