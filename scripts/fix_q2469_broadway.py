import json

RU_Q = {
    "id": "q2469",
    "text": "В каком бродвейском мюзикле Ricky Martin исполнил роль Мариуса в 1996 году?",
    "options": [
        "Кошки",
        "Призрак Оперы",
        "Отверженные",
        "Чикаго"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "pop",
    "explanation": "Ricky Martin сыграл Мариуса в бродвейской постановке мюзикла «Отверженные» (Les Misérables) в 1996 году."
}

EN_Q = {
    "id": "q2469",
    "text": "In which Broadway musical did Ricky Martin play Marius in 1996?",
    "options": [
        "Cats",
        "The Phantom of the Opera",
        "Les Misérables",
        "Chicago"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "pop",
    "explanation": "Ricky Martin played Marius in the Broadway production of Les Misérables in 1996."
}


def apply(path, new_q, label):
    data = json.load(open(path, encoding='utf-8'))
    qid = new_q['id']
    for i, q in enumerate(data['questions']):
        if q.get('id') == qid:
            data['questions'][i] = new_q
            break
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'{label}: replaced {qid}')

apply('app/src/music/assets/questions-ru.json', RU_Q, 'RU')
apply('app/src/music/assets/questions-en.json', EN_Q, 'EN')