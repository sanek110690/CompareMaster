import json

batch = [
    {
        "id": "q0834",
        "ru": {
            "text": "Сколько лет было Вере Брандес, организовавшей концерт Keith Jarrett в Кёльне?",
            "options": ["14", "18", "21", "25"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Промоутером The Köln Concert выступила Вера Брандес, которой на тот момент было всего 18 лет."
        },
        "en": {
            "text": "How old was Vera Brandes, who organized Keith Jarrett's Cologne concert?",
            "options": ["14", "18", "21", "25"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The promoter of The Köln Concert was Vera Brandes, who was just 18 years old at the time."
        }
    },
    {
        "id": "q2404",
        "ru": {
            "text": "Какое событие предшествовало концерту Keith Jarrett в Кёльнской опере?",
            "options": ["Рок-концерт", "Оперный спектакль", "Балет", "Симфонический концерт"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Кёльнская опера до этого принимала только оперные постановки — это был её первый джазовый концерт."
        },
        "en": {
            "text": "What type of event preceded Keith Jarrett's concert at the Cologne Opera?",
            "options": ["Rock concert", "Opera performance", "Ballet", "Symphony concert"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The Cologne Opera had only hosted opera performances before — this was its first jazz concert."
        }
    },
    {
        "id": "q3289",
        "ru": {
            "text": "В какое время начался концерт Keith Jarrett в Кёльнской опере?",
            "options": ["19:00", "21:00", "23:30", "01:00"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Концерт назначили на 23:30 — после завершения вечернего оперного спектакля."
        },
        "en": {
            "text": "What time did Keith Jarrett's concert at the Cologne Opera begin?",
            "options": ["7:00 PM", "9:00 PM", "11:30 PM", "1:00 AM"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The concert was scheduled for 11:30 PM, after the evening opera performance had finished."
        }
    },
    {
        "id": "q4169",
        "ru": {
            "text": "Сколько стоили билеты на концерт Keith Jarrett в Кёльне в 1975 году?",
            "options": ["4 марки", "10 марок", "25 марок", "50 марок"],
            "correctIndex": 0,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "Билеты стоили всего четыре немецкие марки, но концерт собрал полный зал."
        },
        "en": {
            "text": "How much did tickets cost for Keith Jarrett's 1975 Cologne concert?",
            "options": ["4 marks", "10 marks", "25 marks", "50 marks"],
            "correctIndex": 0,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "Tickets cost just four German marks, yet the concert still sold out."
        }
    },
    {
        "id": "q4788",
        "ru": {
            "text": "Какой рояль рассчитывал получить Keith Jarrett для концерта в Кёльне?",
            "options": ["Steinway D-274", "Bösendorfer 290 Imperial", "Yamaha CFX", "Fazioli F308"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Jarrett заказал Bösendorfer 290 Imperial, но вместо него поставили маленький репетиционный рояль."
        },
        "en": {
            "text": "Which grand piano model did Keith Jarrett expect for his Cologne concert?",
            "options": ["Steinway D-274", "Bösendorfer 290 Imperial", "Yamaha CFX", "Fazioli F308"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Jarrett had ordered a Bösendorfer 290 Imperial, but a small rehearsal piano was provided instead."
        }
    },
    {
        "id": "q4852",
        "ru": {
            "text": "Что едва не сделал Keith Jarrett, увидев неподходящий рояль перед концертом?",
            "options": ["Сменил программу", "Отменил выступление", "Пересел за другой рояль", "Стал играть стоя"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Jarrett и продюсер Manfred Eicher обсуждали возможность отменить концерт из-за неподходящего инструмента."
        },
        "en": {
            "text": "What did Keith Jarrett almost do when he saw the wrong piano before the concert?",
            "options": ["Changed the program", "Cancel the performance", "Switch to another piano", "Play standing up"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Jarrett and producer Manfred Eicher discussed canceling the concert due to the unsuitable instrument."
        }
    },
    {
        "id": "q5009",
        "ru": {
            "text": "Какой лейбл выпустил The Köln Concert?",
            "options": ["Blue Note", "ECM", "Verve", "Impulse!"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "Альбом выпус��ил немецкий лейбл ECM, основанный продюсером Manfred Eicher."
        },
        "en": {
            "text": "Which label released The Köln Concert?",
            "options": ["Blue Note", "ECM", "Verve", "Impulse!"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "The album was released by the German label ECM, founded by producer Manfred Eicher."
        }
    },
    {
        "id": "q5288",
        "ru": {
            "text": "Сколько сторон винила занимало оригинальное издание The Köln Concert?",
            "options": ["Одну", "Две", "Четыре", "Шесть"],
            "correctIndex": 2,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "Это был двойной LP: Part I на одной стороне, Part II разделена на три части (a, b, c)."
        },
        "en": {
            "text": "How many vinyl sides did the original release of The Köln Concert have?",
            "options": ["One", "Two", "Four", "Six"],
            "correctIndex": 2,
            "difficulty": 1,
            "genre": "jazz",
            "explanation": "It was a double LP: Part I on one side, Part II split across three sides (a, b, c)."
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