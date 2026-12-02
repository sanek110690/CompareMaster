import json

batch = [
    {
        "id": "q0356",
        "ru": {
            "text": "Кому посвящена песня See You Again из фильма «Форсаж 7»?",
            "options": ["Вину Дизелю", "Полу Уокеру", "Джеймсу Вану", "Крису Моргану"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "hiphop",
            "explanation": "Песню заказали для фильма Furious 7 после гибели Paul Walker — она звучит в финальной прощальной сцене."
        },
        "en": {
            "text": "Who is the song See You Again from Furious 7 dedicated to?",
            "options": ["Vin Diesel", "Paul Walker", "James Wan", "Chris Morgan"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "hiphop",
            "explanation": "The song was commissioned for Furious 7 after Paul Walker's death and plays during the farewell scene."
        }
    },
    {
        "id": "q2809",
        "ru": {
            "text": "За какое время Charlie Puth написал первоначальную версию See You Again?",
            "options": ["Около 10 минут", "Около часа", "Один день", "Неделю"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Puth вместе с Justin Franks придумал основную идею и текст примерно за 10 минут."
        },
        "en": {
            "text": "How long did Charlie Puth take to write the initial version of See You Again?",
            "options": ["About 10 minutes", "About an hour", "One day", "A week"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Puth and co-writer Justin Franks came up with the basic idea and lyrics in about 10 minutes."
        }
    },
    {
        "id": "q2873",
        "ru": {
            "text": "В память о ком из своих друзей Charlie Puth писал припев See You Again?",
            "options": ["О брате", "О друге, погибшем в аварии на мотоцикле", "О школьном учителе", "О дедушке"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Puth вспоминал друга Vayle Cherullo, погибшего в аварии на мотоцикле в 2012 году."
        },
        "en": {
            "text": "In memory of which friend did Charlie Puth write the chorus of See You Again?",
            "options": ["His brother", "A friend killed in a motorcycle accident", "A school teacher", "His grandfather"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Puth was remembering his friend Vayle Cherullo, who died in a motorcycle accident in 2012."
        }
    },
    {
        "id": "q4537",
        "ru": {
            "text": "Со скольки дублей Charlie Puth записал вокал для See You Again?",
            "options": ["Одного", "Трёх", "Пяти", "Десяти"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Puth записал вокал как временный образец с первого дубля, но именно его и использовали в финале."
        },
        "en": {
            "text": "How many takes did Charlie Puth need to record his vocal for See You Again?",
            "options": ["One", "Three", "Five", "Ten"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Puth recorded a scratch vocal in one take, but it ended up being used in the final version."
        }
    },
    {
        "id": "q4864",
        "ru": {
            "text": "Какому певцу Charlie Puth первоначально хотел отдать песню See You Again?",
            "options": ["Ed Sheeran", "Sam Smith", "Bruno Mars", "John Legend"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Puth изначально писал песню для Sam Smith, но его собственное исполнение понравилось команде фильма больше."
        },
        "en": {
            "text": "Which singer did Charlie Puth originally want to give the song See You Again to?",
            "options": ["Ed Sheeran", "Sam Smith", "Bruno Mars", "John Legend"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "hiphop",
            "explanation": "Puth initially wrote the song for Sam Smith, but his own demo was chosen for the film."
        }
    },
    {
        "id": "q5011",
        "ru": {
            "text": "Как Wiz Khalifa и Charlie Puth записывали свои партии для See You Again?",
            "options": ["В одной студии одновременно", "Удалённо, обмениваясь файлами", "По отдельности, но в одной студии", "На концерте вживую"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "Они работали дистанционно и впервые встретились лично только на шоу Jimmy Fallon."
        },
        "en": {
            "text": "How did Wiz Khalifa and Charlie Puth record their parts for See You Again?",
            "options": ["Together in one studio", "Remotely, exchanging files", "Separately in the same studio", "Live at a concert"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "They worked remotely and didn't meet in person until Jimmy Fallon's show."
        }
    },
    {
        "id": "q5078",
        "ru": {
            "text": "Сколько недель See You Again провела на вершине Billboard Hot 100?",
            "options": ["4 недели", "8 неде��ь", "12 недель", "16 недель"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "See You Again продержалась на №1 12 недель, повторив рекорд Eminem'а Lose Yourself."
        },
        "en": {
            "text": "How many weeks did See You Again spend at No. 1 on the Billboard Hot 100?",
            "options": ["4 weeks", "8 weeks", "12 weeks", "16 weeks"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "hiphop",
            "explanation": "See You Again spent 12 weeks at No. 1, tying Eminem's Lose Yourself record."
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