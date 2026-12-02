import os, json

BASE = r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack\animals_data'

def make_q(d, ru_text, ru_opts, ru_exp, en_text, en_opts, en_exp):
    return {'d': d,
            'ru': (ru_text, ru_opts, 0, ru_exp),
            'en': (en_text, en_opts, 0, en_exp)}

def write_file(filename, header, questions):
    out = [header]
    out.append('QUESTIONS = [')
    for i, q in enumerate(questions):
        comma = ',' if i < len(questions) - 1 else ''
        ru = q['ru']
        en = q['en']
        line = f'    {{"d": {q["d"]},'
        line += f'\n     "ru": ({json.dumps(ru[0], ensure_ascii=False)}, {json.dumps(ru[1], ensure_ascii=False)}, {ru[2]}, {json.dumps(ru[3], ensure_ascii=False)}),'
        line += f'\n     "en": ({json.dumps(en[0], ensure_ascii=False)}, {json.dumps(en[1], ensure_ascii=False)}, {en[2]}, {json.dumps(en[3], ensure_ascii=False)})}}{comma}'
        out.append(line)
    out.append(']')
    out.append('')
    with open(os.path.join(BASE, filename), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))
    print(f'Written {filename} with {len(questions)} questions')

print('Generator script ready')
