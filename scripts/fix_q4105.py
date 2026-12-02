import json

RU_Q = {
    "id": "q4105",
    "text": "В какой студии Eagles записали свой дебютный альбом за две недели?",
    "options": [
        "Abbey Road (Лондон)",
        "Olympic Studios (Лондон)",
        "Sunset Sound (Лос-Анджелес)",
        "Electric Lady (Нью-Йорк)"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Дебютный альбом Eagles записали за 2 недели в Olympic Studios с продюсером Glyn Johns, использовав всего 3 микрофона для барабанов."
}

EN_Q = {
    "id": "q4105",
    "text": "In which studio did the Eagles record their debut album in just two weeks?",
    "options": [
        "Abbey Road (London)",
        "Olympic Studios (London)",
        "Sunset Sound (Los Angeles)",
        "Electric Lady (New York)"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "The Eagles recorded their debut album in just 2 weeks at Olympic Studios with producer Glyn Johns using only 3 microphones for drums."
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