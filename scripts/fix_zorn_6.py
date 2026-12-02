import json

batch = [
    {
        "id": "q0188",
        "ru": {
            "text": "Музыку какого композитора переосмыслил John Zorn на альбоме The Big Gundown?",
            "options": ["Нино Рота", "Ennio Morricone", "Людвиг ван Бетховен", "Джон Кейдж"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Zorn радикально переосмыслил музыку Ennio Morricone — превратив знакомые мелодии вестернов в авангард."
        },
        "en": {
            "text": "Which composer's music did John Zorn reinterpret on The Big Gundown?",
            "options": ["Nino Rota", "Ennio Morricone", "Ludwig van Beethoven", "John Cage"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Zorn radically reimagined Morricone's music — turning familiar western themes into avant-garde experiments."
        }
    },
    {
        "id": "q2119",
        "ru": {
            "text": "Какой жанр фильма вдохновил название альбома John Zorn The Big Gundown?",
            "options": ["Нуар", "Спагетти-вестерн", "Научная фантастика", "Хоррор"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The Big Gundown — американское название спагетти-вестерна La resa dei conti (1966) Sergio Sollima."
        },
        "en": {
            "text": "What film genre inspired the title of John Zorn's The Big Gundown?",
            "options": ["Noir", "Spaghetti western", "Science fiction", "Horror"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The Big Gundown is the US title of Sergio Sollima's 1966 spaghetti western La resa dei conti."
        }
    },
    {
        "id": "q2452",
        "ru": {
            "text": "Сколько времени продолжались записи альбома The Big Gundown?",
            "options": ["Месяц", "Три месяца", "Около года", "Два года"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Материал записывали с сентября 1984 по сентябрь 1985 в нескольких нью-йоркских студиях."
        },
        "en": {
            "text": "How long did the recording of The Big Gundown take?",
            "options": ["A month", "Three months", "About a year", "Two years"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The material was recorded from September 1984 to September 1985 at several New York studios."
        }
    },
    {
        "id": "q2568",
        "ru": {
            "text": "Какой гитарист группы Living Colour участвовал в записи The Big Gundown?",
            "options": ["Vernon Reid", "Corey Glover", "Will Calhoun", "Doug Wimbish"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Vernon Reid сыграл на электрогитаре в композиции Metamorfosi."
        },
        "en": {
            "text": "Which Living Colour guitarist played on John Zorn's The Big Gundown?",
            "options": ["Vernon Reid", "Corey Glover", "Will Calhoun", "Doug Wimbish"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Vernon Reid played electric guitar on the track Metamorfosi."
        }
    },
    {
        "id": "q2660",
        "ru": {
            "text": "Какая авангардная вокалистка участвовала в записи композиции Metamorfosi на The Big Gundown?",
            "options": ["Diamanda Galás", "Meredith Monk", "Laurie Anderson", "Joan La Barbara"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Diamanda Galás исполнила экстремальную вокальную партию в интерпретации музыки Morricone."
        },
        "en": {
            "text": "Which avant-garde vocalist performed on the track Metamorfosi on The Big Gundown?",
            "options": ["Diamanda Galás", "Meredith Monk", "Laurie Anderson", "Joan La Barbara"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Diamanda Galás provided extreme vocals in the Morricone reinterpretation."
        }
    },
    {
        "id": "q4495",
        "ru": {
            "text": "Сколько бонусных треков добавили в 15-летнее переиздание The Big Gundown (2000)?",
            "options": ["Три", "Четыре", "Пять", "Шесть"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Лейбл Tzadik выпустил переиздание к 15-летию альбома, добавив 6 бонусных записей."
        },
        "en": {
            "text": "How many bonus tracks were added to the 15th anniversary reissue of The Big Gundown (2000)?",
            "options": ["Three", "Four", "Five", "Six"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Tzadik Records reissued the album for its 15th anniversary, adding 6 bonus tracks."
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