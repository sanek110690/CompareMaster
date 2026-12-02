import sys
sys.path.insert(0, 'tools/quiz_pack')
from quiz_data import geo_4, geo_5, geo_6, his_4, his_5, his_6, spo_4, spo_5, spo_6
from quiz_data import foo_4, foo_5, foo_6, tec_4, tec_5, tec_6

for name, module in [('geo_4', geo_4), ('geo_5', geo_5), ('geo_6', geo_6),
                      ('his_4', his_4), ('his_5', his_5), ('his_6', his_6),
                      ('spo_4', spo_4), ('spo_5', spo_5), ('spo_6', spo_6),
                      ('foo_4', foo_4), ('foo_5', foo_5), ('foo_6', foo_6),
                      ('tec_4', tec_4), ('tec_5', tec_5), ('tec_6', tec_6)]:
    questions = module.QUESTIONS
    for i, q in enumerate(questions):
        ru_text = q['ru'][0]
        ru_opts = q['ru'][1]
        ru_correct = q['ru'][2]
        en_text = q['en'][0]
        en_opts = q['en'][1]
        en_correct = q['en'][2]
        
        # Check for mismatched correctIndex
        if ru_correct != en_correct:
            print(f'{name}[{i}]: RU correct={ru_correct}, EN correct={en_correct}')
            print(f'  RU: {ru_text}')
            print(f'  EN: {en_text}')
        
        # Check for options > 60 chars
        for j, opt in enumerate(ru_opts):
            if len(opt) > 60:
                print(f'{name}[{i}]: RU opt[{j}] > 60 chars ({len(opt)}): "{opt}"')
                print(f'  RU text: {ru_text}')
        for j, opt in enumerate(en_opts):
            if len(opt) > 60:
                print(f'{name}[{i}]: EN opt[{j}] > 60 chars ({len(opt)}): "{opt}"')
                print(f'  EN text: {en_text}')
        
        # Check if question text doesn't end with ?./:!…
        ru_ends = ru_text[-1] if ru_text else ''
        en_ends = en_text[-1] if en_text else ''
        if ru_ends not in '?./:!…' and not ru_text.rstrip().endswith('?'):
            pass  # will check separately
        
        if 'теннис' in ru_text.lower() and 'Большой шлем' in ru_text and ru_ends not in '?./:!…).':
            print(f'{name}[{i}]: RU question text may not end properly: "{ru_text}"')
