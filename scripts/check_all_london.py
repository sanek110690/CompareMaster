import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) 
out = open(os.path.join(BASE, 'scripts', 'all_london.txt'), 'w', encoding='utf-8')

# All question packs
packs = [
    ('classic', 'classic'),
    ('animals', 'animals'),
    ('inventions', 'inventions'),
    ('movies', 'movies'),
    ('music', 'music'),
    ('famous', 'famous'),
    ('holiday (main)', 'main'),
    ('halloween (main)', 'main'),
    ('space_week (main)', 'main'),
    ('valentines (main)', 'main'),
    ('womens_day (main)', 'main'),
    ('victory_day (main)', 'main'),
]

for label, folder in packs:
    base = os.path.join(BASE, 'app', 'src', folder, 'assets')
    if folder == 'main':
        for event in ['holiday', 'halloween', 'space_week', 'valentines', 'womens_day', 'victory_day']:
            for lang in ['ru', 'en']:
                path = os.path.join(base, f'questions-{event}-{lang}.json')
                if not os.path.exists(path):
                    continue
                with open(path, 'r', encoding='utf-8') as f:
                    pack = json.load(f)
                for q in pack['questions']:
                    text = q.get('text','')
                    opts = q.get('options',[])
                    ci = q.get('correctIndex',-1)
                    expl = q.get('explanation','')
                    correct = opts[ci] if 0 <= ci < len(opts) else '??'
                    
                    if any('london' in str(v).lower() or 'лондон' in str(v).lower() for v in [text]+opts+[expl]):
                        out.write(f'{event}-{lang}: {q["id"]}: ci={ci} correct="{correct}"\n')
                        out.write(f'  text: {text}\n')
                        out.write(f'  opts: {opts}\n')
                        out.write(f'  expl: {expl}\n\n')
    else:
        for lang in ['ru', 'en']:
            path = os.path.join(base, f'questions-{lang}.json')
            if not os.path.exists(path):
                continue
            with open(path, 'r', encoding='utf-8') as f:
                pack = json.load(f)
            for q in pack['questions']:
                text = q.get('text','')
                opts = q.get('options',[])
                ci = q.get('correctIndex',-1)
                expl = q.get('explanation','')
                correct = opts[ci] if 0 <= ci < len(opts) else '??'
                
                if any('london' in str(v).lower() or 'лондон' in str(v).lower() for v in [text]+opts+[expl]):
                    out.write(f'{label}-{lang}: {q["id"]}: ci={ci} correct="{correct}"\n')
                    out.write(f'  text: {text}\n')
                    out.write(f'  opts: {opts}\n')
                    out.write(f'  expl: {expl}\n\n')

out.close()
print('Done')