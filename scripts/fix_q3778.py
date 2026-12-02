import json

RU_Q = {
    "id": "q3778",
    "text": "Сколько цифровых тембров создала Wendy Carlos для альбома Digital Moonscapes?",
    "options": [
        "Около 100",
        "Около 300",
        "Более 500",
        "Более 1000"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Carlos три года создавала более 500 цифровых тембров, чтобы симулировать оркестровое звучание на синтезаторах."
}

EN_Q = {
    "id": "q3778",
    "text": "How many digital timbres did Wendy Carlos create for her album Digital Moonscapes?",
    "options": [
        "About 100",
        "About 300",
        "Over 500",
        "Over 1000"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Carlos spent three years creating over 500 digital timbres to simulate an orchestral sound entirely with synthesizers."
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