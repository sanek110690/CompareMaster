import json

RU_Q = {
    "id": "q1106",
    "text": "Аккомпанирующим составом какой певицы первоначально были участники Eagles?",
    "options": [
        "Кэрол Кинг",
        "Джони Митчелл",
        "Линда Ронстадт",
        "Арета Франклин"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Гленн Фрай, Дон Хенли и другие познакомились и сыгрались во время гастролей с Linda Ronstadt в 1971 году."
}

EN_Q = {
    "id": "q1106",
    "text": "Which singer did the future Eagles members originally back as a band?",
    "options": [
        "Carole King",
        "Joni Mitchell",
        "Linda Ronstadt",
        "Aretha Franklin"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Glenn Frey, Don Henley and others met and played together while touring with Linda Ronstadt in 1971."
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