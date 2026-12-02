import json

RU_Q = {
    "id": "q3737",
    "text": "Какой подход Wendy Carlos использовала при создании саундтрека к фильму Tron в 1982 году?",
    "options": [
        "Только акустические инструменты",
        "Синтезаторы + живой оркестр",
        "Только шумовые эффекты",
        "Только джазовые импровизации"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "electronic",
    "explanation": "Carlos объединила электронные синтезаторы с живым симфоническим оркестром для футуристического звучания Tron."
}

EN_Q = {
    "id": "q3737",
    "text": "What approach did Wendy Carlos use for the Tron soundtrack in 1982?",
    "options": [
        "Only acoustic instruments",
        "Synthesizers combined with a live orchestra",
        "Only noise effects",
        "Only jazz improvisations"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "electronic",
    "explanation": "Carlos blended electronic synthesizers with a live symphony orchestra to create the futuristic sound of Tron."
}

def apply(path, new_q, label):
    data = json.load(open(path, encoding='utf-8'))
    for i, q in enumerate(data['questions']):
        if q.get('id') == new_q['id']:
            data['questions'][i] = new_q
            break
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'{label}: replaced {new_q["id"]}')

apply('app/src/music/assets/questions-ru.json', RU_Q, 'RU')
apply('app/src/music/assets/questions-en.json', EN_Q, 'EN')