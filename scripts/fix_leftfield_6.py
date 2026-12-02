import json

batch = [
    {
        "id": "q1722",
        "ru": {
            "text": "Какой бывший участник Sex Pistols исполнил вокал в песне Leftfield Open Up?",
            "options": ["Sid Vicious", "John Lydon", "Steve Jones", "Paul Cook"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Neil Barnes уговаривал John Lydon записаться около двух лет — тот согласился и спел на Open Up."
        },
        "en": {
            "text": "Which former Sex Pistols member provided vocals on Leftfield's Open Up?",
            "options": ["Sid Vicious", "John Lydon", "Steve Jones", "Paul Cook"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Neil Barnes spent about two years persuading John Lydon to record — he sang on Open Up."
        }
    },
    {
        "id": "q2869",
        "ru": {
            "text": "Какая вокалистка группы Curve участвовала в записи песни Leftfield Original?",
            "options": ["Toni Halliday", "Elizabeth Fraser", "Shirley Manson", "Tracey Thorn"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Leftfield специально приглашали артистов из других направлений — Toni Halliday из Curve спела на Original."
        },
        "en": {
            "text": "Which Curve vocalist performed on Leftfield's Original?",
            "options": ["Toni Halliday", "Elizabeth Fraser", "Shirley Manson", "Tracey Thorn"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Leftfield invited artists from other genres — Curve's Toni Halliday sang on Original."
        }
    },
    {
        "id": "q3049",
        "ru": {
            "text": "Кто финансировал запись альбома Leftfield Leftism?",
            "options": ["Columbia Records", "Сами участники Leftfield", "Британский совет по культуре", "Независимый инвестор"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Neil Barnes и Paul Daley сами оплатили запись, чтобы сохранить художественный контроль."
        },
        "en": {
            "text": "Who funded the recording of Leftfield's Leftism?",
            "options": ["Columbia Records", "Leftfield members themselves", "British Arts Council", "An independent investor"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Neil Barnes and Paul Daley funded it themselves to maintain artistic control."
        }
    },
    {
        "id": "q4018",
        "ru": {
            "text": "На каком собственном лейбле Leftfield впервые выпустили трек Release the Pressure в 1992 году?",
            "options": ["Hard Hands", "Junior Boy's Own", "XL Recordings", "Warp"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Релиз 1992 года вышел на Hard Hands; для Leftism трек полностью перезаписали."
        },
        "en": {
            "text": "On which label of their own did Leftfield first release Release the Pressure in 1992?",
            "options": ["Hard Hands", "Junior Boy's Own", "XL Recordings", "Warp"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "The 1992 release came out on Hard Hands; the track was completely reworked for Leftism."
        }
    },
    {
        "id": "q4709",
        "ru": {
            "text": "Какой традиционный бразильский инструмент звучит в композиции Leftfield Afro-Left?",
            "options": ["Беримбау", "Пандейра", "Агугу", "Берримбау"],
            "correctIndex": 0,
            "difficulty": 4,
            "genre": "electronic",
            "explanation": "Kevin Hayes сыграл на беримбау — однострунном луке, связанном с бразильской капоэйрой."
        },
        "en": {
            "text": "Which traditional Brazilian instrument is heard on Leftfield's Afro-Left?",
            "options": ["Berimbau", "Pandeiro", "Agogô", "Berimbao"],
            "correctIndex": 0,
            "difficulty": 4,
            "genre": "electronic",
            "explanation": "Kevin Hayes played the berimbau — a single-string bow associated with Brazilian capoeira."
        }
    },
    {
        "id": "q4941",
        "ru": {
            "text": "Какой альбом победил Leftism на Mercury Prize 1995 года?",
            "options": ["Different Class — Pulp", "Dummy — Portishead", "The Great Escape — Blur", "(What's the Story) Morning Glory? — Oasis"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Dummy группы Portishead победил в номинации, хотя Leftism также был номинирован."
        },
        "en": {
            "text": "Which album beat Leftism at the 1995 Mercury Prize?",
            "options": ["Different Class — Pulp", "Dummy — Portishead", "The Great Escape — Blur", "(What's the Story) Morning Glory? — Oasis"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Portishead's Dummy won the award, though Leftism was also nominated."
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