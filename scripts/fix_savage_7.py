import json

batch = [
    {
        "id": "q1500",
        "ru": {
            "text": "Кто придумал хореографию для #SavageChallenge в TikTok?",
            "options": ["Megan Thee Stallion", "Keara Wilson", "Beyoncé", "Продюсер песни"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Танцовщица Keara Wilson создала танец для #SavageChallenge, который помог песне стать вирусной до ремикса с Beyoncé."
        },
        "en": {
            "text": "Who created the choreography for the #SavageChallenge on TikTok?",
            "options": ["Megan Thee Stallion", "Keara Wilson", "Beyoncé", "The song's producer"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Dancer Keara Wilson created the #SavageChallenge dance, helping the song go viral before the Beyoncé remix."
        }
    },
    {
        "id": "q3474",
        "ru": {
            "text": "Какой город объединяет Megan Thee Stallion и Beyoncé?",
            "options": ["Атланта", "Хьюстон", "Лос-Анджелес", "Чикаго"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "hiphop",
            "explanation": "Обе артистки выросли в Хьюстоне, штат Техас, и посвятили часть куплетов ремикса Savage родному городу."
        },
        "en": {
            "text": "Which city do Megan Thee Stallion and Beyoncé both come from?",
            "options": ["Atlanta", "Houston", "Los Angeles", "Chicago"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "hiphop",
            "explanation": "Both artists grew up in Houston, Texas, and dedicated parts of the Savage remix lyrics to their hometown."
        }
    },
    {
        "id": "q3787",
        "ru": {
            "text": "Какая платформа помогла оригинальной песне Savage стать вирусным хитом до выхода клипа?",
            "options": ["Instagram", "TikTok", "YouTube", "Twitter"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "hiphop",
            "explanation": "Песня стала популярной благодаря TikTok и танцевальным роликам, хотя на тот момент у неё не было полноценного клипа."
        },
        "en": {
            "text": "Which platform helped the original Savage go viral before a music video was released?",
            "options": ["Instagram", "TikTok", "YouTube", "Twitter"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "hiphop",
            "explanation": "The song went viral through TikTok dance videos, even though no official music video had been released."
        }
    },
    {
        "id": "q4385",
        "ru": {
            "text": "Какую благотворительную организацию поддерживал ремикс Savage с Beyoncé?",
            "options": ["Red Cross", "Bread of Life", "Feeding America", "United Way"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Все доходы от ремикса направлялись организации Bread of Life, помогавшей жителям Хьюстона во время пандемии."
        },
        "en": {
            "text": "Which charity did the Savage remix featuring Beyoncé support?",
            "options": ["Red Cross", "Bread of Life", "Feeding America", "United Way"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "All proceeds from the remix went to Bread of Life, helping Houston residents during the pandemic."
        }
    },
    {
        "id": "q4689",
        "ru": {
            "text": "Под каким псевдонимом известен продюсер песни Megan Thee Stallion Savage?",
            "options": ["J. White Did It", "Murda Beatz", "Metro Boomin", "DJ Mustard"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Продюсер Anthony White, известный как J. White Did It, ранее работал над хитами Cardi B."
        },
        "en": {
            "text": "Under what pseudonym is the producer of Megan Thee Stallion's Savage known?",
            "options": ["J. White Did It", "Murda Beatz", "Metro Boomin", "DJ Mustard"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Producer Anthony White, known as J. White Did It, previously worked on Cardi B's hits."
        }
    },
    {
        "id": "q4847",
        "ru": {
            "text": "Какой сингл впервые вывел Megan Thee Stallion на первое место Billboard Hot 100?",
            "options": ["Hot Girl Summer", "Savage (ремикс с Beyoncé)", "WAP", "Body"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "26 мая 2020 года ремикс Savage с Beyoncé возглавил чарт — это был первый №1 Megan Thee Stallion."
        },
        "en": {
            "text": "Which single gave Megan Thee Stallion her first No. 1 on the Billboard Hot 100?",
            "options": ["Hot Girl Summer", "Savage (remix with Beyoncé)", "WAP", "Body"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "On May 26, 2020, the Savage remix with Beyoncé topped the chart — Megan's first No. 1."
        }
    },
    {
        "id": "q1764",
        "ru": {
            "text": "В каких двух рэп-категориях Grammy победил ремикс Savage с Beyoncé в 2021 году?",
            "options": ["Best Rap Album и Best Rap Song", "Best Rap Performance и Best Rap Song", "Best Rap Performance и Best Rap Album", "Best Melodic Rap и Best Rap Song"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Ремикс победил в Best Rap Performance и Best Rap Song; Megan также получила Best New Artist."
        },
        "en": {
            "text": "In which two rap categories did the Savage remix with Beyoncé win at the 2021 Grammys?",
            "options": ["Best Rap Album and Best Rap Song", "Best Rap Performance and Best Rap Song", "Best Rap Performance and Best Rap Album", "Best Melodic Rap and Best Rap Song"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "The remix won Best Rap Performance and Best Rap Song; Megan also won Best New Artist."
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