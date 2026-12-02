import json

RU_Q = {
    "id": "q1506",
    "text": "Сколько месяцев Eagles записывали альбом The Long Run?",
    "options": [
        "3 месяца",
        "6 месяцев",
        "18 месяцев",
        "24 месяца"
    ],
    "correctIndex": 2,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "Из-за перфекционизма музыкантов запись альбома The Long Run растянулась на 18 месяцев."
}

EN_Q = {
    "id": "q1506",
    "text": "How many months did the Eagles spend recording the album The Long Run?",
    "options": [
        "3 months",
        "6 months",
        "18 months",
        "24 months"
    ],
    "correctIndex": 2,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "Due to the band's perfectionism, recording The Long Run stretched over 18 months."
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