import json

RU_Q = {
    "id": "q3646",
    "text": "Где Stan Getz и Charlie Byrd записали альбом Jazz Samba в 1962 году?",
    "options": [
        "В джаз-клубе Нью-Йорка",
        "В церкви в Вашингтоне",
        "На студии в Рио-де-Жанейро",
        "В концертном зале Лондона"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Jazz Samba записывали в здании унитарианской церкви All Souls в Вашингтоне благодаря отличной акустике."
}

EN_Q = {
    "id": "q3646",
    "text": "Where did Stan Getz and Charlie Byrd record the album Jazz Samba in 1962?",
    "options": [
        "At a New York jazz club",
        "In a Washington D.C. church",
        "At a studio in Rio de Janeiro",
        "At a London concert hall"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Jazz Samba was recorded at All Souls Unitarian Church in Washington, D.C. for its excellent acoustics."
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