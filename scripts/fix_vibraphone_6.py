import json

batch = [
    {
        "id": "q0617",
        "ru": {
            "text": "В какой стране появился вибрафон?",
            "options": ["Германия", "Великобритания", "США", "Франция"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Первые разработки вибрафана сделал Hermann Winterhoff из компании Leedy в США примерно в 1916 году."
        },
        "en": {
            "text": "In which country was the vibraphone invented?",
            "options": ["Germany", "United Kingdom", "USA", "France"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Hermann Winterhoff of the Leedy company developed early prototypes of the vibraphone in the USA around 1916."
        }
    },
    {
        "id": "q0805",
        "ru": {
            "text": "Какой механизм создаёт характерное пульсирующее звучание вибрафона?",
            "options": ["Пружинный резонатор", "Электромотор с вращающимися дисками", "Колеблющаяся мембрана", "Гидравлический насос"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Электромотор вращает диски внутри резонаторных трубок, периодически открывая и закрывая отверстия."
        },
        "en": {
            "text": "What mechanism creates the vibraphone's characteristic pulsating sound?",
            "options": ["Spring resonator", "Electric motor with rotating discs", "Oscillating membrane", "Hydraulic pump"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "An electric motor rotates discs inside resonator tubes, periodically opening and closing the holes."
        }
    },
    {
        "id": "q3106",
        "ru": {
            "text": "Для чего нужна педаль на вибрафоне?",
            "options": ["Для изменения высоты звука", "Для управления длительностью звучания нот", "Для переключения тональности", "Для регулировки громкости"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Педаль поднимает демпферную планку, позволяя нотам долго звучать; при отпускании планка глушит пластины."
        },
        "en": {
            "text": "What is the pedal on a vibraphone used for?",
            "options": ["Changing pitch", "Controlling note duration", "Switching keys", "Adjusting volume"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The pedal lifts the damper bar, letting notes ring; releasing it damps the bars."
        }
    },
    {
        "id": "q4278",
        "ru": {
            "text": "Какой композитор одним из первых использовал вибрафон в опере Lulu?",
            "options": ["Alban Berg", "Arnold Schoenberg", "Igor Stravinsky", "Béla Bartók"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Berg включил вибрафон в оперу Lulu в 1930-х; позже инструмент использовали Messiaen и Boulez."
        },
        "en": {
            "text": "Which composer was one of the first to use the vibraphone in the opera Lulu?",
            "options": ["Alban Berg", "Arnold Schoenberg", "Igor Stravinsky", "Béla Bartók"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Berg featured the vibraphone in Lulu in the 1930s; later Messiaen and Boulez also used it."
        }
    },
    {
        "id": "q4833",
        "ru": {
            "text": "Сколько палочек может одновременно использовать профессиональный вибрафонист?",
            "options": ["Две", "Три", "Четыре", "Шесть"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Профессионалы держат по две палочки в каждой руке, чтобы играть аккорды и сложные гармонии."
        },
        "en": {
            "text": "How many mallets can a professional vibraphonist use simultaneously?",
            "options": ["Two", "Three", "Four", "Six"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Professionals hold two mallets in each hand to play chords and complex harmonies."
        }
    },
    {
        "id": "q5104",
        "ru": {
            "text": "Кто популяризировал вибрафон записью Memories of You в 1930 году?",
            "options": ["Lionel Hampton", "Milt Jackson", "Red Norvo", "Gary Burton"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Hampton сыграл на вибрафоне с оркестром Louis Armstrong, познакомив широкую аудиторию с инструментом."
        },
        "en": {
            "text": "Who popularized the vibraphone with the 1930 recording of Memories of You?",
            "options": ["Lionel Hampton", "Milt Jackson", "Red Norvo", "Gary Burton"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Hampton played the vibraphone with Louis Armstrong's orchestra, introducing the instrument to a wide audience."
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