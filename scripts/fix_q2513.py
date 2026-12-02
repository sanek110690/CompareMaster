import json

RU_Q = {
    "id": "q2513",
    "text": "В саундтрек какого фильма, получившего «Оскар» и «Золотую пальмовую ветвь», вошли песни Жобина и Винисиуса?",
    "options": [
        "Чёрный Орфей",
        "Центральный вокзал",
        "Город Бога",
        "Тропа славы"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Песни Jobim и Vinicius de Moraes вошли в фильм «Чёрный Орфей» (1959), получивший «Оскар» и «Золотую пальмовую ветвь»."
}

EN_Q = {
    "id": "q2513",
    "text": "Which Oscar- and Palme d'Or-winning film featured songs by Jobim and Vinicius de Moraes?",
    "options": [
        "Black Orpheus",
        "Central Station",
        "City of God",
        "The Way of Glory"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Songs by Jobim and Vinicius de Moraes appeared in Black Orpheus (1959), which won an Oscar and the Palme d'Or."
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