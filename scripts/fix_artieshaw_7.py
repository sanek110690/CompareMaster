import json

batch = [
    {
        "id": "q0376",
        "ru": {
            "text": "На какой стороне сингла Indian Love Call вышла Begin the Beguine в 1938 году?",
            "options": ["На стороне A", "На стороне B", "На обеих сторонах", "Только на радио"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Лейбл не ожидал успеха от Begin the Beguine и поместил её на обратную сторону сингла, но она стала хитом."
        },
        "en": {
            "text": "Which side of the Indian Love Call single was Begin the Beguine on in 1938?",
            "options": ["A-side", "B-side", "Both sides", "Radio only"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "The label didn't expect much from Begin the Beguine and put it on the B-side, but it became a smash hit."
        }
    },
    {
        "id": "q1950",
        "ru": {
            "text": "Какая знаменитая джазовая певица выступала с оркестром Artie Shaw в 1938 году?",
            "options": ["Ella Fitzgerald", "Billie Holiday", "Sarah Vaughan", "Dinah Washington"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Shaw пригласил Billie Holiday в 1938 году — она стала одной из первых чернокожих певиц в белом биг-бэнде."
        },
        "en": {
            "text": "Which famous jazz singer performed with Artie Shaw's orchestra in 1938?",
            "options": ["Ella Fitzgerald", "Billie Holiday", "Sarah Vaughan", "Dinah Washington"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Shaw hired Billie Holiday in 1938 — she was one of the first Black female singers in a white big band."
        }
    },
    {
        "id": "q2710",
        "ru": {
            "text": "Куда уехал Artie Shaw после того, как покинул сцену на пике популярности в 1939 году?",
            "options": ["В Европу", "В Мексику", "На Кубу", "В Австралию"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "В ноябре 1939 года Shaw ушёл со сцены прямо во время выступления и уехал в Мексику от коммерческого давления."
        },
        "en": {
            "text": "Where did Artie Shaw go after walking off stage at the peak of his fame in 1939?",
            "options": ["Europe", "Mexico", "Cuba", "Australia"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "In November 1939, Shaw walked off stage mid-performance and left for Mexico, tired of commercial pressure."
        }
    },
    {
        "id": "q2976",
        "ru": {
            "text": "Как называлась композиция, прославившая Artie Shaw на концерте 1936 года в Imperial Theater?",
            "options": ["Begin the Beguine", "Interlude in B-flat", "Stardust", "Moonglow"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Interlude in B-flat для кларнета, струнного квартета и ритм-секции в Imperial Theater принёс Shaw известность как руководителю."
        },
        "en": {
            "text": "What composition made Artie Shaw famous at the 1936 Imperial Theater concert?",
            "options": ["Begin the Beguine", "Interlude in B-flat", "Stardust", "Moonglow"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Interlude in B-flat for clarinet, string quartet and rhythm section at the Imperial Theater launched Shaw as a bandleader."
        }
    },
    {
        "id": "q3350",
        "ru": {
            "text": "Какой необычный клавишный инструмент использовался в ансамбле Artie Shaw Gramercy Five?",
            "options": ["Челеста", "Клавесин", "Орган", "Фисгармония"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "В Gramercy Five (1940) Shaw использовал клавесин — необычный выбор для джазового ансамбля того времени."
        },
        "en": {
            "text": "Which unusual keyboard instrument was used in Artie Shaw's Gramercy Five?",
            "options": ["Celesta", "Harpsichord", "Organ", "Harmonium"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "The Gramercy Five (1940) featured a harpsichord — an unusual choice for a jazz combo of the era."
        }
    },
    {
        "id": "q4822",
        "ru": {
            "text": "В каких вооружённых силах США служил Artie Shaw во время Второй мировой войны?",
            "options": ["Армия", "ВМС", "ВВС", "Морская пехота"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "В 1942 году Shaw вступил в ВМС США и возглавил военный оркестр, выступавший на Тихоокеанском театре."
        },
        "en": {
            "text": "Which branch of the US military did Artie Shaw serve in during WWII?",
            "options": ["Army", "Navy", "Air Force", "Marines"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "In 1942 Shaw joined the US Navy and led a service band that performed in the Pacific theater."
        }
    },
    {
        "id": "q5077",
        "ru": {
            "text": "С каким композитором связан концерт для кларнета, исполненный Artie Shaw с Леонардом Бернстайном?",
            "options": ["Бах", "Моцарт", "Брамс", "Дебюсси"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "В 1947 году Shaw исполнил Концерт для кларнета Моцарта в Карнеги-холле с Нью-Йоркским филармоническим оркестром под управлением Bernstein."
        },
        "en": {
            "text": "Which composer's clarinet concerto did Artie Shaw perform with Leonard Bernstein at Carnegie Hall?",
            "options": ["Bach", "Mozart", "Brahms", "Debussy"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "In 1947 Shaw played Mozart's Clarinet Concerto at Carnegie Hall with the New York Philharmonic conducted by Bernstein."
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