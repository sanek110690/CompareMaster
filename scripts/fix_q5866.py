import json

RU_Q = {
    "id": "q5866",
    "text": "Где Wendy Carlos работала звукорежиссёром до того, как стала известным композитором?",
    "options": [
        "Abbey Road Studios",
        "Gotham Recording Studios",
        "Electric Lady Studios",
        "Sunset Sound Studios"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "В Gotham Recording Studios Carlos познакомилась с Robert Moog и стала одним из первых пользователей его синтезаторов."
}

EN_Q = {
    "id": "q5866",
    "text": "Where did Wendy Carlos work as a recording engineer before becoming a famous composer?",
    "options": [
        "Abbey Road Studios",
        "Gotham Recording Studios",
        "Electric Lady Studios",
        "Sunset Sound Studios"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "At Gotham Recording Studios, Carlos met Robert Moog and became one of the first customers of his synthesizers."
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