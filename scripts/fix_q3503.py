import json

RU_Q = {
    "id": "q3503",
    "text": "Как появился знаменитый рифф песни Eagles Life in the Fast Lane?",
    "options": [
        "Дон Хенли написал его под утро",
        "Джо Уолш играл его во время разминки",
        "Гленн Фрай нашёл его в старой демозаписи",
        "Сессионный музыкант придумал в студии"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Joe Walsh разминался перед репетицией, Glenn Frey услышал рифф и настоял, чтобы он стал песней Eagles."
}

EN_Q = {
    "id": "q3503",
    "text": "How did the famous riff for Eagles' Life in the Fast Lane come about?",
    "options": [
        "Don Henley wrote it at dawn",
        "Joe Walsh was playing it during a warm-up",
        "Glenn Frey found it in an old demo",
        "A session musician came up with it in the studio"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Joe Walsh was warming up before rehearsal when Glenn Frey heard the riff and insisted it become an Eagles song."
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