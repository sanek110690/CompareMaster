import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'bad_q.txt'), 'w', encoding='utf-8')

# Search patterns
patterns = ['своим стилем', 'своим стилем и звучанием', 'музыкант известен', 
            'known for.*style', 'style and sound',
            'бас', 'bass', 'барабаны', 'drums', 'вокал', 'vocals', 'гитара', 'guitar']

# Check all packs
packs = [
    ('music-ru', os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json')),
    ('music-en', os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')),
    ('classic-ru', os.path.join(BASE, 'app', 'src', 'classic', 'assets', 'questions-ru.json')),
    ('classic-en', os.path.join(BASE, 'app', 'src', 'classic', 'assets', 'questions-en.json')),
    ('animals-ru', os.path.join(BASE, 'app', 'src', 'animals', 'assets', 'questions-ru.json')),
    ('animals-en', os.path.join(BASE, 'app', 'src', 'animals', 'assets', 'questions-en.json')),
    ('inventions-ru', os.path.join(BASE, 'app', 'src', 'inventions', 'assets', 'questions-ru.json')),
    ('inventions-en', os.path.join(BASE, 'app', 'src', 'inventions', 'assets', 'questions-en.json')),
    ('movies-ru', os.path.join(BASE, 'app', 'src', 'movies', 'assets', 'questions-ru.json')),
    ('movies-en', os.path.join(BASE, 'app', 'src', 'movies', 'assets', 'questions-en.json')),
    ('famous-ru', os.path.join(BASE, 'app', 'src', 'famous', 'assets', 'questions-ru.json')),
    ('famous-en', os.path.join(BASE, 'app', 'src', 'famous', 'assets', 'questions-en.json')),
]

for name, path in packs:
    if not os.path.exists(path):
        continue
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    for q in pack['questions']:
        text = q.get('text', '')
        opts = q.get('options', [])
        ci = q.get('correctIndex', -1)
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        expl = q.get('explanation', '')
        
        # Check for the specific pattern: question about musician but options are instruments
        lower_text = text.lower()
        lower_opts = [o.lower() for o in opts]
        
        # Count instrument options
        instruments = ['бас', 'барабаны', 'вокал', 'гитара', 'bass', 'drums', 'vocals', 'guitar', 'piano', 'keyboards']
        inst_count = sum(1 for o in lower_opts if o in instruments)
        
        if inst_count >= 4 or all(o in ['бас', 'барабаны', 'вокал', 'гитара'] for o in opts):
            out.write(f'\n{name} {q["id"]}:\n')
            out.write(f'  text: {text}\n')
            out.write(f'  ci={ci} correct="{correct}"\n')
            out.write(f'  opts: {opts}\n')
            out.write(f'  expl: {expl}\n')
        
        # Also check for questions with "своим стилем" or "style"
        if 'своим стилем' in lower_text or 'стилем и звучанием' in lower_text or 'known for.*style' in text:
            out.write(f'\n{name} {q["id"]} (STYLE Q):\n')
            out.write(f'  text: {text}\n')
            out.write(f'  ci={ci} correct="{correct}"\n')
            out.write(f'  opts: {opts}\n')
            out.write(f'  expl: {expl}\n')

out.close()
print('Done')