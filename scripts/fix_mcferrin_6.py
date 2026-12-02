import json

batch = [
    {
        "id": "q0512",
        "ru": {
            "text": "Чем заменены все инструменты в песне Bobby McFerrin Don't Worry, Be Happy?",
            "options": ["Синтезатором", "Голосом Макферрина", "Битбоксом", "Акустической гитарой"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "McFerrin записал несколько вокальных дорожек — бас, ритм, перкуссию, свист и мелодию — создав ансамбль голосом."
        },
        "en": {
            "text": "What replaced all instruments in Bobby McFerrin's Don't Worry, Be Happy?",
            "options": ["A synthesizer", "McFerrin's voice", "Beatboxing", "An acoustic guitar"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "McFerrin recorded multiple vocal tracks — bass, rhythm, percussion, whistling and melody — creating an entire ensemble with his voice."
        }
    },
    {
        "id": "q2259",
        "ru": {
            "text": "Изречение какого индийского мистика вдохновило название песни Don't Worry, Be Happy?",
            "options": ["Ошо", "Мехер Баба", "Сатья Саи Баба", "Рамакришна"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "McFerrin увидел фразу «Don't Worry, Be Happy» на плакате с изречением Meher Baba в квартире друзей."
        },
        "en": {
            "text": "Which Indian mystic's saying inspired the title of Don't Worry, Be Happy?",
            "options": ["Osho", "Meher Baba", "Sathya Sai Baba", "Ramakrishna"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "McFerrin saw the phrase 'Don't Worry, Be Happy' on a poster of Meher Baba's saying at his friends' apartment."
        }
    },
    {
        "id": "q2354",
        "ru": {
            "text": "Сколько времени Bobby McFerrin потратил на запись Don't Worry, Be Happy?",
            "options": ["Около часа", "Около трёх часов", "Один день", "Неделю"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "McFerrin записал 7 вокальных дорожек — бас, перкуссию, свист и вокал — примерно за три часа."
        },
        "en": {
            "text": "How long did Bobby McFerrin spend recording Don't Worry, Be Happy?",
            "options": ["About an hour", "About three hours", "One day", "A week"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "McFerrin recorded 7 vocal tracks — bass, percussion, whistling and vocals — in about three hours."
        }
    },
    {
        "id": "q3577",
        "ru": {
            "text": "В каком городе радиодиджей помог Don't Worry, Be Happy стать популярной?",
            "options": ["Лос-Анджелес", "Сан-Диего", "Сан-Франциско", "Нью-Йорк"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Лейбл Elektra не оценил песню, но диджей из Сан-Диего начал ставить её в эфир, и она стала хитом."
        },
        "en": {
            "text": "In which city did a radio DJ help make Don't Worry, Be Happy popular?",
            "options": ["Los Angeles", "San Diego", "San Francisco", "New York"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Elektra Records wasn't enthusiastic, but a San Diego DJ started playing it and the song became a hit."
        }
    },
    {
        "id": "q3603",
        "ru": {
            "text": "Какой рекорд установила Don't Worry, Be Happy в Billboard Hot 100?",
            "options": ["Стала первой а капелла-песней на №1", "Самая короткая песня-лидер", "Самая долгая песня на №1", "Первая инструментальная песня на №1"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "В сентябре 1988 года она стала первой полностью а капелла-композицией, возглавившей Billboard Hot 100."
        },
        "en": {
            "text": "What record did Don't Worry, Be Happy set on the Billboard Hot 100?",
            "options": ["First a cappella song to reach No. 1", "Shortest song to top the chart", "Longest-running No. 1", "First instrumental song at No. 1"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "In September 1988, it became the first fully a cappella song to top the Billboard Hot 100."
        }
    },
    {
        "id": "q4613",
        "ru": {
            "text": "Какой американский президент использовал песню Don't Worry, Be Happy в своей кампании без разрешения?",
            "options": ["Рональд Рейган", "Джордж Буш-старший", "Билл Клинтон", "Джордж Буш-младший"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "George H.W. Bush использовал песню в кампании 1988 года, и McFerrin публично дистанцировался от этого."
        },
        "en": {
            "text": "Which US president used Don't Worry, Be Happy in his campaign without permission?",
            "options": ["Ronald Reagan", "George H.W. Bush", "Bill Clinton", "George W. Bush"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "George H.W. Bush used the song in his 1988 campaign, and McFerrin publicly distanced himself from it."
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