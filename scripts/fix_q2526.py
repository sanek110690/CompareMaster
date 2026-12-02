import json

RU_Q = {
    "id": "q2526",
    "text": "Какой сборник Eagles стал первым альбомом, получившим платиновый сертификат RIAA?",
    "options": [
        "Hotel California",
        "Their Greatest Hits (1971–1975)",
        "Desperado",
        "The Long Run"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Сборник Their Greatest Hits (1971–1975) первым получил платиновый сертификат RIAA в феврале 1976 года."
}

EN_Q = {
    "id": "q2526",
    "text": "Which Eagles compilation was the first album to receive a RIAA platinum certification?",
    "options": [
        "Hotel California",
        "Their Greatest Hits (1971–1975)",
        "Desperado",
        "The Long Run"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "rock",
    "explanation": "Their Greatest Hits (1971–1975) was the first album ever certified platinum by the RIAA in February 1976."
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