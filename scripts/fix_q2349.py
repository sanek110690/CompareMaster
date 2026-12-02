import json

RU_Q = {
    "id": "q2349",
    "text": "Какое устройство использовала Wendy Carlos для создания электронного подобия хорового пения в фильме «Заводной апельсин»?",
    "options": [
        "Секвенсор",
        "Вокодер",
        "Драм-машина",
        "Сэмплер"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Carlos экспериментировала с ранним вокодером, чтобы синтезатор мог воспроизводить подобие человеческого пения для Девятой симфонии."
}

EN_Q = {
    "id": "q2349",
    "text": "Which device did Wendy Carlos use to create electronic vocal-like sounds for A Clockwork Orange?",
    "options": [
        "Sequencer",
        "Vocoder",
        "Drum machine",
        "Sampler"
    ],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Carlos experimented with an early vocoder to make the synthesizer produce vocal-like sounds for Beethoven's Ninth Symphony."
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