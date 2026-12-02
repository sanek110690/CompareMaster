import json

# q2455: Ricky Martin — replace with World Cup 1998 fact
RU_Q = {
    "id": "q2455",
    "text": "Какая песня Ricky Martin стала официальным гимном чемпионата мира по футболу 1998 года?",
    "options": [
        "Livin' la Vida Loca",
        "La Copa de la Vida",
        "She Bangs",
        "Maria"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "pop",
    "explanation": "La Copa de la Vida стала официальной песней ЧМ-1998; Ricky Martin исполнил её на финале турнира."
}

EN_Q = {
    "id": "q2455",
    "text": "Which Ricky Martin song became the official anthem of the 1998 FIFA World Cup?",
    "options": [
        "Livin' la Vida Loca",
        "The Cup of Life",
        "She Bangs",
        "Maria"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "pop",
    "explanation": "The Cup of Life (La Copa de la Vida) was the official song of the 1998 World Cup; Ricky Martin performed it at the final."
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