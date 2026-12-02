import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = open(os.path.join(BASE, 'scripts', 'bad_q_count.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Pattern 1: "музыкант ... стилем и звучанием" with instruments
    instruments_ru = {'бас', 'барабаны', 'вокал', 'гитара'}
    instruments_en = {'bass', 'drums', 'vocals', 'guitar'}
    
    template_qs = []
    for q in qs:
        text = q.get('text', '')
        opts = set(o.lower() for o in q.get('options', []))
        
        # Check if all options are instruments
        if opts == instruments_ru or opts == instruments_en:
            template_qs.append(q)
        # Also check the english pattern
        elif 'known for.*style' in text.lower() and opts == instruments_en:
            template_qs.append(q)
        elif 'своим стилем' in text.lower() and opts == instruments_ru:
            template_qs.append(q)
    
    out.write(f'{lang}: {len(template_qs)} template questions with instruments\n')
    
    # Show a few
    for q in template_qs[:5]:
        out.write(f'  {q["id"]}: text="{q["text"]}" opts={q["options"]} ci={q["correctIndex"]}\n')
        out.write(f'    expl: {q["explanation"]}\n')
    
    if len(template_qs) > 5:
        out.write(f'  ... and {len(template_qs)-5} more\n')

out.close()
print('Done')