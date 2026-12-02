import json

d = json.load(open('app/src/inventions/assets/questions-ru.json', encoding='utf-8'))

for qid in ['q312', 'q749', 'q108', 'q011']:
    q = next(x for x in d['questions'] if x['id'] == qid)
    print(f'{q["id"]}: {q["text"]}')
    print(f'  options: {q["options"]}')
    print(f'  ci={q["correctIndex"]}, text=[{q["options"][q["correctIndex"]]}]')
    print()