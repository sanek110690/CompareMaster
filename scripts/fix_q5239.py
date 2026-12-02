import json

RU_Q = {
    "id": "q5239",
    "text": "Для какого фильма Стэнли Кубрика Wendy Carlos написала электронную партитуру, почти не попавшую в фильм?",
    "options": [
        "Заводной апельсин",
        "Сияние",
        "2001: Космическая одиссея",
        "Барри Линдон"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Carlos написала полноценную партитуру для «Сияния», но Кубрик использовал лишь небольшую её часть."
}

EN_Q = {
    "id": "q5239",
    "text": "For which Stanley Kubrick film did Wendy Carlos compose an electronic score that was mostly unused?",
    "options": [
        "A Clockwork Orange",
        "The Shining",
        "2001: A Space Odyssey",
        "Barry Lyndon"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Carlos wrote a full electronic score for The Shining, but Kubrick used only a small portion of it."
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