import json

batch = [
    {
        "id": "q0271",
        "ru": {
            "text": "На каких двух рынках альбом The Prodigy The Fat of the Land дебютировал на первом месте в 1997 году?",
            "options": ["Франция и Германия", "Великобритания и США", "Япония и Австралия", "Италия и Испания"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "The Fat of the Land дебютировал на №1 одновременно в UK Albums Chart и Billboard 200 — огромный прорыв."
        },
        "en": {
            "text": "In which two markets did The Prodigy's The Fat of the Land debut at No. 1 in 1997?",
            "options": ["France and Germany", "UK and US", "Japan and Australia", "Italy and Spain"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "The Fat of the Land debuted at No. 1 on both the UK Albums Chart and the Billboard 200."
        }
    },
    {
        "id": "q1069",
        "ru": {
            "text": "В какой новой роли Keith Flint впервые проявил себя на альбоме The Fat of the Land?",
            "options": ["Гитариста", "Вокалиста и соавтора", "Продюсера", "Клавишника"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Ранее Flint был танцором, но на The Fat of the Land стал вокалистом и соавтором, включая Firestarter."
        },
        "en": {
            "text": "In what new role did Keith Flint appear on The Fat of the Land?",
            "options": ["Guitarist", "Vocalist and co-writer", "Producer", "Keyboardist"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Previously a dancer, Flint became a vocalist and co-writer on The Fat of the Land, including Firestarter."
        }
    },
    {
        "id": "q2319",
        "ru": {
            "text": "Семплы каких двух групп использованы в песне The Prodigy Breathe?",
            "options": ["Nirvana и Beastie Boys", "Thin Lizzy и Wu-Tang Clan", "Led Zeppelin и Run-DMC", "Sex Pistols и Public Enemy"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "electronic",
            "explanation": "Breathe содержит барабанный фрагмент Thin Lizzy и звук меча из Wu-Tang Clan."
        },
        "en": {
            "text": "Which two groups' samples appear in The Prodigy's Breathe?",
            "options": ["Nirvana and Beastie Boys", "Thin Lizzy and Wu-Tang Clan", "Led Zeppelin and Run-DMC", "Sex Pistols and Public Enemy"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "electronic",
            "explanation": "Breathe samples a drum break from Thin Lizzy and a sword sound from Wu-Tang Clan."
        }
    },
    {
        "id": "q2481",
        "ru": {
            "text": "Какой американский рэпер исполнил вокальную партию в песне The Prodigy Diesel Power?",
            "options": ["Kool Keith", "Method Man", "Q-Tip", "Busta Rhymes"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Kool Keith, известный по Ultramagnetic MCs, записал вокал для Diesel Power."
        },
        "en": {
            "text": "Which American rapper provided vocals on The Prodigy's Diesel Power?",
            "options": ["Kool Keith", "Method Man", "Q-Tip", "Busta Rhymes"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Kool Keith, known from Ultramagnetic MCs, recorded the vocals for Diesel Power."
        }
    },
    {
        "id": "q2672",
        "ru": {
            "text": "Какую программу Liam Howlett использовал для сведения альбома The Fat of the Land?",
            "options": ["Pro Tools", "Steinberg Cubase", "Ableton Live", "Logic Pro"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Howlett начал использовать Cubase для сведения — работа над альбомом длилась почти два года."
        },
        "en": {
            "text": "Which software did Liam Howlett use to mix The Fat of the Land?",
            "options": ["Pro Tools", "Steinberg Cubase", "Ableton Live", "Logic Pro"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Howlett used Cubase for mixing — work on the album took nearly two years."
        }
    },
    {
        "id": "q4152",
        "ru": {
            "text": "Чью песню The Prodigy перепели в композиции Fuel My Fire с альбома The Fat of the Land?",
            "options": ["L7", "Hole", "Bikini Kill", "The Runaways"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Fuel My Fire — кавер на песню американской панк-группы L7 с альбома Hungry for Stink (1994)."
        },
        "en": {
            "text": "Whose song did The Prodigy cover as Fuel My Fire on The Fat of the Land?",
            "options": ["L7", "Hole", "Bikini Kill", "The Runaways"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Fuel My Fire is a cover of a song by American punk band L7 from their 1994 album Hungry for Stink."
        }
    },
    {
        "id": "q5020",
        "ru": {
            "text": "Какой музыкальный телеканал ограничил показ клипа Smack My Bitch Up ночным эфиром?",
            "options": ["MTV", "VH1", "BET", "MuchMusic"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "MTV ограничил показ скандального клипа ночным временем из-за сцен насилия и наркотиков."
        },
        "en": {
            "text": "Which music TV channel restricted airing of the Smack My Bitch Up video to late-night hours?",
            "options": ["MTV", "VH1", "BET", "MuchMusic"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "MTV restricted the controversial video to late-night due to scenes of violence and drug use."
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