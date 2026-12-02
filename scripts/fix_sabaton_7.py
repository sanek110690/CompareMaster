import json

batch = [
    {
        "id": "q1162",
        "ru": {
            "text": "Какой древний трактат вдохновил структуру альбома Sabaton The Art of War?",
            "options": ["«Государь» Макиавелли", "«Искусство войны» Сунь-цзы", "«Тактика» Энея", "«Записки о галльской войне»"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Структура альбома основана на 13 главах трактата Сунь-цзы «Искусство войны», каждая связана с историческим эпизодом."
        },
        "en": {
            "text": "Which ancient treatise inspired the structure of Sabaton's album The Art of War?",
            "options": ["The Prince by Machiavelli", "The Art of War by Sun Tzu", "Tactics by Aeneas", "Commentaries on the Gallic War"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "The album is structured around the 13 chapters of Sun Tzu's The Art of War, each tied to a historical event."
        }
    },
    {
        "id": "q1559",
        "ru": {
            "text": "Какую битву прославляет песня Sabaton 40:1?",
            "options": ["Битву при Вердене", "Битву при Визне", "Битву за Британию", "Сталинградскую битву"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "40:1 о битве при Визне (1939): ~350–720 польских защитников несколько дней держались против превосходящих немецких сил."
        },
        "en": {
            "text": "Which battle is celebrated in Sabaton's song 40:1?",
            "options": ["Battle of Verdun", "Battle of Wizna", "Battle of Britain", "Battle of Stalingrad"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "40:1 is about the Battle of Wizna (1939): ~350–720 Polish defenders held out for days against overwhelming German forces."
        }
    },
    {
        "id": "q2395",
        "ru": {
            "text": "Какую дивизию прославляет песня Sabaton Ghost Division?",
            "options": ["1-ю танковую", "7-ю танковую «Призрачную»", "3-ю моторизованную", "2-ю горную"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "7-я танковая дивизия вермахта получила прозвище «Призрачная» из-за настолько быстрого продвижения, что её теряли из виду."
        },
        "en": {
            "text": "Which division is celebrated in Sabaton's song Ghost Division?",
            "options": ["1st Panzer", "7th Panzer 'Ghost'", "3rd Motorized", "2nd Mountain"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The 7th Panzer Division was nicknamed the 'Ghost Division' because it advanced so fast that even German command lost track of it."
        }
    },
    {
        "id": "q2597",
        "ru": {
            "text": "От кого участники Sabaton услышали историю, вдохновившую песню Cliffs of Gallipoli?",
            "options": ["От турецкого фаната", "От ветерана войны", "От туристического гида", "От британского историка"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Турецкий поклонник рассказал Sabaton о Галлиполийской кампании на концерте в Нидерландах."
        },
        "en": {
            "text": "From whom did Sabaton hear the story that inspired Cliffs of Gallipoli?",
            "options": ["A Turkish fan", "A war veteran", "A tour guide", "A British historian"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "A Turkish fan told Sabaton about the Gallipoli campaign at a concert in the Netherlands."
        }
    },
    {
        "id": "q4107",
        "ru": {
            "text": "Какую битву Первой мировой описывает песня Sabaton The Price of a Mile?",
            "options": ["Верден", "Пашендейль", "Сомма", "Марна"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The Price of a Mile посвящена битве при Пашендейле — Joakim Brodén написал её за одну ночь, хотя её не планировали включать в альбом."
        },
        "en": {
            "text": "Which World War I battle is described in Sabaton's The Price of a Mile?",
            "options": ["Verdun", "Passchendaele", "Somme", "Marne"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The Price of a Mile is about Passchendaele — Brodén wrote it in one night even though it wasn't planned for the album."
        }
    },
    {
        "id": "q4736",
        "ru": {
            "text": "Из скольких первоначальных идей сложилась песня Sabaton Unbreakable?",
            "options": ["Из одной", "Из двух", "Из трёх", "Из четырёх"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Две отдельные музыкальные идеи объединили в студии, и так появилась Unbreakable."
        },
        "en": {
            "text": "How many separate musical ideas were combined to create Sabaton's Unbreakable?",
            "options": ["One", "Two", "Three", "Four"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Two separate musical ideas were merged in the studio to create Unbreakable."
        }
    },
    {
        "id": "q4908",
        "ru": {
            "text": "В каком издании The Art of War впервые появилась песня Sabaton Swedish Pagans?",
            "options": ["Оригинальном", "Re-Armed", "Live-альбоме", "Сборнике хитов"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Swedish Pagans впервые вышла в расширенном издании Re-Armed, а затем стала одной из самых любимых песен фанатов."
        },
        "en": {
            "text": "In which edition of The Art of War did Sabaton's Swedish Pagans first appear?",
            "options": ["Original", "Re-Armed", "Live album", "Greatest hits"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Swedish Pagans first appeared on the Re-Armed edition and later became one of the most popular fan-favorite songs."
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