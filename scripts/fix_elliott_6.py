import json

batch = [
    {
        "id": "q2738",
        "ru": {
            "text": "Какие две дисциплины изучал Elliott Smith в Hampshire College?",
            "options": ["Философию и литературу", "Философию и политологию", "Музыку и историю", "Биологию и химию"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith окончил Hampshire College в 1991 году с двумя специализациями: философия и политология."
        },
        "en": {
            "text": "Which two subjects did Elliott Smith study at Hampshire College?",
            "options": ["Philosophy and literature", "Philosophy and political science", "Music and history", "Biology and chemistry"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith graduated from Hampshire College in 1991 with double majors in philosophy and political science."
        }
    },
    {
        "id": "q2884",
        "ru": {
            "text": "Как называлась рок-группа, которую Elliott Smith основал с Нилом Гастом в 1991 году?",
            "options": ["Heatmiser", "Stranger Than Fiction", "Figure 8", "Roman Candle"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Smith и Neil Gust основали рок-группу Heatmiser, где стиль был заметно более энергичным, чем в сольных записях."
        },
        "en": {
            "text": "What was the name of the rock band Elliott Smith co-founded with Neil Gust in 1991?",
            "options": ["Heatmiser", "Stranger Than Fiction", "Figure 8", "Roman Candle"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Smith and Neil Gust founded the rock band Heatmiser, with a much more energetic sound than his solo work."
        }
    },
    {
        "id": "q3292",
        "ru": {
            "text": "Как назывался дебютный сольный альбом Elliott Smith, записанный почти случайно?",
            "options": ["Either/Or", "XO", "Roman Candle", "Figure 8"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Roman Candle (1994) изначально был домашними демозаписями, которые девушка Смита убедила его отправить на лейбл."
        },
        "en": {
            "text": "What was Elliott Smith's debut solo album, recorded almost by accident?",
            "options": ["Either/Or", "XO", "Roman Candle", "Figure 8"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Roman Candle (1994) started as home demos; Smith's girlfriend convinced him to send them to a label."
        }
    },
    {
        "id": "q4427",
        "ru": {
            "text": "Какой альбом The Beatles вдохновил Elliott Smith стать музыкантом?",
            "options": ["Sgt. Pepper's Lonely Hearts Club Band", "Abbey Road", "The White Album", "Revolver"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith рассказывал, что именно прослушивание The White Album вдохновило его на карьеру музыканта."
        },
        "en": {
            "text": "Which Beatles album inspired Elliott Smith to become a musician?",
            "options": ["Sgt. Pepper's Lonely Hearts Club Band", "Abbey Road", "The White Album", "Revolver"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith said that listening to The White Album inspired him to pursue a career in music."
        }
    },
    {
        "id": "q4935",
        "ru": {
            "text": "Какую песню The Beatles Elliott Smith перепел для саундтрека фильма «Красота по-американски»?",
            "options": ["Yesterday", "Because", "Hey Jude", "Let It Be"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "В 1999 году Smith исполнил Because для American Beauty, используя многослойный вокал, создающий эффект хора."
        },
        "en": {
            "text": "Which Beatles song did Elliott Smith cover for the American Beauty soundtrack?",
            "options": ["Yesterday", "Because", "Hey Jude", "Let It Be"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "In 1999, Smith recorded Because for American Beauty, layering his vocals to create a choir-like effect."
        }
    },
    {
        "id": "q5386",
        "ru": {
            "text": "В какой знаменитой лондонской студии Elliott Smith записывал часть альбома Figure 8?",
            "options": ["AIR Studios", "Abbey Road Studios", "The Church Studio", "Electric Lady"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Для записи Figure 8 (2000) Smith работал в Abbey Road, где записывались многие альбомы The Beatles."
        },
        "en": {
            "text": "Which famous London studio did Elliott Smith use to record part of Figure 8?",
            "options": ["AIR Studios", "Abbey Road Studios", "The Church Studio", "Electric Lady"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Smith recorded part of Figure 8 (2000) at Abbey Road, where many Beatles albums were made."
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