import json

batch = [
    {
        "id": "q0481",
        "ru": {
            "text": "Какое имя носил Sun Ra при рождении?",
            "options": ["Джон Колтрейн", "Герман Блаунт", "Майлз Дэвис", "Орнетт Коулман"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Sun Ra родился как Herman Poole Blount в Бирмингеме, Алабама, и в 1952 году официально сменил имя на Le Sony'r Ra."
        },
        "en": {
            "text": "What was Sun Ra's birth name?",
            "options": ["John Coltrane", "Herman Blount", "Miles Davis", "Ornette Coleman"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Sun Ra was born Herman Poole Blount in Birmingham, Alabama, and legally changed his name to Le Sony'r Ra in 1952."
        }
    },
    {
        "id": "q2018",
        "ru": {
            "text": "В оркестре какого джазмена Sun Ra работал пианистом и аранжировщиком?",
            "options": ["Дюк Эллингтон", "Каунт Бейси", "Флетчер Хендерсон", "Бенни Гудмен"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "В 1946–1947 годах Sun Ra работал пианистом и аранжировщиком в оркестре Fletcher Henderson."
        },
        "en": {
            "text": "Which jazz musician's big band did Sun Ra work for as a pianist and arranger?",
            "options": ["Duke Ellington", "Count Basie", "Fletcher Henderson", "Benny Goodman"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "In 1946–1947, Sun Ra worked as a pianist and arranger for Fletcher Henderson's orchestra."
        }
    },
    {
        "id": "q2282",
        "ru": {
            "text": "Как назывался независимый лейбл, на котором Sun Ra выпускал свои пластинки?",
            "options": ["Blue Note", "Saturn Records", "Impulse!", "ECM"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "В 1950-х Sun Ra основал Saturn Records и одним из первых джазменов начал выпускать пластинки на собственном лейбле."
        },
        "en": {
            "text": "What was the name of Sun Ra's independent record label?",
            "options": ["Blue Note", "Saturn Records", "Impulse!", "ECM"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "In the 1950s Sun Ra founded Saturn Records, becoming one of the first jazz musicians to release records on his own label."
        }
    },
    {
        "id": "q2607",
        "ru": {
            "text": "Как назывался главный ансамбль Sun Ra?",
            "options": ["Orchestra", "Arkestra", "Big Band", "Ensemble"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "Коллектив Sun Ra назывался Arkestra — обычно Myth Science Arkestra или Solar Arkestra."
        },
        "en": {
            "text": "What was Sun Ra's main ensemble called?",
            "options": ["Orchestra", "Arkestra", "Big Band", "Ensemble"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "Sun Ra's ensemble was called the Arkestra — often the Myth Science Arkestra or Solar Arkestra."
        }
    },
    {
        "id": "q2713",
        "ru": {
            "text": "Какой тип инструментов Sun Ra одним из первых внедрил в джазовые ансамбли?",
            "options": ["Синтезаторы", "Электронные клавишные", "Электрогитары", "Драм-машины"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Уже в 1956 году Arkestra использовала электрическое пианино, клавиолин и электрическую челесту."
        },
        "en": {
            "text": "Which type of instrument was Sun Ra among the first to introduce into jazz ensembles?",
            "options": ["Synthesizers", "Electric keyboards", "Electric guitars", "Drum machines"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "As early as 1956, the Arkestra used electric piano, Clavioline and electric celesta."
        }
    },
    {
        "id": "q3492",
        "ru": {
            "text": "Сколько часов могли продолжаться репетиции Sun Ra с Arkestra?",
            "options": ["4 часа", "8 часов", "12 часов", "24 часа"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Sun Ra был настолько требователен, что репетиции порой длились по 12 часов, начинаясь в 4 утра."
        },
        "en": {
            "text": "How many hours could Sun Ra's rehearsals with the Arkestra last?",
            "options": ["4 hours", "8 hours", "12 hours", "24 hours"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Sun Ra was so demanding that rehearsals could last up to 12 hours, sometimes starting at 4 AM."
        }
    },
    {
        "id": "q3908",
        "ru": {
            "text": "В какую страну Sun Ra впервые привёз Arkestra в 1971 году?",
            "options": ["Бразилия", "Япония", "Египет", "Франция"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "В 1971 году Arkestra выступала в Каире и Гелиополисе — это был первый выезд коллектива в Египет."
        },
        "en": {
            "text": "Which country did Sun Ra first take the Arkestra to in 1971?",
            "options": ["Brazil", "Japan", "Egypt", "France"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "In 1971 the Arkestra performed in Cairo and Heliopolis — the ensemble's first visit to Egypt."
        }
    },
    {
        "id": "q4735",
        "ru": {
            "text": "Какую почётную награду Sun Ra получил в 1982 году?",
            "options": ["Grammy Lifetime Achievement", "NEA Jazz Master", "DownBeat Hall of Fame", "Pulitzer Prize"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "В 1982 году Sun Ra стал NEA Jazz Master — одной из самых престижных американских наград за вклад в джаз."
        },
        "en": {
            "text": "Which prestigious award did Sun Ra receive in 1982?",
            "options": ["Grammy Lifetime Achievement", "NEA Jazz Master", "DownBeat Hall of Fame", "Pulitzer Prize"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "In 1982 Sun Ra was named an NEA Jazz Master — one of America's highest honors for jazz contribution."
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