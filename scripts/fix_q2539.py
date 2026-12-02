import json

RU_Q = {
    "id": "q2539",
    "text": "Сколько микрофонов использовал João Gilberto при записи Chega de Saudade в 1958 году?",
    "options": [
        "Один — только для гитары",
        "Один — только для голоса",
        "Два — раздельно для голоса и гитары",
        "Три — для голоса, гитары и перкуссии"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "João Gilberto настоял на двух микрофонах: отдельно для голоса и для гитары, что сформировало звучание босса-новы."
}

EN_Q = {
    "id": "q2539",
    "text": "How many microphones did João Gilberto use when recording Chega de Saudade in 1958?",
    "options": [
        "One — for guitar only",
        "One — for voice only",
        "Two — separate for voice and guitar",
        "Three — for voice, guitar and percussion"
    ],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "João Gilberto insisted on two microphones: one for voice and one for guitar, shaping the signature bossa nova sound."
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