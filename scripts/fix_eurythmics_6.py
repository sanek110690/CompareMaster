import json

batch = [
    {
        "id": "q1596",
        "ru": {
            "text": "В какой стране родилась идея песни Sweet Dreams во время гастролей Eurythmics?",
            "options": ["Великобритания", "Австралия", "США", "Новая Зеландия"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Dave Stewart экспериментировал с синтезатором Wasp в городе Wagga Wagga во время австралийского тура The Tourists."
        },
        "en": {
            "text": "In which country did the idea for Sweet Dreams come to Eurythmics while on tour?",
            "options": ["UK", "Australia", "USA", "New Zealand"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Dave Stewart experimented with a Wasp synthesizer in Wagga Wagga during The Tourists' Australian tour."
        }
    },
    {
        "id": "q1816",
        "ru": {
            "text": "Какая драм-машина помогла создать ритм хита Eurythmics Sweet Dreams?",
            "options": ["Roland TR-808", "Movement Systems", "LinnDrum", "Oberheim DMX"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "pop",
            "explanation": "Stewart случайно опустил настройку басового барабана прототипа Movement Systems до минимума — получился мощный звук."
        },
        "en": {
            "text": "Which drum machine helped create the beat of Eurythmics' Sweet Dreams?",
            "options": ["Roland TR-808", "Movement Systems", "LinnDrum", "Oberheim DMX"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "pop",
            "explanation": "Stewart accidentally turned the bass drum on a Movement Systems prototype to its lowest setting — a powerful sound emerged."
        }
    },
    {
        "id": "q3748",
        "ru": {
            "text": "Сколько дорожек было у магнитофона, на который Eurythmics записали Sweet Dreams?",
            "options": ["Четыре", "Восемь", "Шестнадцать", "Двадцать четыре"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Дуэт записал песню на 8-дорожечный магнитофон в помещении над мастерской по оформлению картин."
        },
        "en": {
            "text": "How many tracks did the tape recorder have that Eurythmics used to record Sweet Dreams?",
            "options": ["Four", "Eight", "Sixteen", "Twenty-four"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "The duo recorded the song on an 8-track recorder in a room above a picture framing shop."
        }
    },
    {
        "id": "q4412",
        "ru": {
            "text": "В каком городе США радиодиджей помог Sweet Dreams стать хитом?",
            "options": ["Нью-Йорк", "Кливленд", "Чикаго", "Лос-Анджелес"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Диджей из Кливленда постоянно ставил песню, несмотря на сомнения лейбла RCA, и получил множество звонков слушателей."
        },
        "en": {
            "text": "In which US city did a radio DJ help make Sweet Dreams a hit?",
            "options": ["New York", "Cleveland", "Chicago", "Los Angeles"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "A Cleveland DJ kept playing the song despite RCA's doubts and received a flood of listener calls."
        }
    },
    {
        "id": "q5318",
        "ru": {
            "text": "Кто написала текст Sweet Dreams (Are Made of This), находясь в состоянии отчаяния?",
            "options": ["Dave Stewart", "Annie Lennox", "Оба вместе", "Продюсер"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Lennox написала текст в период финансовых трудностей дуэта — фраза о сладких мечтах была ироничной."
        },
        "en": {
            "text": "Who wrote the lyrics to Sweet Dreams (Are Made of This) while in a state of despair?",
            "options": ["Dave Stewart", "Annie Lennox", "Both together", "The producer"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Lennox wrote the lyrics during the duo's financial struggles — the sweet dreams line was ironic and bleak."
        }
    },
    {
        "id": "q5673",
        "ru": {
            "text": "Какое животное появилось в клипе Eurythmics на песню Sweet Dreams?",
            "options": ["Лошадь", "Корова", "Собака", "Овца"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Dave Stewart привёл в студию настоящую корову, чтобы высмеять музыкальную индустрию."
        },
        "en": {
            "text": "Which animal appeared in the music video for Eurythmics' Sweet Dreams?",
            "options": ["Horse", "Cow", "Dog", "Sheep"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Dave Stewart brought a real cow to the studio to mock the music industry."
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