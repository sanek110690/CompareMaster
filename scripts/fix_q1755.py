import json

RU_Q = {
    "id": "q1755",
    "text": "Почему Wendy Carlos записывала партии Баха по отдельности для Switched-On Bach?",
    "options": [
        "У неё не было нотной записи",
        "Синтезатор Moog мог играть только одну ноту за раз",
        "Она не умела читать партитуры",
        "Студийный бюджет позволял только один дубль"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Moog был монофоническим — Carlos записывала партии на восьмидорожечный магнитофон и накладывала их друг на друга."
}

EN_Q = {
    "id": "q1755",
    "text": "Why did Wendy Carlos record Bach's parts separately for Switched-On Bach?",
    "options": [
        "She didn't have the sheet music",
        "The Moog synthesizer could only play one note at a time",
        "She couldn't read scores",
        "The studio budget allowed only one take"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "The Moog was monophonic — Carlos recorded parts on an 8-track recorder and layered them together."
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