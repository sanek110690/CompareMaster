import json

batch = [
    {
        "id": "q0158",
        "ru": {
            "text": "Из какой строчки родилось название альбома Toxicity?",
            "options": ["The toxicity of our city", "Toxicity of the world", "City of toxicity", "System of toxicity"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Название Toxicity появилось благодаря строчке «The toxicity of our city» из песни, которая на раннем этапе называлась Version 7.0."
        },
        "en": {
            "text": "Which lyric inspired the title of System of a Down's album Toxicity?",
            "options": ["The toxicity of our city", "Toxicity of the world", "City of toxicity", "System of toxicity"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The title Toxicity came from the lyric 'The toxicity of our city,' from a song originally called Version 7.0."
        }
    },
    {
        "id": "q0552",
        "ru": {
            "text": "Сколько песен вошло в оригинальный альбом System of a Down Toxicity?",
            "options": ["10", "12", "14", "16"],
            "correctIndex": 2,
            "difficulty": 1,
            "genre": "metal",
            "explanation": "Группа записала более 30 песен для альбома, но в окончательный трек-лист вошли только 14."
        },
        "en": {
            "text": "How many songs are on the original release of System of a Down's Toxicity?",
            "options": ["10", "12", "14", "16"],
            "correctIndex": 2,
            "difficulty": 1,
            "genre": "metal",
            "explanation": "The band recorded over 30 songs for the album, but only 14 made the final track list."
        }
    },
    {
        "id": "q2945",
        "ru": {
            "text": "В какой голливудской студии System of a Down записали альбом Toxicity?",
            "options": ["Sunset Sound", "Cello Studios", "Electric Lady", "Abbey Road"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Toxicity записывался в Cello Studios в Голливуде с продюсером Rick Rubin."
        },
        "en": {
            "text": "At which Hollywood studio did System of a Down record Toxicity?",
            "options": ["Sunset Sound", "Cello Studios", "Electric Lady", "Abbey Road"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Toxicity was recorded at Cello Studios in Hollywood with producer Rick Rubin."
        }
    },
    {
        "id": "q2993",
        "ru": {
            "text": "Какой гит��рист из Metallica сыграл на песне Aerials с альбома Toxicity?",
            "options": ["James Hetfield", "Kirk Hammett", "Robert Trujillo", "Dave Mustaine"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Kirk Hammett принял участие в записи Aerials, добавив свою гитарную партию к композиции."
        },
        "en": {
            "text": "Which Metallica guitarist played on the Toxicity track Aerials?",
            "options": ["James Hetfield", "Kirk Hammett", "Robert Trujillo", "Dave Mustaine"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Kirk Hammett contributed a guitar part to the song Aerials."
        }
    },
    {
        "id": "q3033",
        "ru": {
            "text": "Как называется скрытая композиция в конце альбома Toxicity, связанная с армянской церковной музыкой?",
            "options": ["Arto", "Marmalade", "Starlit", "Fortress"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Скрытый трек Arto (также известный как Der Voghormia) — традиционный армянский гимн."
        },
        "en": {
            "text": "What is the hidden track at the end of Toxicity, connected to Armenian church music?",
            "options": ["Arto", "Marmalade", "Starlit", "Fortress"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The hidden track Arto (also known as Der Voghormia) is a traditional Armenian hymn."
        }
    },
    {
        "id": "q3125",
        "ru": {
            "text": "Как называлось стихотворение Daron Malakian, давшее первоначальное название группе?",
            "options": ["Victims of a Down", "System of a Down", "Soil of a Down", "Soul of Armenia"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Группа могла называться Victims of a Down — по стихотворению Малакяна, но позже Victims заменили на System."
        },
        "en": {
            "text": "What was the poem by Daron Malakian that originally inspired the band's name?",
            "options": ["Victims of a Down", "System of a Down", "Soil of a Down", "Soul of Armenia"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The band was nearly called Victims of a Down after Malakian's poem, but Victims was later changed to System."
        }
    },
    {
        "id": "q4068",
        "ru": {
            "text": "Как называлась группа, в которой вместе играли Serj Tankian и Daron Malakian до System of a Down?",
            "options": ["Soil", "Victims", "Chaos", "Foundation"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "До System of a Down Tankian и Malakian играли вместе в группе Soil, которая просуществовала недолго."
        },
        "en": {
            "text": "What was the band where Serj Tankian and Daron Malakian played together before System of a Down?",
            "options": ["Soil", "Victims", "Chaos", "Foundation"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Before System of a Down, Tankian and Malakian played together in the short-lived band Soil."
        }
    },
    {
        "id": "q5226",
        "ru": {
            "text": "На каком благотворительном сборнике появилась первая официальная запись System of a Down?",
            "options": ["Hay Enk", "Armenian Relief", "Voices of the Dead", "Metal for Charity"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "В 1997 году первый официальный трек группы вышел на сборнике Hay Enk, посвящённом памяти геноцида армян."
        },
        "en": {
            "text": "On which charity compilation did System of a Down's first official recording appear?",
            "options": ["Hay Enk", "Armenian Relief", "Voices of the Dead", "Metal for Charity"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "In 1997, the band's first official track appeared on Hay Enk, a compilation about the Armenian genocide."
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