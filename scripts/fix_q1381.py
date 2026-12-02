import json

RU_Q = {
    "id": "q1381",
    "text": "На каком устройстве Elliott Smith слушал черновые миксы Either/Or, проверяя звучание вне студии?",
    "options": [
        "Виниловый проигрыватель",
        "Кассетный Walkman",
        "CD-плеер",
        "Автомагнитола"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Smith ходил по дому с Walkman, слушая черновики, чтобы понять, как Either/Or будет звучать за пределами студии."
}

EN_Q = {
    "id": "q1381",
    "text": "What device did Elliott Smith use to test rough mixes of Either/Or outside the studio?",
    "options": [
        "Record player",
        "Cassette Walkman",
        "CD player",
        "Car stereo"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Smith walked around with a Walkman listening to draft mixes to hear how Either/Or would sound beyond the studio."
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