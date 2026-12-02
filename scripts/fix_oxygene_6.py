import json

batch = [
    {
        "id": "q0343",
        "ru": {
            "text": "Где Jean-Michel Jarre записал альбом Oxygène в 1976 году?",
            "options": ["В профессиональной студии", "На кухне своей квартиры", "В подвале театра", "В гараже"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Jarre оборудовал домашнюю студию на кухне в парижской квартире и записал альбом на 8-дорожечный магнитофон."
        },
        "en": {
            "text": "Where did Jean-Michel Jarre record the album Oxygène in 1976?",
            "options": ["In a professional studio", "In his apartment kitchen", "In a theater basement", "In a garage"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Jarre set up a home studio in his Paris apartment kitchen and recorded the album on an 8-track recorder."
        }
    },
    {
        "id": "q1511",
        "ru": {
            "text": "Какой небольшой лейбл первым выпустил альбом Oxygène?",
            "options": ["Polydor", "Disques Motors", "EMI", "Virgin"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Disques Motors выпустила Oxygène в декабре 1976 года — большинство крупных лейблов отказались от инструментальной электроники."
        },
        "en": {
            "text": "Which small label first released Oxygène?",
            "options": ["Polydor", "Disques Motors", "EMI", "Virgin"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Disques Motors released Oxygène in December 1976 — most major labels rejected instrumental electronic music."
        }
    },
    {
        "id": "q2044",
        "ru": {
            "text": "Чем Jarre закреплял кнопки драм-машины Korg Mini Pops для воспроизведения двух ритмов одновременно?",
            "options": ["Резинкой", "Скотчем", "Проволокой", "Клеем"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Jarre зафиксировал кнопки скотчем, чтобы два ритмических рисунка звучали одновременно — приём слышен в Oxygène Part IV."
        },
        "en": {
            "text": "What did Jarre use to hold down buttons on the Korg Mini Pops drum machine to play two rhythms at once?",
            "options": ["A rubber band", "Scotch tape", "Wire", "Glue"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Jarre taped down the buttons so two rhythm patterns played simultaneously — heard on Oxygène Part IV."
        }
    },
    {
        "id": "q4131",
        "ru": {
            "text": "Кто создал картину, ставшую обложкой Oxygène, которую Jarre купил до того, как записал альбом?",
            "options": ["Ханс Руди Гигер", "Michel Granger", "Сальвадор Дали", "Пабло Пикассо"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Jarre увидел работу Michel Granger на выставке в Париже в 1976 году и приобрёл её для оформления будущего альбома."
        },
        "en": {
            "text": "Who created the painting used as the Oxygène cover, bought by Jarre before recording the album?",
            "options": ["Hans Ruedi Giger", "Michel Granger", "Salvador Dalí", "Pablo Picasso"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Jarre saw Michel Granger's work at a Paris exhibition in 1976 and bought it for the future album's cover."
        }
    },
    {
        "id": "q4885",
        "ru": {
            "text": "Какой изношенный инструмент с неисправными клавишами использовал Jarre для записи Oxygène Part II?",
            "options": ["Синтезатор Moog", "Меллотрон", "Орган Hammond", "Клавесин"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Меллотрон Jarre был настолько старым, что большинство клавиш не работали, но он всё равно использовал его для Part II."
        },
        "en": {
            "text": "Which worn-out instrument with broken keys did Jarre use to record Oxygène Part II?",
            "options": ["Moog synthesizer", "Mellotron", "Hammond organ", "Harpsichord"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Jarre's Mellotron was so old that most keys didn't work, but he still used it for Part II."
        }
    },
    {
        "id": "q4922",
        "ru": {
            "text": "Какой британский радиоканал транслировал Oxygène целиком — редкая честь для электронного альбома?",
            "options": ["BBC Radio 1", "BBC Radio 2", "BBC Radio 3", "Classic FM"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "BBC Radio 1 поставила Oxygène целиком — до этого такой чести удостаивался только The Dark Side of the Moon Pink Floyd."
        },
        "en": {
            "text": "Which British radio station played Oxygène in full — a rare honor for an electronic album?",
            "options": ["BBC Radio 1", "BBC Radio 2", "BBC Radio 3", "Classic FM"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "BBC Radio 1 played Oxygène in its entirety — previously only Pink Floyd's Dark Side of the Moon had received that honor."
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