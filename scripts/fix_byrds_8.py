import json

batch = [
    {
        "id": "q0508",
        "ru": {
            "text": "На чём барабанщик Michael Clarke отбивал ритм на ранних репетициях The Byrds?",
            "options": ["На пластиковом ведре", "На картонных коробках", "На деревянных ящиках", "На подушках"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "У Michael Clarke не было полноценной ударной установки, и он отбивал ритм на картонных коробках."
        },
        "en": {
            "text": "What did drummer Michael Clarke play on during early Byrds rehearsals?",
            "options": ["A plastic bucket", "Cardboard boxes", "Wooden crates", "Pillows"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Michael Clarke didn't have a full drum kit and kept rhythm on cardboard boxes."
        }
    },
    {
        "id": "q2309",
        "ru": {
            "text": "На каком инструменте Chris Hillman играл до того, как стал басистом The Byrds?",
            "options": ["На скрипке", "На мандолине", "На банджо", "На губной гармошке"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Hillman был музыкантом блюграсс-сцены и играл на мандолине — на бас-гитару его пригласили почти без опыта."
        },
        "en": {
            "text": "What instrument did Chris Hillman play before becoming The Byrds' bassist?",
            "options": ["Violin", "Mandolin", "Banjo", "Harmonica"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Hillman was a bluegrass musician who played mandolin and was recruited for bass with almost no experience."
        }
    },
    {
        "id": "q2642",
        "ru": {
            "text": "Какое условие Columbia Records поставила перед записью первого альбома The Byrds?",
            "options": ["Сначала выпустить хит-сингл", "Записать альбом за неделю", "Пригласить продюсера лейбла", "Сменить название группы"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Columbia сомневалась в группе и согласилась на альбом только при условии, что первый сингл станет хитом."
        },
        "en": {
            "text": "What condition did Columbia Records set before The Byrds' first album?",
            "options": ["Release a hit single first", "Record the album in a week", "Use the label's producer", "Change the band name"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Columbia doubted the band and agreed to an album only if the first single became a hit."
        }
    },
    {
        "id": "q2662",
        "ru": {
            "text": "Кто из The Byrds участвовал в инструментальной записи хита Mr. Tambourine Man?",
            "options": ["Только Roger McGuinn", "Все участники группы", "Только вокалист", "Никто — запись полностью студийная"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "На записи Mr. Tambourine Man из группы играл только McGuinn; остальные партии исполнили студийные музыканты."
        },
        "en": {
            "text": "Which Byrds member played on the instrumental track of Mr. Tambourine Man?",
            "options": ["Only Roger McGuinn", "All band members", "Only the vocalist", "None — fully session musicians"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Only McGuinn played on the Mr. Tambourine Man recording; session musicians played the other parts."
        }
    },
    {
        "id": "q3067",
        "ru": {
            "text": "До какой продолжительности The Byrds сократили Mr. Tambourine Man для радио?",
            "options": ["До 1,5 минут", "До 2,5 минут", "До 3,5 минут", "Оставили полную версию"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Из четырёх куплетов Dylan оставили один, сократив песню до ~2,5 минут — это помогло ей возглавить чарты."
        },
        "en": {
            "text": "How long was The Byrds' radio edit of Mr. Tambourine Man?",
            "options": ["About 1.5 minutes", "About 2.5 minutes", "About 3.5 minutes", "They kept the full version"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "They kept only one of four verses, cutting the song to ~2.5 minutes — it hit No. 1 in the US and UK."
        }
    },
    {
        "id": "q4279",
        "ru": {
            "text": "Какой джазовый музыкант повлиял на звучание песни The Byrds Eight Miles High?",
            "options": ["Miles Davis", "John Coltrane", "Charlie Parker", "Thelonious Monk"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "McGuinn ориентировался на саксофонную манеру Coltrane, особенно композицию India, перенося её пассажи на гитару."
        },
        "en": {
            "text": "Which jazz musician influenced the sound of The Byrds' Eight Miles High?",
            "options": ["Miles Davis", "John Coltrane", "Charlie Parker", "Thelonious Monk"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "McGuinn was inspired by Coltrane's saxophone style, especially 'India,' translating its runs to his 12-string guitar."
        }
    },
    {
        "id": "q4954",
        "ru": {
            "text": "В каком городе The Byrds записывали альбом Sweetheart of the Rodeo?",
            "options": ["Лос-Анджелес", "Нэшвилл", "Мемфис", "Нью-Йорк"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "В 1968 году The Byrds поехали в столицу кантри — Нэшвилл — для записи альбома, ключевую роль сыграл Gram Parsons."
        },
        "en": {
            "text": "In which city did The Byrds record the album Sweetheart of the Rodeo?",
            "options": ["Los Angeles", "Nashville", "Memphis", "New York"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "In 1968 The Byrds went to Nashville to record a country-infused album; Gram Parsons played a key role."
        }
    },
    {
        "id": "q5818",
        "ru": {
            "text": "Из-за какой страны Gram Parsons покинул The Byrds в 1968 году?",
            "options": ["Китай", "Южная Африка", "СССР", "Чили"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Parsons выступил против гастролей в ЮАР из-за апартеида и вскоре покинул группу."
        },
        "en": {
            "text": "Which country's tour caused Gram Parsons to leave The Byrds in 1968?",
            "options": ["China", "South Africa", "USSR", "Chile"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Parsons opposed touring South Africa due to apartheid and left the band shortly after."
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