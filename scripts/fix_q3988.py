import json

RU_Q = {
    "id": "q3988",
    "text": "Какую технику настройки Wendy Carlos исследовала в альбоме Beauty in the Beast?",
    "options": [
        "Квартовый строй",
        "Микротональную настройку",
        "Натуральный строй",
        "Равномерную темперацию"
    ],
    "correctIndex": 1,
    "difficulty": 4,
    "genre": "electronic",
    "explanation": "Carlos экспериментировала с микротональной музыкой, используя необычные настройки синтезаторов в Beauty in the Beast (1986)."
}

EN_Q = {
    "id": "q3988",
    "text": "What tuning technique did Wendy Carlos explore on the album Beauty in the Beast?",
    "options": [
        "Quartal tuning",
        "Microtonal tuning",
        "Just intonation",
        "Equal temperament"
    ],
    "correctIndex": 1,
    "difficulty": 4,
    "genre": "electronic",
    "explanation": "Carlos experimented with microtonal music, using unusual synthesizer tunings inspired by various cultural traditions."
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