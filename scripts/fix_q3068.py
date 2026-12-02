import json

RU_Q = {
    "id": "q3068",
    "text": "Каким природным явлением увлекалась Wendy Carlos, фотографируя его ещё с 1963 года?",
    "options": [
        "Северное сияние",
        "Солнечные затмения",
        "Грозы",
        "Радуги"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "electronic",
    "explanation": "Помимо музыки, Wendy Carlos увлекалась астрономией и сделала множество снимков солнечных затмений."
}

EN_Q = {
    "id": "q3068",
    "text": "Which natural phenomenon did Wendy Carlos passionately photograph since 1963?",
    "options": [
        "Northern lights",
        "Solar eclipses",
        "Thunderstorms",
        "Rainbows"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "electronic",
    "explanation": "Besides music, Wendy Carlos was an astronomy enthusiast and photographed many solar eclipses over the years."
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