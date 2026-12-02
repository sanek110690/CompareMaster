import json

RU_Q = {
    "id": "q1968",
    "text": "Какую концепцию использовала Wendy Carlos в альбоме Sonic Seasonings 1972 года?",
    "options": [
        "Каждая сторона — одно время года",
        "Только звуки города",
        "Только классическая музыка",
        "Каждый трек — один час дня"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "В Sonic Seasonings Carlos посвятила каждую сторону пластинки одному времени года, смешав электронику с записями природы."
}

EN_Q = {
    "id": "q1968",
    "text": "What concept did Wendy Carlos use for her 1972 album Sonic Seasonings?",
    "options": [
        "Each side represents a season",
        "Only city sounds",
        "Only classical music",
        "Each track represents an hour of the day"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Carlos dedicated each side of Sonic Seasonings to a different season, blending electronics with nature recordings."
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