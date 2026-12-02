import json

RU_Q = {
    "id": "q3477",
    "text": "Сколько получила Astrud Gilberto за запись The Girl from Ipanema в 1963 году?",
    "options": [
        "120 долларов",
        "5000 долларов",
        "100000 долларов",
        "1 миллион долларов"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Astrud Gilberto получила всего $120 за сессию The Girl from Ipanema — её имя даже не было на обложке альбома."
}

EN_Q = {
    "id": "q3477",
    "text": "How much did Astrud Gilberto earn for recording The Girl from Ipanema in 1963?",
    "options": [
        "$120",
        "$5,000",
        "$100,000",
        "$1 million"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Astrud Gilberto was paid only $120 for the session — her name wasn't even on the original album cover."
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