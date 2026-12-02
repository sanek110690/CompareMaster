import json

batch = [
    {
        "id": "q0119",
        "ru": {
            "text": "Кто спродюсировал первую версию хита Pet Shop Boys West End Girls в 1984 году?",
            "options": ["Stephen Hague", "Bobby Orlando", "Trevor Horn", "Stuart Price"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Первую версию West End Girls спродюсировал Bobby Orlando; она стала клубным хитом в Лос-Анджелесе."
        },
        "en": {
            "text": "Who produced the first version of Pet Shop Boys' West End Girls in 1984?",
            "options": ["Stephen Hague", "Bobby Orlando", "Trevor Horn", "Stuart Price"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "The first version of West End Girls was produced by Bobby Orlando and became a club hit in LA."
        }
    },
    {
        "id": "q1909",
        "ru": {
            "text": "Какая рэп-композиция повлияла на текст West End Girls?",
            "options": ["Rapper's Delight", "The Message", "Planet Rock", "White Lines"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Neil Tennant ориентировался на The Message группы Grandmaster Flash, передавая атмосферу городских улиц."
        },
        "en": {
            "text": "Which rap song influenced the lyrics of West End Girls?",
            "options": ["Rapper's Delight", "The Message", "Planet Rock", "White Lines"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Neil Tennant was inspired by Grandmaster Flash's The Message, capturing the urban street atmosphere."
        }
    },
    {
        "id": "q2581",
        "ru": {
            "text": "Какой актёр был в гангстерском фильме, который смотрел Neil Tennant перед тем, как написать строку для West End Girls?",
            "options": ["Humphrey Bogart", "James Cagney", "Edward G. Robinson", "Robert De Niro"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "pop",
            "explanation": "Tennant задремал перед телевизором с фильмом с James Cagney, и строки о пистолете вошли в текст."
        },
        "en": {
            "text": "Which actor was in the gangster film Neil Tennant was watching when he wrote a line for West End Girls?",
            "options": ["Humphrey Bogart", "James Cagney", "Edward G. Robinson", "Robert De Niro"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "pop",
            "explanation": "Tennant dozed off watching a James Cagney gangster film, and lines about a gun made it into the song."
        }
    },
    {
        "id": "q2778",
        "ru": {
            "text": "Какой звук открывает известную версию West End Girls 1985 года?",
            "options": ["Звук поезда", "Уличные шаги", "Звук дождя", "Автомобильный гудок"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Продюсер Stephen Hague записал шум шагов и движения возле студии Advision, чтобы создать кинематографическое вступление."
        },
        "en": {
            "text": "What sound opens the famous 1985 version of West End Girls?",
            "options": ["Train noise", "Street footsteps", "Rain sound", "Car horn"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Producer Stephen Hague recorded footsteps and traffic outside Advision studio to create a cinematic opening."
        }
    },
    {
        "id": "q3955",
        "ru": {
            "text": "Какая историческая отсылка из текста West End Girls связана с российским революционером?",
            "options": ["From Moscow to St. Petersburg", "From Lake Geneva to the Finland Station", "From the Volga to the Neva", "From Petrograd to the Kremlin"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Строка отсылает к поездке Владимира Ленина из Швейцарии в Россию в 1917 году."
        },
        "en": {
            "text": "Which historical reference in West End Girls mentions a Russian revolutionary?",
            "options": ["From Moscow to St. Petersburg", "From Lake Geneva to the Finland Station", "From the Volga to the Neva", "From Petrograd to the Kremlin"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "The line references Vladimir Lenin's journey from Switzerland to Russia in 1917."
        }
    },
    {
        "id": "q5005",
        "ru": {
            "text": "Какого места достигла West End Girls в американском Billboard Hot 100 в 1986 году?",
            "options": ["1-го", "5-го", "10-го", "25-го"],
            "correctIndex": 0,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "В мае 1986 года West End Girls возглавила Billboard Hot 100, став международным хитом."
        },
        "en": {
            "text": "What position did West End Girls reach on the Billboard Hot 100 in 1986?",
            "options": ["1st", "5th", "10th", "25th"],
            "correctIndex": 0,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "In May 1986, West End Girls hit No. 1 on the Billboard Hot 100, becoming an international hit."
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