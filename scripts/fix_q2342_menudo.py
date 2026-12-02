import json

# q2342: Ricky Martin — replace with Menudo fact
RU_Q = {
    "id": "q2342",
    "text": "В какой бой-бэнд попал Ricky Martin после трёх неудачных прослушиваний?",
    "options": [
        "NSYNC",
        "Menudo",
        "Backstreet Boys",
        "Take That"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "pop",
    "explanation": "Ricky Martin прошёл прослушивание в Menudo с четвёртой попытки в возрасте 12 лет и выступал в группе 5 лет."
}

EN_Q = {
    "id": "q2342",
    "text": "Which boy band did Ricky Martin join after three failed auditions?",
    "options": [
        "NSYNC",
        "Menudo",
        "Backstreet Boys",
        "Take That"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "pop",
    "explanation": "Ricky Martin passed his Menudo audition on the fourth try at age 12 and performed with the group for 5 years."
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