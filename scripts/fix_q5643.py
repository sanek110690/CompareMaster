import json

RU_Q = {
    "id": "q5643",
    "text": "Где João Gilberto месяцами репетировал новое звучание, ставшее основой босса-новы?",
    "options": [
        "В подвале своего дома",
        "В ванной сестры",
        "На пляже Копакабана",
        "В джаз-клубе Рио"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Необычная акустика ванной комнаты в доме сестры в Диамантине помогла Жилберту найти свой тихий вокал и гитарную технику."
}

EN_Q = {
    "id": "q5643",
    "text": "Where did João Gilberto spend months perfecting the sound that became bossa nova?",
    "options": [
        "In his basement",
        "In his sister's bathroom",
        "On Copacabana beach",
        "In a Rio jazz club"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "The unusual acoustics of his sister's bathroom in Diamantina helped Gilberto develop his signature quiet vocals and guitar style."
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