import json

RU_Q = {
    "id": "q4921",
    "text": "На каком необычном инструменте сыграл Дон Хенли в песне Eagles Too Many Hands?",
    "options": [
        "Ситар",
        "Табла",
        "Колокольчики",
        "Ксилофон"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Don Henley сыграл на таблах — парных индийских барабанах — в песне Too Many Hands с альбома One of These Nights."
}

EN_Q = {
    "id": "q4921",
    "text": "Which unusual instrument did Don Henley play on the Eagles song Too Many Hands?",
    "options": [
        "Sitar",
        "Tabla",
        "Bells",
        "Xylophone"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Don Henley played tablas — paired Indian hand drums — on Too Many Hands from the One of These Nights album."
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