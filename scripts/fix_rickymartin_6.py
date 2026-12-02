import json

batch = [
    # RU has these 4: q2901, q3786, q4133, q5720. Keep q4133.
    # EN has these 7: q1987, q2901, q3786, q3979, q4133, q5720, q5960. Keep q4133.
    # Replacing: RU q2901, q3786, q5720 = 3. EN q1987, q2901, q3786, q3979, q5720, q5960 = 6.
    # Total unique: q2901, q3786, q5720, q1987, q3979, q5960 = 6
    {
        "id": "q2901",
        "ru": {
            "text": "Сколько раз Ricky Martin проходил прослушивание в группу Menudo, прежде чем его взяли?",
            "options": ["Один", "Два", "Три", "Четыре"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Первые две попытки были неудачными из-за низкого роста, но на третьей его взяли в 1984 году."
        },
        "en": {
            "text": "How many times did Ricky Martin audition for Menudo before being accepted?",
            "options": ["Once", "Twice", "Three times", "Four times"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "The first two attempts failed due to his height, but he was accepted on the third try in 1984."
        }
    },
    {
        "id": "q3786",
        "ru": {
            "text": "Кого Ricky Martin сыграл на Бродвее в мюзикле Les Misérables?",
            "options": ["Жана Вальжана", "Жавера", "Мариуса", "Тенардье"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "В 1996 году Martin сыграл Marius в бродвейской постановке «Отверженных»."
        },
        "en": {
            "text": "Who did Ricky Martin play in the Broadway production of Les Misérables?",
            "options": ["Jean Valjean", "Javert", "Marius", "Thénardier"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "In 1996, Martin played Marius in the Broadway production of Les Misérables."
        }
    },
    {
        "id": "q5720",
        "ru": {
            "text": "Для какого чемпионата мира Ricky Martin записал песню La Copa de la Vida?",
            "options": ["ЧМ-1994 (США)", "ЧМ-1998 (Франция)", "ЧМ-2002 (Корея/Япония)", "ЧМ-2006 (Германия)"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "La Copa de la Vida стала официальным гимном чемпионата мира FIFA 1998 года во Франции."
        },
        "en": {
            "text": "Which World Cup did Ricky Martin record La Copa de la Vida for?",
            "options": ["1994 (USA)", "1998 (France)", "2002 (Korea/Japan)", "2006 (Germany)"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "La Copa de la Vida became the official anthem of the 1998 FIFA World Cup in France."
        }
    },
    {
        "id": "q1987",
        "ru": {
            "text": "Какую песню Ricky Martin исполнил на Grammy 24 февраля 1999 года, запустив «Latin Explosion»?",
            "options": ["Livin' la Vida Loca", "La Copa de la Vida", "She Bangs", "Maria"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Энергичное исполнение La Copa de la Vida на Grammy 1999 открыло американский рынок для волны латиноамериканских музыкантов."
        },
        "en": {
            "text": "Which song did Ricky Martin perform at the 1999 Grammys, sparking the 'Latin Explosion'?",
            "options": ["Livin' la Vida Loca", "La Copa de la Vida", "She Bangs", "Maria"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "His energetic performance of La Copa de la Vida at the 1999 Grammys opened the US market for Latin artists."
        }
    },
    {
        "id": "q3979",
        "ru": {
            "text": "В каком американском сериале Ricky Martin сыграл певца Miguel Morez?",
            "options": ["General Hospital", "The Bold and the Beautiful", "Days of Our Lives", "Santa Barbara"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "В 1994–1995 годах Martin играл Miguel Morez в мыльной опере General Hospital."
        },
        "en": {
            "text": "In which American TV series did Ricky Martin play singer Miguel Morez?",
            "options": ["General Hospital", "The Bold and the Beautiful", "Days of Our Lives", "Santa Barbara"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "In 1994–1995, Martin played Miguel Morez on the soap opera General Hospital."
        }
    },
    {
        "id": "q5960",
        "ru": {
            "text": "Сколько премий Grammy выиграл Ricky Martin?",
            "options": ["Одну", "Две", "Три", "Четыре"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "1999 — Best Latin Pop (Vuelve), 2016 — Best Latin Pop (A Quien Quiera Escuchar)."
        },
        "en": {
            "text": "How many Grammy awards has Ricky Martin won?",
            "options": ["One", "Two", "Three", "Four"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "1999 — Best Latin Pop (Vuelve), 2016 — Best Latin Pop (A Quien Quiera Escuchar)."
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