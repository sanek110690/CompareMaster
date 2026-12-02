import json

RU_Q = {
    "id": "q5124",
    "text": "Какое место в Billboard Hot 100 заняла запись Desafinado Стэна Гетца и Чарли Бёрда?",
    "options": [
        "1-е",
        "15-е",
        "50-е",
        "100-е"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Desafinado поднялся до 15-го места в Billboard Hot 100 в 1962 году, прорвав босса-нову в США."
}

EN_Q = {
    "id": "q5124",
    "text": "What position did Stan Getz and Charlie Byrd's Desafinado reach on the Billboard Hot 100?",
    "options": [
        "1st",
        "15th",
        "50th",
        "100th"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Desafinado reached No. 15 on the Billboard Hot 100 in 1962, breaking bossa nova into the US market."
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