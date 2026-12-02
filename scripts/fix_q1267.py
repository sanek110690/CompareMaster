import json

RU_Q = {
    "id": "q1267",
    "text": "Сколько самодельных альбомов записал Elliott Smith со своей школьной группой Stranger Than Fiction?",
    "options": [
        "Три",
        "Шесть",
        "Двенадцать",
        "Двадцать"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "В подростковом возрасте Smith записал со школьной группой Stranger Than Fiction шесть альбомов на кассеты."
}

EN_Q = {
    "id": "q1267",
    "text": "How many homemade albums did Elliott Smith record with his high school band Stranger Than Fiction?",
    "options": [
        "Three",
        "Six",
        "Twelve",
        "Twenty"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "As a teenager, Smith recorded six homemade cassette albums with his high school band Stranger Than Fiction."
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