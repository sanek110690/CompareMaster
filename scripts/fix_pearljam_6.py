import json

batch = [
    {
        "id": "q0435",
        "ru": {
            "text": "Как называлась Pearl Jam до смены названия?",
            "options": ["Green River", "Mookie Blaylock", "Mother Love Bone", "Temple of the Dog"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Группа выступала как Mookie Blaylock — в честь баскетболиста NBA; альбом Ten назван по номеру его майки."
        },
        "en": {
            "text": "What was Pearl Jam called before changing their name?",
            "options": ["Green River", "Mookie Blaylock", "Mother Love Bone", "Temple of the Dog"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "The band performed as Mookie Blaylock — after an NBA player; the album Ten is named after his jersey number."
        }
    },
    {
        "id": "q0989",
        "ru": {
            "text": "Сколько примерно длилась основная запись дебютного альбома Pearl Jam Ten?",
            "options": ["Неделя", "Около месяца", "Полгода", "Год"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Ten записали примерно за месяц в London Bridge Studios в Сиэтле в марте–апреле 1991 года."
        },
        "en": {
            "text": "How long did the main recording sessions for Pearl Jam's Ten take?",
            "options": ["A week", "About a month", "Six months", "A year"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Ten was recorded in about a month at London Bridge Studios in Seattle in March–April 1991."
        }
    },
    {
        "id": "q4314",
        "ru": {
            "text": "Кто записал ударные на дебютном альбоме Pearl Jam Ten, но вскоре покинул группу?",
            "options": ["Matt Cameron", "Dave Krusen", "Dave Abbruzzese", "Jack Irons"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Dave Krusen записал все партии ударных для Ten, но после сессий ушёл на лечение от алкогольной зависимости."
        },
        "en": {
            "text": "Who played drums on Pearl Jam's Ten but left the band soon after?",
            "options": ["Matt Cameron", "Dave Krusen", "Dave Abbruzzese", "Jack Irons"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Dave Krusen recorded all drum parts for Ten but left after the sessions for alcohol rehab."
        }
    },
    {
        "id": "q4390",
        "ru": {
            "text": "Какие бытовые предметы использовали для перкуссии в песне Pearl Jam Oceans?",
            "options": ["Ложки и чашки", "Перечница и огнетушитель", "Кастрюли и крышки", "Бутылки и стаканы"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "rock",
            "explanation": "Продюсер Tim Palmer добавил перкуссию, записанную с помощью перечницы и огнетушителя, при сведении."
        },
        "en": {
            "text": "Which household items were used for percussion on Pearl Jam's Oceans?",
            "options": ["Spoons and cups", "Pepper mill and fire extinguisher", "Pots and lids", "Bottles and glasses"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "rock",
            "explanation": "Producer Tim Palmer added percussion recorded with a pepper mill and fire extinguisher during mixing."
        }
    },
    {
        "id": "q4969",
        "ru": {
            "text": "Для какой песни с альбома Ten Pearl Jam отказались снимать официальный клип?",
            "options": ["Jeremy", "Even Flow", "Alive", "Black"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Eddie Vedder опасался, что клип превратит личную композицию Black в очередной телевизионный хит."
        },
        "en": {
            "text": "Which song from Ten did Pearl Jam refuse to make a music video for?",
            "options": ["Jeremy", "Even Flow", "Alive", "Black"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Eddie Vedder feared a video would turn the personal song Black into just another TV hit."
        }
    },
    {
        "id": "q1676",
        "ru": {
            "text": "Какую наивысшую позицию занял альбом Pearl Jam Ten в Billboard 200?",
            "options": ["1-е место", "2-е место", "5-е место", "10-е место"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Ten достиг 2-го места в Billboard 200 и разошёлся тиражом более 12 млн копий в США."
        },
        "en": {
            "text": "What was the highest position of Pearl Jam's Ten on the Billboard 200?",
            "options": ["No. 1", "No. 2", "No. 5", "No. 10"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Ten peaked at No. 2 on the Billboard 200 and sold over 12 million copies in the US."
        }
    }
]

def apply_file(path, lang_key):
    data = json.load(open(path, encoding='utf-8'))
    count = 0
    for item in batch:
        qid = item["id"]
        new_q = item[lang_key].copy()
        new_q["id"] = qid
        skip = False
        if lang_key == "en" and qid == "q1182":
            skip = True  # skip Pat Metheny question
        if skip:
            continue
        for i, q in enumerate(data['questions']):
            if q.get('id') == qid:
                data['questions'][i] = new_q
                count += 1
                break
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'{lang_key}: replaced {count} questions')

apply_file('app/src/music/assets/questions-ru.json', 'ru')
apply_file('app/src/music/assets/questions-en.json', 'en')