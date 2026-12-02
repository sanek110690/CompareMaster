import json

RU_Q = {
    "id": "q3933",
    "text": "Какие звуки Антониу Карлос Жобим включал в свой альбом Matita Perê в 1973 году?",
    "options": [
        "Городской шум Рио",
        "Пение бразильских птиц",
        "Звуки океанских волн",
        "Автомобильные гудки"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Jobim обожал природу и включил в альбом Matita Perê записи пения бразильских птиц, вплетённые в музыку."
}

EN_Q = {
    "id": "q3933",
    "text": "Which sounds did Antônio Carlos Jobim include in his 1973 album Matita Perê?",
    "options": [
        "Rio street noise",
        "Brazilian bird songs",
        "Ocean waves",
        "Car horns"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Jobim loved nature and wove recordings of Brazilian birds into the fabric of the songs on Matita Perê."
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