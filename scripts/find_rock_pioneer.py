import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'rock_pioneer.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    out.write(f'\n=== {lang} ===\n')
    
    # Find "pioneered the genre" / "стала пионером жанра" questions
    for q in pack['questions']:
        text = q.get('text', '')
        if 'пионером жанра' in text or 'pioneered' in text.lower():
            ci = q.get('correctIndex', -1)
            opts = q.get('options', [])
            correct = opts[ci] if 0 <= ci < len(opts) else '??'
            expl = q.get('explanation', '')
            out.write(f'\n{q["id"]}: ci={ci} correct="{correct}"\n')
            out.write(f'  text: {text}\n')
            out.write(f'  opts: {opts}\n')
            out.write(f'  expl: {expl}\n')

out.close()
print('Done')