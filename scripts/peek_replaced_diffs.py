import json
d = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
qs = {q['id']: q for q in d['questions']}

for qid in ['q0191', 'q0721', 'q0933', 'q1618', 'q2853', 'q4413', 'q5354']:
    q = qs[qid]
    print(f'{qid}: diff={q["difficulty"]} — {q["text"][:70]}')