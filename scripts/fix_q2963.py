import json

RU_Q = {
    "id": "q2963",
    "text": "Какую профессию Антониу Карлос Жобим бросил ради музыкальной карьеры?",
    "options": [
        "Юрист",
        "Архитектор",
        "Врач",
        "Учитель"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Jobim учился на архитектора, но бросил после первого курса, чтобы посвятить себя музыке и созданию босса-новы."
}

EN_Q = {
    "id": "q2963",
    "text": "Which profession did Antônio Carlos Jobim abandon to pursue music?",
    "options": [
        "Lawyer",
        "Architect",
        "Doctor",
        "Teacher"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Jobim studied architecture but dropped out after his first year to dedicate himself to music and creating bossa nova."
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