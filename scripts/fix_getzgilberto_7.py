import json

batch = [
    {
        "id": "q0277",
        "ru": {
            "text": "Сколько дней заняла запись альбома Getz/Gilberto в марте 1963 года?",
            "options": ["Один день", "Два дня", "Пять дней", "Две недели"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Getz, Gilberto и Jobim записали альбом за две сессии — 18 и 19 марта 1963 года в студии A&R Recording."
        },
        "en": {
            "text": "How many days did it take to record the Getz/Gilberto album in March 1963?",
            "options": ["One day", "Two days", "Five days", "Two weeks"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Getz, Gilberto and Jobim recorded the album in two sessions on March 18–19, 1963 at A&R Recording."
        }
    },
    {
        "id": "q0358",
        "ru": {
            "text": "Кто неожиданно исполнил вокал на английских версиях песен Getz/Gilberto?",
            "options": ["Ella Fitzgerald", "Astrud Gilberto", "Sarah Vaughan", "Nina Simone"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Astrud Gilberto пришла в студию без намерения петь, но продюсер Creed Taylor предложил ей спеть английские тексты."
        },
        "en": {
            "text": "Who unexpectedly provided vocals on the English versions of songs on Getz/Gilberto?",
            "options": ["Ella Fitzgerald", "Astrud Gilberto", "Sarah Vaughan", "Nina Simone"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Astrud Gilberto came to the studio not planning to sing, but producer Creed Taylor asked her to try the English lyrics."
        }
    },
    {
        "id": "q1545",
        "ru": {
            "text": "Кто переводил разговоры между João Gilberto и Stan Getz во время записи альбома?",
            "options": ["Продюсер", "Antônio Carlos Jobim", "Звукорежиссёр", "Astrud Gilberto"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Jobim часто переводил дипломатично — однажды João попросил передать Getz нелестное замечание, а Jobim сказал, что это был комплимент."
        },
        "en": {
            "text": "Who translated conversations between João Gilberto and Stan Getz during the album sessions?",
            "options": ["The producer", "Antônio Carlos Jobim", "The sound engineer", "Astrud Gilberto"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Jobim often translated diplomatically — once João asked him to pass a harsh remark, but Jobim called it a compliment."
        }
    },
    {
        "id": "q2043",
        "ru": {
            "text": "Кто написал английский текст для хита The Girl from Ipanema?",
            "options": ["Norman Gimbel", "Cole Porter", "Vinícius de Moraes", "Johnny Mercer"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Английский текст The Girl from Ipanema написал американский поэт-песенник Norman Gimbel."
        },
        "en": {
            "text": "Who wrote the English lyrics for the hit The Girl from Ipanema?",
            "options": ["Norman Gimbel", "Cole Porter", "Vinícius de Moraes", "Johnny Mercer"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "The English lyrics for The Girl from Ipanema were written by American songwriter Norman Gimbel."
        }
    },
    {
        "id": "q2529",
        "ru": {
            "text": "О чём спорили Stan Getz и João Gilberto во время записи Getz/Gilberto?",
            "options": ["О гонораре", "О выборе дублей песен", "Об оформлении обложки", "О названии альбома"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Gilberto стремился к мягкому звучанию, Getz — к более выразительной манере, и они спорили, какие дубли оставить."
        },
        "en": {
            "text": "What did Stan Getz and João Gilberto argue about during the Getz/Gilberto sessions?",
            "options": ["Payment", "Which takes to use", "Album cover art", "Album title"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Gilberto wanted a soft restrained sound while Getz played more expressively — they disputed which takes to keep."
        }
    },
    {
        "id": "q5264",
        "ru": {
            "text": "Какую главную награду Grammy получил Getz/Gilberto в 1965 году?",
            "options": ["Grammy за лучший джазовый альбом", "Grammy за альбом года", "Grammy за лучшую запись", "Grammy за лучшую аранжировку"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Getz/Gilberto победил в категории Album of the Year на Grammy 1965 — историческое достижение для джаза."
        },
        "en": {
            "text": "Which top Grammy award did Getz/Gilberto win in 1965?",
            "options": ["Best Jazz Album", "Album of the Year", "Best Recording", "Best Arrangement"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "jazz",
            "explanation": "Getz/Gilberto won Album of the Year at the 1965 Grammys — a historic achievement for jazz."
        }
    },
    {
        "id": "q5763",
        "ru": {
            "text": "В каком десятилетии появились оригинальные версии песен Doralice и Pra Machucar Meu Coração на Getz/Gilberto?",
            "options": ["1920-е", "1930-е", "1940-е", "1950-е"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "Эти бразильские песни были известны ещё с 1940-х годов; Gilberto и Jobim представили их в камерном джазовом звучании."
        },
        "en": {
            "text": "In which decade did the original versions of Doralice and Pra Machucar Meu Coração first appear?",
            "options": ["1920s", "1930s", "1940s", "1950s"],
            "correctIndex": 2,
            "difficulty": 3,
            "genre": "jazz",
            "explanation": "These Brazilian songs were known since the 1940s; Gilberto and Jobim gave them a chamber jazz treatment."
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