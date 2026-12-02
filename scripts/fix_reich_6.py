import json

batch = [
    {
        "id": "q1036",
        "ru": {
            "text": "Сколько аккордов образуют основу произведения Steve Reich Music for 18 Musicians?",
            "options": ["Семь", "Одиннадцать", "Двадцать четыре", "Тридцать два"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "В начале звучит цикл из 11 аккордов, каждый из которых развивается в отдельном разделе, а в финале цикл возвращается."
        },
        "en": {
            "text": "How many chords form the foundation of Steve Reich's Music for 18 Musicians?",
            "options": ["Seven", "Eleven", "Twenty-four", "Thirty-two"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "An 11-chord cycle opens the piece, each chord becomes a separate section, and the cycle returns at the end."
        }
    },
    {
        "id": "q1350",
        "ru": {
            "text": "Что определяет продолжительность вокальных и духовых пульсаций в Music for 18 Musicians?",
            "options": ["Тактовый размер", "Дыхание исполнителей", "Темп метронома", "Указания дирижёра"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "electronic",
            "explanation": "Вокалисты и кларнетисты удерживают ноты на одном выдохе — дыхание становится частью ритмической структуры."
        },
        "en": {
            "text": "What determines the duration of vocal and wind pulses in Music for 18 Musicians?",
            "options": ["Time signature", "The performers' breath", "Metronome tempo", "Conductor's cues"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "electronic",
            "explanation": "Vocalists and clarinetists hold notes for one breath — breathing becomes part of the rhythmic structure."
        }
    },
    {
        "id": "q1390",
        "ru": {
            "text": "В каком нью-йоркском зале состоялась премьера Music for 18 Musicians в 1976 году?",
            "options": ["Carnegie Hall", "Town Hall", "Radio City Music Hall", "Lincoln Center"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Мировая премьера прошла 24 апреля 1976 года в Town Hall в Нью-Йорке."
        },
        "en": {
            "text": "At which New York venue did Music for 18 Musicians premiere in 1976?",
            "options": ["Carnegie Hall", "Town Hall", "Radio City Music Hall", "Lincoln Center"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "The world premiere took place on April 24, 1976 at Town Hall in New York."
        }
    },
    {
        "id": "q2774",
        "ru": {
            "text": "Сколько маримб предусмотрено партитурой Music for 18 Musicians?",
            "options": ["Одна", "Две", "Три", "Четыре"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Партитура предусматривает три маримбы, два ксилофона, вибрафон, четыре фортепиано, струнные, кларнеты и голоса."
        },
        "en": {
            "text": "How many marimbas are specified in the score of Music for 18 Musicians?",
            "options": ["One", "Two", "Three", "Four"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "The score calls for three marimbas, two xylophones, vibraphone, four pianos, strings, clarinets and voices."
        }
    },
    {
        "id": "q4137",
        "ru": {
            "text": "Какие инструменты лежат в основе звучания Music for 18 Musicians — электронные или акустические?",
            "options": ["Электронные", "Акустические", "Смешанные", "Только голоса"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Reich сознательно использовал только акустические инструменты; электроника — лишь микрофоны для усиления."
        },
        "en": {
            "text": "What type of instruments form the basis of Music for 18 Musicians — electronic or acoustic?",
            "options": ["Electronic", "Acoustic", "Mixed", "Voices only"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Reich deliberately used only acoustic instruments; electronics were limited to microphones for amplification."
        }
    },
    {
        "id": "q5467",
        "ru": {
            "text": "Какой знаменитый рок-музыкант включил Music for 18 Musicians в список 25 любимых альбомов?",
            "options": ["David Bowie", "Brian Eno", "Thom Yorke", "Trent Reznor"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "В 2003 году David Bowie назвал запись Reich одним из своих 25 любимых альбомов."
        },
        "en": {
            "text": "Which famous rock musician listed Music for 18 Musicians among his 25 favorite albums?",
            "options": ["David Bowie", "Brian Eno", "Thom Yorke", "Trent Reznor"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "In 2003, David Bowie named Reich's recording as one of his 25 favorite albums."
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