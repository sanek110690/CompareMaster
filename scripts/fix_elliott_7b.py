import json

batch = [
    {
        "id": "q1026",
        "ru": {
            "text": "В честь какого философского труда назван альбом Elliott Smith Either/Or?",
            "options": ["«Бытие и время»", "«Или — или»", "«Так говорил Заратустра»", "«Мир как воля и представление»"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Альбом Either/Or (1997) назван в честь одноимённого труда датского философа Søren Kierkegaard 1843 года."
        },
        "en": {
            "text": "Which philosophical work is Elliott Smith's album Either/Or named after?",
            "options": ["Being and Time", "Either/Or", "Thus Spoke Zarathustra", "The World as Will and Representation"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Either/Or (1997) is named after the 1843 book by Danish philosopher Søren Kierkegaard."
        }
    },
    {
        "id": "q1172",
        "ru": {
            "text": "Для какого фильма Elliott Smith написал песню Miss Misery?",
            "options": ["Умница Уилл Хантинг", "Студентка", "Куда приводят мечты", "Матрица"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "В фильме Good Will Hunting звучат четыре композиции Smith, включая специально написанную Miss Misery."
        },
        "en": {
            "text": "For which film did Elliott Smith write the song Miss Misery?",
            "options": ["Good Will Hunting", "The Faculty", "American Beauty", "The Matrix"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Four of Smith's songs appear in Good Will Hunting, including the specially written Miss Misery."
        }
    },
    {
        "id": "q2412",
        "ru": {
            "text": "На какую премию была номинирована песня Elliott Smith Miss Misery в 1998 году?",
            "options": ["Grammy", "Оскар", "Золотой глобус", "MTV Video Music Award"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Miss Misery была номинирована на «Оскар» за лучшую оригинальную песню, Smith исполнил её на церемонии."
        },
        "en": {
            "text": "Which award was Elliott Smith's Miss Misery nominated for in 1998?",
            "options": ["Grammy", "Oscar", "Golden Globe", "MTV Video Music Award"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Miss Misery was nominated for an Oscar for Best Original Song; Smith performed it at the ceremony."
        }
    },
    {
        "id": "q3013",
        "ru": {
            "text": "На каком лейбле вышел альбом Elliott Smith XO в 1998 году?",
            "options": ["Sub Pop", "DreamWorks", "Matador", "Kill Rock Stars"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "XO стал первой работой Smith на крупном лейбле DreamWorks, с масштабными аранжировками и оркестровкой."
        },
        "en": {
            "text": "Which label released Elliott Smith's album XO in 1998?",
            "options": ["Sub Pop", "DreamWorks", "Matador", "Kill Rock Stars"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "XO was Smith's first major label release on DreamWorks, featuring full orchestral arrangements."
        }
    },
    {
        "id": "q3209",
        "ru": {
            "text": "Как Elliott Smith часто создавал свои песни?",
            "options": ["Писал за один присест", "Собирал из музыкальных фрагментов", "Импровизировал в студии", "Перекладывал стихи на музыку"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith собирал композиции из разрозненных идей — некоторые превращались в песни через год, другие оставались незавершёнными."
        },
        "en": {
            "text": "How did Elliott Smith often create his songs?",
            "options": ["Wrote them in one sitting", "Assembled them from musical fragments", "Improvised in the studio", "Set poems to music"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith assembled songs from scattered musical ideas — some became songs after a year, others stayed unfinished."
        }
    },
    {
        "id": "q3801",
        "ru": {
            "text": "Какой вид спорта вдохновил название альбома Elliott Smith Figure 8?",
            "options": ["Бег", "Фигурное катание", "Плавание", "Велоспорт"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith видел в фигуристе, рисующем восьмёрки, метафору вечного стремления к совершенству без конечной точки."
        },
        "en": {
            "text": "Which sport inspired the title of Elliott Smith's album Figure 8?",
            "options": ["Running", "Figure skating", "Swimming", "Cycling"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Smith saw the figure skater tracing endless figure eights as a metaphor for striving toward perfection with no final goal."
        }
    },
    {
        "id": "q4408",
        "ru": {
            "text": "Какой посмертный альбом Elliott Smith достиг 19-го места Billboard 200?",
            "options": ["Roman Candle", "XO", "Figure 8", "From a Basement on the Hill"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Вышедший в 2004 году альбом завершили продюсеры из оставленных Smith записей — он стал его самым успешным в чартах."
        },
        "en": {
            "text": "Which posthumous Elliott Smith album reached No. 19 on the Billboard 200?",
            "options": ["Roman Candle", "XO", "Figure 8", "From a Basement on the Hill"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Released in 2004, the album was completed by producers from Smith's remaining recordings — his highest charting album."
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