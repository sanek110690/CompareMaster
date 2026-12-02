import json

RU_Q = {
    "id": "q1135",
    "text": "Почему песню Hotel California пришлось транспонировать в более низкую тональность?",
    "options": [
        "Гитара Дона Фелдера расстроилась",
        "Оригинальная тональность была слишком высокой для голоса Дона Хенли",
        "Джо Уолш не мог сыграть соло",
        "Продюсер потребовал сократить песню"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "Hotel California записывали в нескольких версиях, пока не нашли тональность си минор, удобную для вокала Don Henley."
}

EN_Q = {
    "id": "q1135",
    "text": "Why was Hotel California transposed to a lower key during recording?",
    "options": [
        "Don Felder's guitar went out of tune",
        "The original key was too high for Don Henley's voice",
        "Joe Walsh couldn't play the solo",
        "The producer wanted to shorten the song"
    ],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "Hotel California was recorded in several keys before settling on B minor, which suited Don Henley's vocals."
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