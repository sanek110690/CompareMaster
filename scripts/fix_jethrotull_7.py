import json

batch = [
    {
        "id": "q3107",
        "ru": {
            "text": "В честь кого названа группа Jethro Tull?",
            "options": ["Английского агронома", "Американского фермера", "Шотландского поэта", "Ирландского короля"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Группа названа в честь английского агронома XVIII века Jethro Tull — пионера механизированного земледелия."
        },
        "en": {
            "text": "Who is the band Jethro Tull named after?",
            "options": ["An English agronomist", "An American farmer", "A Scottish poet", "An Irish king"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Jethro Tull is named after the 18th-century English agronomist who pioneered mechanized farming."
        }
    },
    {
        "id": "q3325",
        "ru": {
            "text": "Какой ошибкой на обложке запомнился первый сингл Jethro Tull?",
            "options": ["Jethro Fool", "Jethro Toe", "Jethro Tool", "Jethro Tune"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "В 1968 году песня Sunshine Day вышла с обложкой, где группу ошибочно указали как Jethro Toe."
        },
        "en": {
            "text": "What misprint appeared on Jethro Tull's first single cover?",
            "options": ["Jethro Fool", "Jethro Toe", "Jethro Tool", "Jethro Tune"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "In 1968, the single Sunshine Day was misprinted as being by 'Jethro Toe' on the cover."
        }
    },
    {
        "id": "q4574",
        "ru": {
            "text": "Какой будущий участник Black Sabbath недолго играл в Jethro Tull в 1968 году?",
            "options": ["Ozzy Osbourne", "Tony Iommi", "Geezer Butler", "Bill Ward"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Tony Iommi недолго играл в Jethro Tull в 1968 году и появился с ними в фильме Rock and Roll Circus."
        },
        "en": {
            "text": "Which future Black Sabbath member briefly played with Jethro Tull in 1968?",
            "options": ["Ozzy Osbourne", "Tony Iommi", "Geezer Butler", "Bill Ward"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Tony Iommi briefly played with Jethro Tull in 1968, appearing with them in the Rock and Roll Circus film."
        }
    },
    {
        "id": "q4948",
        "ru": {
            "text": "Почему Ian Anderson начал играть на флейте?",
            "options": ["Учился в музыкальной школе", "Купил флейту, потому что она понравилась внешне", "Ему подарил отец", "Флейта была единственным доступным инструментом"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Anderson купил флейту в 1967 году из-за внешнего вида, хотя сначала не мог извлечь из неё ни звука."
        },
        "en": {
            "text": "Why did Ian Anderson start playing the flute?",
            "options": ["He went to music school", "He bought it because he liked its look", "His father gave it to him", "It was the only instrument available"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Anderson bought a flute in 1967 because he liked how it looked, even though he couldn't make a sound at first."
        }
    },
    {
        "id": "q5321",
        "ru": {
            "text": "На каком знаменитом фестивале 1969 года Jethro Tull отказались выступать?",
            "options": ["Altamont", "Woodstock", "Isle of Wight", "Glastonbury"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Ian Anderson отказался от Woodstock, не желая находиться среди толпы людей, употребляющих наркотики."
        },
        "en": {
            "text": "Which famous 1969 festival did Jethro Tull refuse to play?",
            "options": ["Altamont", "Woodstock", "Isle of Wight", "Glastonbury"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Ian Anderson declined Woodstock, not wanting to be among crowds of people using drugs."
        }
    },
    {
        "id": "q5745",
        "ru": {
            "text": "Какую песню Jethro Tull Ian Anderson записал практически в одиночку?",
            "options": ["Aqualung", "Locomotive Breath", "Cross-Eyed Mary", "Hymn 43"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Anderson самостоятельно записал основу Locomotive Breath, напевая под хай-хэт, а остальные добавили партии позже."
        },
        "en": {
            "text": "Which Jethro Tull song did Ian Anderson record almost entirely by himself?",
            "options": ["Aqualung", "Locomotive Breath", "Cross-Eyed Mary", "Hymn 43"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "rock",
            "explanation": "Anderson recorded the core of Locomotive Breath alone, humming over a hi-hat, with others adding parts later."
        }
    },
    {
        "id": "q5845",
        "ru": {
            "text": "Какой альбом Jethro Tull состоит из одной непрерывной композиции?",
            "options": ["Aqualung", "Thick as a Brick", "Songs from the Wood", "Benefit"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Thick as a Brick (1972) — одна непрерывная композиция, пародирующая претенциозность концептуальных альбомов прогрессив-рока."
        },
        "en": {
            "text": "Which Jethro Tull album consists of a single continuous piece of music?",
            "options": ["Aqualung", "Thick as a Brick", "Songs from the Wood", "Benefit"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "rock",
            "explanation": "Thick as a Brick (1972) is one continuous composition parodying the pretentiousness of progressive rock concept albums."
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