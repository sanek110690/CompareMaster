import json

RU_Q = {
    "id": "q3623",
    "text": "Почему Eagles не стали сокращать Hotel California, хотя песня длилась более 6 минут?",
    "options": [
        "Песня уже звучала по радио без сокращений",
        "Группа решила оставить полную версию",
        "Продюсер потерял мастер-ленту",
        "Дон Хенли отказался перезаписывать вокал"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "Eagles оставили полную версию, и шестиминутный сингл неожиданно стал хитом №1 в США."
}

EN_Q = {
    "id": "q3623",
    "text": "Why didn't the Eagles cut Hotel California shorter for radio, despite it being over 6 minutes?",
    "options": [
        "It was already getting radio play uncut",
        "The band decided to keep the full version",
        "The producer lost the master tape",
        "Don Henley refused to re-record the vocals"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "The Eagles kept the full version, and the six-minute single unexpectedly became a No. 1 hit in the US."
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