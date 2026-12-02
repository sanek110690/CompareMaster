import json

RU_Q = {
    "id": "q0380",
    "text": "Кто придумал знаменитое гитарное вступление песни Hotel California?",
    "options": [
        "Джо Уолш",
        "Дон Фелдер",
        "Гленн Фрай",
        "Тимоти Б. Шмит"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Don Felder импровизировал вступление на 12-струнной акустической гитаре у себя дома в Малибу и записал идею на магнитофон."
}

EN_Q = {
    "id": "q0380",
    "text": "Who came up with the famous guitar intro to the song Hotel California?",
    "options": [
        "Joe Walsh",
        "Don Felder",
        "Glenn Frey",
        "Timothy B. Schmit"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Don Felder improvised the intro on a 12-string acoustic guitar at his home in Malibu and recorded it on a four-track recorder."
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