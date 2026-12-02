import json

batch = [
    {
        "id": "q1065",
        "ru": {
            "text": "Как называлась группа, из которой образовалась Queensrÿche?",
            "options": ["The Mob", "The Myth", "The Reich", "The Priest"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "До Queensrÿche музыканты выступали как The Mob, взяв новое название по песне Queen of the Reich."
        },
        "en": {
            "text": "What was the name of the band that evolved into Queensrÿche?",
            "options": ["The Mob", "The Myth", "The Reich", "The Priest"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Before Queensrÿche, the musicians performed as The Mob, taking the new name from their song Queen of the Reich."
        }
    },
    {
        "id": "q1897",
        "ru": {
            "text": "На каком собственном лейбле Queensrÿche выпустили дебютный EP в 1983 году?",
            "options": ["206 Records", "EMI Records", "Metal Blade", "Roadrunner"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Дебютный EP Queensrÿche вышел на 206 Records тиражом ~20 тыс. копий, что привело к контракту с EMI."
        },
        "en": {
            "text": "On which independent label did Queensrÿche release their debut EP in 1983?",
            "options": ["206 Records", "EMI Records", "Metal Blade", "Roadrunner"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The debut EP was released on 206 Records, selling ~20,000 copies and landing the band an EMI contract."
        }
    },
    {
        "id": "q2059",
        "ru": {
            "text": "В какой группе пел Geoff Tate до того, как стать постоянным вокалистом Queensrÿche?",
            "options": ["Myth", "The Mob", "Crimson Glory", "Fates Warning"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Tate сначала выступал с Queensrÿche эпизодически, так как был связан контрактом с группой Myth."
        },
        "en": {
            "text": "Which band did Geoff Tate sing for before becoming a permanent member of Queensrÿche?",
            "options": ["Myth", "The Mob", "Crimson Glory", "Fates Warning"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Tate initially performed with Queensrÿche sporadically while committed to another band, Myth."
        }
    },
    {
        "id": "q4546",
        "ru": {
            "text": "Как зовут главного героя концептуального альбома Operation: Mindcrime?",
            "options": ["Доктор Икс", "Ники", "Мэри", "Мистер Рейн"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Сюжет Operation: Mindcrime рассказывает о Ники, которого манипулятор Доктор Икс вовлекает в политические убийства."
        },
        "en": {
            "text": "What is the name of the protagonist in the concept album Operation: Mindcrime?",
            "options": ["Dr. X", "Nikki", "Mary", "Mr. Rain"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Operation: Mindcrime tells the story of Nikki, manipulated by Dr. X into committing political assassinations."
        }
    },
    {
        "id": "q4636",
        "ru": {
            "text": "Кто подготовил оркестровые аранжировки для Operation: Mindcrime?",
            "options": ["David Gilmour", "Michael Kamen", "Rick Wakeman", "Keith Emerson"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Michael Kamen, известный работой с Pink Floyd и Metallica, создал оркестровые аранжировки для альбома."
        },
        "en": {
            "text": "Who arranged the orchestral parts for Operation: Mindcrime?",
            "options": ["David Gilmour", "Michael Kamen", "Rick Wakeman", "Keith Emerson"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Michael Kamen, known for working with Pink Floyd and Metallica, created orchestral arrangements for the album."
        }
    },
    {
        "id": "q4782",
        "ru": {
            "text": "Какой альбом Queensrÿche стал самым успешным, достигнув 2× платины в США?",
            "options": ["Operation: Mindcrime", "Empire", "Rage for Order", "Promised Land"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Empire (1990) поднялся до 7-го места Billboard 200 и получил дважды платиновый статус."
        },
        "en": {
            "text": "Which Queensrÿche album became their most successful, going 2× platinum in the US?",
            "options": ["Operation: Mindcrime", "Empire", "Rage for Order", "Promised Land"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Empire (1990) reached No. 7 on the Billboard 200 and achieved double platinum status."
        }
    },
    {
        "id": "q5122",
        "ru": {
            "text": "Какая баллада Queensrÿche попала в пятёрку Billboard Hot 100?",
            "options": ["Silent Lucidity", "Jet City Woman", "I Don't Believe in Love", "Bridge"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Silent Lucidity достигла 5-го места Hot 100, став неожиданным поп-хитом для прогрессив-метал группы."
        },
        "en": {
            "text": "Which Queensrÿche ballad reached the top 5 on the Billboard Hot 100?",
            "options": ["Silent Lucidity", "Jet City Woman", "I Don't Believe in Love", "Bridge"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Silent Lucidity hit No. 5 on the Hot 100, an unexpected pop crossover for a progressive metal band."
        }
    },
    {
        "id": "q5764",
        "ru": {
            "text": "Кто заменил Geoff Tate на вокале Queensrÿche после его ухода в 2012 году?",
            "options": ["Russell Allen", "Todd La Torre", "Ray Alder", "John Bush"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "После конфликта с Tate в 2012 году новым вокалистом Queensrÿche стал Todd La Torre, ранее певший в Crimson Glory."
        },
        "en": {
            "text": "Who replaced Geoff Tate as Queensrÿche's vocalist after his departure in 2012?",
            "options": ["Russell Allen", "Todd La Torre", "Ray Alder", "John Bush"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "After a conflict with Tate in 2012, Todd La Torre (ex-Crimson Glory) became Queensrÿche's new vocalist."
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