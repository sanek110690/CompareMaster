import json

batch = [
    {
        "id": "q1351",
        "ru": {
            "text": "Какой исторический рекорд установил дебютный альбом Big Pun Capital Punishment?",
            "options": ["Первый двойной альбом в хип-хопе", "Первый платиновый альбом сольного латиноамериканского рэпера", "Самый продаваемый хип-хоп-альбом 1998 года", "Первый альбом без цензуры"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Capital Punishment стал первым альбомом сольного латиноамериканского рэпера, получившим платину �� США."
        },
        "en": {
            "text": "What historic record did Big Pun's debut album Capital Punishment set?",
            "options": ["First double album in hip-hop", "First platinum album by a solo Latino rapper", "Best-selling hip-hop album of 1998", "First uncensored album"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Capital Punishment was the first album by a solo Latino rapper to achieve platinum certification in the US."
        }
    },
    {
        "id": "q2678",
        "ru": {
            "text": "Кто из Wu-Tang Clan спродюсировал трек Big Pun Tres Leches (Triboro Trilogy)?",
            "options": ["RZA", "Method Man", "Ol' Dirty Bastard", "GZA"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "RZA спродюсировал Tres Leches, в котором также участвовали Prodigy (Mobb Deep) и Inspectah Deck."
        },
        "en": {
            "text": "Which Wu-Tang Clan member produced Big Pun's Tres Leches (Triboro Trilogy)?",
            "options": ["RZA", "Method Man", "Ol' Dirty Bastard", "GZA"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "RZA produced Tres Leches, which also featured Prodigy (Mobb Deep) and Inspectah Deck."
        }
    },
    {
        "id": "q3455",
        "ru": {
            "text": "Чью песню семплировал Big Pun в хите Still Not a Player?",
            "options": ["Brenda Russell — A Little Bit of Love", "Luther Vandross — Never Too Much", "Stevie Wonder — Ribbon in the Sky", "Anita Baker — Sweet Love"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "В треке использован фрагмент A Little Bit of Love Brenda Russell; в записи участвовал R&B-вокалист Joe."
        },
        "en": {
            "text": "Whose song did Big Pun sample on the hit Still Not a Player?",
            "options": ["Brenda Russell — A Little Bit of Love", "Luther Vandross — Never Too Much", "Stevie Wonder — Ribbon in the Sky", "Anita Baker — Sweet Love"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "The track samples Brenda Russell's A Little Bit of Love; R&B singer Joe also appears."
        }
    },
    {
        "id": "q4306",
        "ru": {
            "text": "Какой участник The Roots записал трек Super Lyrical вместе с Big Pun?",
            "options": ["Questlove", "Black Thought", "Malik B.", "Captain Kirk"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Big Pun читает вместе с Black Thought из The Roots; также задействованы Canibus и фрагмент Notorious B.I.G."
        },
        "en": {
            "text": "Which member of The Roots recorded Super Lyrical with Big Pun?",
            "options": ["Questlove", "Black Thought", "Malik B.", "Captain Kirk"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Big Pun raps with Black Thought of The Roots; Canibus and a Notorious B.I.G. fragment also appear."
        }
    },
    {
        "id": "q4898",
        "ru": {
            "text": "Какой альбом победил Capital Punishment в номинации Grammy за лучший рэп-альбом 1999 года?",
            "options": ["The Miseducation of Lauryn Hill", "Vol. 2... Hard Knock Life — Jay-Z", "Aquemini — OutKast", "400 Degreez — Juvenile"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Jay-Z с Vol. 2... Hard Knock Life победил; Capital Punishment был номинирован."
        },
        "en": {
            "text": "Which album beat Capital Punishment for Best Rap Album at the 1999 Grammys?",
            "options": ["The Miseducation of Lauryn Hill", "Vol. 2... Hard Knock Life — Jay-Z", "Aquemini — OutKast", "400 Degreez — Juvenile"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Jay-Z's Vol. 2... Hard Knock Life won; Capital Punishment was nominated."
        }
    },
    {
        "id": "q5256",
        "ru": {
            "text": "Какую позицию Capital Punishment занял в Billboard 200?",
            "options": ["Первое место", "Третье место", "Пятое место", "Десятое место"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Альбом достиг №5 в Billboard 200 и №1 в Top R&B Albums, удерживая его две недели."
        },
        "en": {
            "text": "What position did Capital Punishment reach on the Billboard 200?",
            "options": ["No. 1", "No. 3", "No. 5", "No. 10"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "The album peaked at No. 5 on the Billboard 200 and No. 1 on Top R&B Albums for two weeks."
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