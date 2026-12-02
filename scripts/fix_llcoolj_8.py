import json

batch = [
    {
        "id": "q1025",
        "ru": {
            "text": "Как расшифровывается псевдоним LL Cool J?",
            "options": ["Ladies Love Cool James", "Loud & Clear Cool James", "Long Life Cool James", "Little L Cool James"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "LL Cool J — сокращение от Ladies Love Cool James. Настоящее имя рэпера — James Todd Smith."
        },
        "en": {
            "text": "What does the stage name LL Cool J stand for?",
            "options": ["Ladies Love Cool James", "Loud & Clear Cool James", "Long Life Cool James", "Little L Cool James"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "LL Cool J is short for Ladies Love Cool James. The rapper's real name is James Todd Smith."
        }
    },
    {
        "id": "q1142",
        "ru": {
            "text": "В каком возрасте LL Cool J выпустил свой первый сингл I Need a Beat?",
            "options": ["14 лет", "16 лет", "18 лет", "20 лет"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "В 1984 году 16-летний LL Cool J записал I Need a Beat — один из первых релизов лейбла Def Jam."
        },
        "en": {
            "text": "At what age did LL Cool J release his first single I Need a Beat?",
            "options": ["14", "16", "18", "20"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "In 1984, 16-year-old LL Cool J recorded I Need a Beat, one of the first releases on Def Jam."
        }
    },
    {
        "id": "q1355",
        "ru": {
            "text": "Кто вдохновил LL Cool J на создание хита Mama Said Knock You Out?",
            "options": ["Мать", "Бабушка", "Продюсер", "Друг детства"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Бабушка посоветовала рэперу не сдаваться перед критиками и «нокаутировать» их — так родился припев."
        },
        "en": {
            "text": "Who inspired LL Cool J to create the hit Mama Said Knock You Out?",
            "options": ["His mother", "His grandmother", "His producer", "A childhood friend"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "His grandmother told him to 'knock out' his critics — the idea became the famous chorus."
        }
    },
    {
        "id": "q1721",
        "ru": {
            "text": "Какой романтический хит LL Cool J 1987 года стал одной из первых рэп-баллад?",
            "options": ["I Need Love", "Around the Way Girl", "Doin' It", "Hey Lover"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "I Need Love стала первой рэп-балладой, покорившей поп-чарты — хип-хоп зазвучал романтично."
        },
        "en": {
            "text": "Which 1987 romantic hit by LL Cool J was one of the first rap ballads?",
            "options": ["I Need Love", "Around the Way Girl", "Doin' It", "Hey Lover"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "I Need Love was the first rap ballad to cross over to pop charts, showing hip-hop's romantic side."
        }
    },
    {
        "id": "q2595",
        "ru": {
            "text": "За какую песню LL Cool J получил свою первую премию Grammy в 1992 году?",
            "options": ["I Can't Live Without My Radio", "Mama Said Knock You Out", "I Need Love", "Rock the Bells"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "LL Cool J получил Grammy за лучшее сольное рэп-исполнение за Mama Said Knock You Out в 1992 году."
        },
        "en": {
            "text": "For which song did LL Cool J win his first Grammy in 1992?",
            "options": ["I Can't Live Without My Radio", "Mama Said Knock You Out", "I Need Love", "Rock the Bells"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "LL Cool J won the Grammy for Best Rap Solo Performance for Mama Said Knock You Out in 1992."
        }
    },
    {
        "id": "q2868",
        "ru": {
            "text": "На чьей президентской инаугурации выступил LL Cool J в 1993 году?",
            "options": ["Джорджа Буша-старшего", "Билла Клинтона", "Джорджа Буша-младшего", "Барака Обамы"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "В 1993 году LL Cool J выступал на инаугурации президента Bill Clinton — признание влияния хип-хопа."
        },
        "en": {
            "text": "At whose presidential inauguration did LL Cool J perform in 1993?",
            "options": ["George H.W. Bush", "Bill Clinton", "George W. Bush", "Barack Obama"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "LL Cool J performed at Bill Clinton's 1993 inauguration, marking hip-hop's growing cultural influence."
        }
    },
    {
        "id": "q4494",
        "ru": {
            "text": "Какую награду LL Cool J получил первым среди рэперов в 2017 году?",
            "options": ["Grammy Lifetime Achievement", "Kennedy Center Honors", "Rock & Roll Hall of Fame", "MTV Video Vanguard"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "В 2017 году LL Cool J стал первым рэп-исполнителем, получившим Kennedy Center Honors за вклад в культуру."
        },
        "en": {
            "text": "Which prestigious award did LL Cool J become the first rapper to receive in 2017?",
            "options": ["Grammy Lifetime Achievement", "Kennedy Center Honors", "Rock & Roll Hall of Fame", "MTV Video Vanguard"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "In 2017, LL Cool J became the first rapper to receive the Kennedy Center Honors for cultural contribution."
        }
    },
    {
        "id": "q5384",
        "ru": {
            "text": "В каком году LL Cool J включили в Rock & Roll Hall of Fame?",
            "options": ["2015", "2017", "2019", "2021"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "В 2021 году LL Cool J вошёл в Rock & Roll Hall of Fame в категории Musical Excellence, представленный Dr. Dre."
        },
        "en": {
            "text": "In which year was LL Cool J inducted into the Rock & Roll Hall of Fame?",
            "options": ["2015", "2017", "2019", "2021"],
            "correctIndex": 3,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "In 2021, LL Cool J was inducted into the Rock & Roll Hall of Fame in the Musical Excellence category."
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