import json, re

en_path = 'app/src/music/assets/questions-en.json'

with open(en_path, 'r', encoding='utf-8') as f:
    en = json.load(f)

# The russian strings that leaked into options pool
fix_map = {
    'записали Balls to the Wall': 'Balls to the Wall (Accept)',
    'записали Mr Tambourine Man': 'Mr. Tambourine Man (The Byrds)',
    'записали Leftism': 'Leftism (Leftfield)',
    'записали Music for 18 Musicians': 'Music for 18 Musicians (Steve Reich)',
}

fixed = 0
for q in en['questions']:
    for i, opt in enumerate(q['options']):
        if opt in fix_map:
            q['options'][i] = fix_map[opt]
            fixed += 1

with open(en_path, 'w', encoding='utf-8') as f:
    json.dump(en, f, ensure_ascii=False, indent=2)

print(f'Исправлено опций: {fixed}')

# Verify no russian left
rus_left = sum(1 for q in en['questions'] if \
    bool(re.search(r'[а-яё]', q['text'], re.IGNORECASE)) or \
    bool(re.search(r'[а-яё]', ' '.join(q['options']), re.IGNORECASE)))
print(f'Осталось с русскими: {rus_left}')