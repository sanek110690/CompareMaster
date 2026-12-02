import json

batch = [
    {
        "id": "q0052",
        "ru": {
            "text": "Что означает название группы Ensiferum?",
            "options": ["Железный воин", "Несущий меч", "Северный ветер", "Лесной дух"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Ensiferum — латинское слово «меченосец»; гитарист Markus Toivonen нашёл его в словаре."
        },
        "en": {
            "text": "What does the name Ensiferum mean?",
            "options": ["Iron warrior", "Sword-bearer", "Northern wind", "Forest spirit"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Ensiferum is Latin for 'sword-bearer'; guitarist Markus Toivonen found it in a Latin dictionary."
        }
    },
    {
        "id": "q1920",
        "ru": {
            "text": "Какой альбом финской группы Amorphis вдохновил Markus Toivonen на создание Ensiferum?",
            "options": ["Elegy", "Tales from the Thousand Lakes", "Tuonela", "Silent Waters"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Именно сочетание мелодичного метала и фольклорных мотивов Tales from the Thousand Lakes вдохновило Toivonen."
        },
        "en": {
            "text": "Which Amorphis album inspired Markus Toivonen to create Ensiferum?",
            "options": ["Elegy", "Tales from the Thousand Lakes", "Tuonela", "Silent Waters"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The blend of melodic metal and folk motifs on Tales from the Thousand Lakes inspired Toivonen."
        }
    },
    {
        "id": "q3042",
        "ru": {
            "text": "Сколько лет было басисту Jukka-Pekka Miettinen, когда он присоединился к Ensiferum?",
            "options": ["12 лет", "14 лет", "16 лет", "18 лет"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "После ухода басиста и барабанщика в 1998 году на бас взяли 14-летнего брата барабанщика."
        },
        "en": {
            "text": "How old was bassist Jukka-Pekka Miettinen when he joined Ensiferum?",
            "options": ["12", "14", "16", "18"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "After the bassist and drummer left in 1998, the drummer's 14-year-old brother was brought in on bass."
        }
    },
    {
        "id": "q3247",
        "ru": {
            "text": "Как называлось демо Ensiferum, привлёкшее внимание лейбла Spinefarm Records?",
            "options": ["Iron", "Hero in a Dream", "Battle Song", "Old Man"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Демо Hero in a Dream (1999) помогло группе получить контракт с Spinefarm Records."
        },
        "en": {
            "text": "What was the name of the Ensiferum demo that attracted Spinefarm Records?",
            "options": ["Iron", "Hero in a Dream", "Battle Song", "Old Man"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The demo Hero in a Dream (1999) helped the band secure a deal with Spinefarm Records."
        }
    },
    {
        "id": "q4859",
        "ru": {
            "text": "На каком традиционном финском инструменте сыграла Marita Toivonen на дебютном альбоме Ensiferum?",
            "options": ["Йоухикко", "Кантеле", "Хармонь", "Торхи"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Marita Toivonen исполнила партию на кантеле — традиционном финском струнном щипковом инструменте."
        },
        "en": {
            "text": "Which traditional Finnish instrument did Marita Toivonen play on Ensiferum's debut album?",
            "options": ["Youhikko", "Kantele", "Harmony", "Torvi"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Marita Toivonen played the kantele — a traditional Finnish plucked string instrument."
        }
    },
    {
        "id": "q5083",
        "ru": {
            "text": "Какую группу основал бывший вокалист Ensiferum Jari Mäenpää после ухода?",
            "options": ["Norther", "Wintersun", "Kalmah", "Children of Bodom"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Jari Mäenpää покинул Ensiferum в 2004 году, чтобы сосредоточиться на собственном проекте Wintersun."
        },
        "en": {
            "text": "Which band did former Ensiferum vocalist Jari Mäenpää found after leaving?",
            "options": ["Norther", "Wintersun", "Kalmah", "Children of Bodom"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Jari Mäenpää left Ensiferum in 2004 to focus on his own project Wintersun."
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