import json

RU_Q = {
    "id": "q4260",
    "text": "Почему João Gilberto прервал концерт в Hollywood Bowl в 2003 году?",
    "options": [
        "Забыл текст песен",
        "Остался недоволен микрофонами",
        "Потерял гитару",
        "Устал после перелёта"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "João Gilberto прервал выступление из-за качества микрофонов — для него звук был превыше всего, даже перед тысячами зрителей."
}

EN_Q = {
    "id": "q4260",
    "text": "Why did João Gilberto stop a concert at the Hollywood Bowl in 2003?",
    "options": [
        "He forgot the lyrics",
        "He was unhappy with the microphones",
        "He lost his guitar",
        "He was tired from the flight"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "João Gilberto stopped the show because he was unsatisfied with the microphone quality — sound was everything to him."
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