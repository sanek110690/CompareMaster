import json

batch = [
    {
        "id": "q1365",
        "ru": {
            "text": "Как первоначально должен был называться альбом Black Sabbath, вышедший как Paranoid?",
            "options": ["War Pigs", "Iron Man", "Master of Reality", "Heaven and Hell"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Альбом планировали назвать War Pigs, но американский лейбл настоял на Paranoid из-за войны во Вьетнаме."
        },
        "en": {
            "text": "What was Black Sabbath's album originally going to be called before becoming Paranoid?",
            "options": ["War Pigs", "Iron Man", "Master of Reality", "Heaven and Hell"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "The album was going to be called War Pigs, but the US label insisted on Paranoid due to the Vietnam War."
        }
    },
    {
        "id": "q2815",
        "ru": {
            "text": "Кто придумал гитарный рифф для песни Paranoid во время обеденного перерыва?",
            "options": ["Ozzy Osbourne", "Tony Iommi", "Geezer Butler", "Bill Ward"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "metal",
            "explanation": "Продюсер попросил группу дописать песню для альбома, и Iommi придумал рифф Paranoid за несколько минут."
        },
        "en": {
            "text": "Who came up with the guitar riff for Paranoid during a lunch break?",
            "options": ["Ozzy Osbourne", "Tony Iommi", "Geezer Butler", "Bill Ward"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "metal",
            "explanation": "The producer asked the band to write one more song, and Iommi came up with the Paranoid riff in minutes."
        }
    },
    {
        "id": "q3467",
        "ru": {
            "text": "Как первоначально называлась песня Black Sabbath, ставшая War Pigs?",
            "options": ["Walpurgis", "Black Sabbath", "The Wizard", "N.I.B."],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "War Pigs изначально называлась Walpurgis (Вальпургиева ночь), но Geezer Butler заменил мистический текст на антивоенный."
        },
        "en": {
            "text": "What was the original title of the Black Sabbath song that became War Pigs?",
            "options": ["Walpurgis", "Black Sabbath", "The Wizard", "N.I.B."],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "War Pigs was originally called Walpurgis; Geezer Butler replaced the mystical theme with an anti-war message."
        }
    },
    {
        "id": "q4039",
        "ru": {
            "text": "Какой персонаж НЕ был источником вдохновения для песни Black Sabbath Iron Man?",
            "options": ["Человек из будущего", "Супергерой Marvel", "Металлическое существо", "Мститель из металла"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Iron Man — история о человеке, вернувшемся из будущего металлическим существом, и не связана с комиксами Marvel."
        },
        "en": {
            "text": "Which character was NOT an inspiration for Black Sabbath's Iron Man?",
            "options": ["A man from the future", "A Marvel superhero", "A metallic being", "An avenger of metal"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Iron Man is about a man returning from the future as a metal being — it has nothing to do with Marvel comics."
        }
    },
    {
        "id": "q4148",
        "ru": {
            "text": "Какой эффект использовали для обработки вокала Ozzy в песне Black Sabbath Planet Caravan?",
            "options": ["Дисторшн", "Leslie", "Эхо", "Фланжер"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "metal",
            "explanation": "Голос Osbourne пропустили через роторный эффект Leslie, обычно применявшийся для органа, создав космическую атмосферу."
        },
        "en": {
            "text": "What effect was used on Ozzy's vocals in Black Sabbath's Planet Caravan?",
            "options": ["Distortion", "Leslie", "Echo", "Flanger"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "metal",
            "explanation": "Osbourne's voice was run through a Leslie rotary effect, normally used for organs, creating a cosmic atmosphere."
        }
    },
    {
        "id": "q4530",
        "ru": {
            "text": "Кем была модель на обложке альбома Paranoid?",
            "options": ["Участником группы", "Ассистентом фотографа", "Фанатом группы", "Случайным прохожим"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Моделью стал Roger Brown — помощник фотографа Marcus Keef, снятый в розовом костюме с мечом."
        },
        "en": {
            "text": "Who was the model on the cover of Black Sabbath's Paranoid?",
            "options": ["A band member", "The photographer's assistant", "A fan of the band", "A random passerby"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The model was Roger Brown, the photographer's assistant, photographed in a pink suit holding a sword."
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