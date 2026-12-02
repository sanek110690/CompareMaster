import json

RU_Q = {
    "id": "q0532",
    "text": "Какое прозвище получил джазовый саксофонист Stan Getz за свой мягкий тон?",
    "options": [
        "The Sound",
        "The Voice",
        "The Groove",
        "The King"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Stan Getz получил прозвище «The Sound» благодаря своему мягкому бархатистому тону тенор-саксофона."
}

EN_Q = {
    "id": "q0532",
    "text": "What nickname did jazz saxophonist Stan Getz earn for his smooth tone?",
    "options": [
        "The Sound",
        "The Voice",
        "The Groove",
        "The King"
    ],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "jazz",
    "explanation": "Stan Getz earned the nickname 'The Sound' for his warm, velvety tenor saxophone tone."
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