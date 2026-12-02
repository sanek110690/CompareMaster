import json

batch = [
    {
        "id": "q0928",
        "ru": {
            "text": "Как называлось интернет-шоу Korn во время записи альбома Follow the Leader?",
            "options": ["Korn TV", "Korn Chat", "Korn Live", "Korn Cam"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "В 1998 году Korn запустили еженедельные прямые эфиры Korn TV, где поклонники могли наблюдать за записью альбома."
        },
        "en": {
            "text": "What was the name of Korn's internet show during the recording of Follow the Leader?",
            "options": ["Korn TV", "Korn Chat", "Korn Live", "Korn Cam"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "In 1998, Korn launched weekly live streams on Korn TV, letting fans watch the album recording process."
        }
    },
    {
        "id": "q4104",
        "ru": {
            "text": "Какой рэпер участвовал в записи песни Korn Children of the Korn?",
            "options": ["Ice Cube", "Dr. Dre", "Eminem", "Snoop Dogg"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Ice Cube исполнил вокальные партии вместе с Jonathan Davis в Children of the Korn."
        },
        "en": {
            "text": "Which rapper appeared on the Korn track Children of the Korn?",
            "options": ["Ice Cube", "Dr. Dre", "Eminem", "Snoop Dogg"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Ice Cube performed vocal parts alongside Jonathan Davis on Children of the Korn."
        }
    },
    {
        "id": "q4274",
        "ru": {
            "text": "Кто продюсировал Follow the Leader вместо Ross Robinson, работавшего над первыми альбомами Korn?",
            "options": ["Steve Thompson и Toby Wright", "Rick Rubin", "Bob Rock", "Terry Date"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Для Follow the Leader Korn пригласили Steve Thompson и Toby Wright; Robinson помогал Davis как вокальный тренер."
        },
        "en": {
            "text": "Who produced Follow the Leader instead of Ross Robinson, who worked on Korn's first albums?",
            "options": ["Steve Thompson and Toby Wright", "Rick Rubin", "Bob Rock", "Terry Date"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Korn brought in Steve Thompson and Toby Wright; Robinson helped Davis as a vocal coach."
        }
    },
    {
        "id": "q4356",
        "ru": {
            "text": "С какой по счёту дорожки начиналась музыка на оригинальном CD Follow the Leader?",
            "options": ["С первой", "С седьмой", "С тринадцатой", "С двадцатой"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Первые 12 дорожек содержали по 5 секунд тишины — музыка начиналась с 13-го трека It's On!"
        },
        "en": {
            "text": "Which track number did the music start on in the original CD of Follow the Leader?",
            "options": ["Track 1", "Track 7", "Track 13", "Track 20"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The first 12 tracks each had 5 seconds of silence — the music began on track 13 with It's On!"
        }
    },
    {
        "id": "q4432",
        "ru": {
            "text": "Кому посвящена песня Korn Justin с альбома Follow the Leader?",
            "options": ["Гитаристу группы", "Юному поклоннику с раком", "Сыну продюсера", "Собаке Jonathan Davis"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Песня названа в честь подростка Justin, тяжело больного раком, который встретился с группой через Make-A-Wish."
        },
        "en": {
            "text": "Who is the Korn song Justin from Follow the Leader dedicated to?",
            "options": ["The band's guitarist", "A young fan with cancer", "The producer's son", "Jonathan Davis' dog"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "The song is named after teenager Justin, who was battling cancer and met the band through Make-A-Wish."
        }
    },
    {
        "id": "q4466",
        "ru": {
            "text": "Какой комик участвовал в скрытом треке Earache My Eye на Follow the Leader?",
            "options": ["Чич Марин", "Эдди Мёрфи", "Джим Керри", "Адам Сэндлер"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Cheech Marin из дуэта Cheech & Chong участвовал в кавер-версии Earache My Eye, спрятанной в конце альбома."
        },
        "en": {
            "text": "Which comedian appeared on the hidden track Earache My Eye on Follow the Leader?",
            "options": ["Cheech Marin", "Eddie Murphy", "Jim Carrey", "Adam Sandler"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Cheech Marin of Cheech & Chong appeared on the hidden cover of Earache My Eye at the end of the album."
        }
    },
    {
        "id": "q4719",
        "ru": {
            "text": "Какое место в Billboard 200 занял Follow the Leader при дебюте?",
            "options": ["1-е", "5-е", "10-е", "50-е"],
            "correctIndex": 0,
            "difficulty": 1,
            "genre": "metal",
            "explanation": "Follow the Leader дебютировал на вершине Billboard 200 — это был первый альбом Korn, достигший №1."
        },
        "en": {
            "text": "What position did Follow the Leader debut at on the Billboard 200?",
            "options": ["1st", "5th", "10th", "50th"],
            "correctIndex": 0,
            "difficulty": 1,
            "genre": "metal",
            "explanation": "Follow the Leader debuted at No. 1 on the Billboard 200 — Korn's first album to top the chart."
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