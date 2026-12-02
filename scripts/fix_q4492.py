import json

RU_Q = {
    "id": "q4492",
    "text": "С кем Антониу Карлос Жобим записал совместный альбом в 1967 году?",
    "options": [
        "Элла Фицджеральд",
        "Фрэнк Синатра",
        "Майлз Дэвис",
        "Луи Армстронг"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Frank Sinatra сам пригласил Jobim для совместного альбома Francis Albert Sinatra & Antônio Carlos Jobim в 1967 году."
}

EN_Q = {
    "id": "q4492",
    "text": "With whom did Antônio Carlos Jobim record a joint album in 1967?",
    "options": [
        "Ella Fitzgerald",
        "Frank Sinatra",
        "Miles Davis",
        "Louis Armstrong"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Frank Sinatra personally invited Jobim to record the collaborative album Francis Albert Sinatra & Antônio Carlos Jobim in 1967."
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