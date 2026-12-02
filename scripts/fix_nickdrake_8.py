import json

batch = [
    {
        "id": "q0273",
        "ru": {
            "text": "Кто познакомил Nick Drake с продюсером Joe Boyd?",
            "options": ["Джон Мартин", "Ashley Hutchings", "Пол Маккартни", "Джимми Пейдж"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Басист Fairport Convention Ashley Hutchings услышал Drake в Roundhouse и передал его контакт продюсеру Joe Boyd."
        },
        "en": {
            "text": "Who introduced Nick Drake to producer Joe Boyd?",
            "options": ["John Martin", "Ashley Hutchings", "Paul McCartney", "Jimmy Page"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Fairport Convention bassist Ashley Hutchings heard Drake at the Roundhouse and passed his number to producer Joe Boyd."
        }
    },
    {
        "id": "q3129",
        "ru": {
            "text": "В каком университете Nick Drake изучал английскую литературу?",
            "options": ["Оксфорд", "Кембридж", "Лондонский", "Эдинбургский"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Drake поступил в Fitzwilliam College Кембриджа, но оставил учёбу в 1969 году ради музыки."
        },
        "en": {
            "text": "At which university did Nick Drake study English literature?",
            "options": ["Oxford", "Cambridge", "London", "Edinburgh"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Drake entered Fitzwilliam College, Cambridge but left in 1969 without graduating to focus on music."
        }
    },
    {
        "id": "q3516",
        "ru": {
            "text": "Как звали мать Nick Drake, которая тоже сочиняла песни и играла на фортепиано?",
            "options": ["Молли", "Джейн", "Элис", "Кэтрин"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Molly Drake писала песни и играла на фортепиано; её домашние записи вышли на сборнике Family Tree."
        },
        "en": {
            "text": "What was the name of Nick Drake's mother, who also wrote songs and played piano?",
            "options": ["Molly", "Jane", "Alice", "Catherine"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Molly Drake wrote songs and played piano; her home recordings were later released on the Family Tree compilation."
        }
    },
    {
        "id": "q4661",
        "ru": {
            "text": "Чем отличалась гитарная техника Nick Drake от обычной?",
            "options": ["Он играл медиатором", "Он использовал авторские строи", "Он играл только перебором", "Он не использовал аккорды"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Drake экспериментировал с нестандартными настройками гитары и создавал собственные аккордовые сочетания."
        },
        "en": {
            "text": "What was unusual about Nick Drake's guitar technique?",
            "options": ["He used a pick", "He used custom tunings", "He only fingerpicked", "He avoided chords"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Drake experimented with unusual guitar tunings and created his own chord voicings."
        }
    },
    {
        "id": "q4754",
        "ru": {
            "text": "Сколько ночных сессий понадобилось Nick Drake для записи альбома Pink Moon?",
            "options": ["Одну", "Две", "Четыре", "Десять"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Pink Moon записали за две ночные сессии в студии Sound Techniques в 1971 году, начиная в 23:00."
        },
        "en": {
            "text": "How many night sessions did Nick Drake need to record Pink Moon?",
            "options": ["One", "Two", "Four", "Ten"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Pink Moon was recorded in two late-night sessions at Sound Techniques studio in 1971, starting at 11 PM."
        }
    },
    {
        "id": "q5038",
        "ru": {
            "text": "Какой инструмент Nick Drake дополнительно сыграл в заглавной песне Pink Moon?",
            "options": ["Губная гармошка", "Фортепиано", "Мандолина", "Скрипка"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Почти весь альбом состоит только из голоса и гитары, но в заглавной композиции Drake сыграл ещё на фортепиано."
        },
        "en": {
            "text": "What additional instrument did Nick Drake play on the title track of Pink Moon?",
            "options": ["Harmonica", "Piano", "Mandolin", "Violin"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Almost the entire album is just voice and acoustic guitar, but Drake added piano on the title track."
        }
    },
    {
        "id": "q5560",
        "ru": {
            "text": "Сколько студийных альбомов выпустил Nick Drake при жизни?",
            "options": ["Один", "Два", "Три", "Четыре"],
            "correctIndex": 2,
            "difficulty": 1,
            "genre": "rock",
            "explanation": "При жизни Drake выпустил три альбома: Five Leaves Left (1969), Bryter Layter (1971) и Pink Moon (1972)."
        },
        "en": {
            "text": "How many studio albums did Nick Drake release during his lifetime?",
            "options": ["One", "Two", "Three", "Four"],
            "correctIndex": 2,
            "difficulty": 1,
            "genre": "rock",
            "explanation": "Drake released three studio albums: Five Leaves Left (1969), Bryter Layter (1971) and Pink Moon (1972)."
        }
    },
    {
        "id": "q5671",
        "ru": {
            "text": "В рекламе какого автомобиля прозвучала Pink Moon в 1999 году, возродив интерес к Nick Drake?",
            "options": ["Ford", "Volkswagen", "Toyota", "BMW"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Песня Pink Moon прозвучала в рекламе Volkswagen Golf Cabriolet, и ��родажи альбома выросли с ~6 до 70 тыс. копий."
        },
        "en": {
            "text": "Which car company's 1999 ad featured Pink Moon, reviving interest in Nick Drake?",
            "options": ["Ford", "Volkswagen", "Toyota", "BMW"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Pink Moon was used in a Volkswagen Golf Cabriolet ad in 1999, boosting album sales from ~6,000 to 70,000 copies."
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