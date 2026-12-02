import json

batch = [
    {
        "id": "q0191",
        "ru": {
            "text": "Как первоначально называлась группа Accept до смены названия?",
            "options": ["Band X", "The X", "Accept One", "Metal X"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Accept образовались в Золингене под названием Band X, а Accept выбрали после альбома Chicken Shack."
        },
        "en": {
            "text": "What was Accept's original name before changing to Accept?",
            "options": ["Band X", "The X", "Accept One", "Metal X"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Accept formed in Solingen as Band X, choosing 'Accept' after seeing a Chicken Shack album."
        }
    },
    {
        "id": "q0721",
        "ru": {
            "text": "Под каким псевдонимом Gaby Hauke писала тексты для Accept?",
            "options": ["Deaffy", "Maggie", "Luna", "Raven"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Gaby Hauke, менеджер группы и жена гитариста Wolf Hoffmann, писала тексты как Deaffy."
        },
        "en": {
            "text": "What pseudonym did Gaby Hauke use when writing lyrics for Accept?",
            "options": ["Deaffy", "Maggie", "Luna", "Raven"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Gaby Hauke, the band's manager and Wolf Hoffmann's wife, wrote lyrics under the name Deaffy."
        }
    },
    {
        "id": "q0933",
        "ru": {
            "text": "Какой музыкальный журнал вдохновил Accept на название хита Balls to the Wall?",
            "options": ["Rolling Stone", "Kerrang!", "NME", "Metal Hammer"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Gaby Hauke заметила фразу «balls to the wall» в статье Kerrang! об Accept, и Hoffmann написал рифф."
        },
        "en": {
            "text": "Which music magazine inspired Accept's hit Balls to the Wall title?",
            "options": ["Rolling Stone", "Kerrang!", "NME", "Metal Hammer"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Gaby Hauke saw the phrase 'balls to the wall' in a Kerrang! article about Accept, and Hoffmann wrote the riff."
        }
    },
    {
        "id": "q1618",
        "ru": {
            "text": "Кем был мужчина, изображённый на обложке альбома Balls to the Wall?",
            "options": ["Участником Accept", "Боксёром и тренером", "Фотографом группы", "Продюсером"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Моделью для обложки был боксёр и персональный тренер, а не музыкант Accept."
        },
        "en": {
            "text": "Who was the man featured on the cover of Balls to the Wall?",
            "options": ["A member of Accept", "A boxer and personal trainer", "The band's photographer", "The producer"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "The cover model was a boxer and personal trainer, not a member of Accept."
        }
    },
    {
        "id": "q2853",
        "ru": {
            "text": "Какая немецкая народная песня звучит во вступлении Fast as a Shark?",
            "options": ["Die Gedanken sind frei", "Ein Heller und ein Batzen", "Oh du lieber Augustin", "Kein schöner Land"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "metal",
            "explanation": "Перед металлическим риффом звучит старинная песня Ein Heller und ein Batzen, спетая продюсером Dieter Dierks."
        },
        "en": {
            "text": "Which German folk song opens Accept's Fast as a Shark?",
            "options": ["Die Gedanken sind frei", "Ein Heller und ein Batzen", "Oh du lieber Augustin", "Kein schöner Land"],
            "correctIndex": 1,
            "difficulty": 4,
            "genre": "metal",
            "explanation": "An old German folk song Ein Heller und ein Batzen plays before the metal riff, sung by producer Dieter Dierks."
        }
    },
    {
        "id": "q3228",
        "ru": {
            "text": "Какая мелодия Бетховена использована в гитарном соло песни Metal Heart?",
            "options": ["Лунная соната", "К Элизе", "Ода к радости", "Симфония № 5"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "В Metal Heart (1985) Wolf Hoffmann сыграл в соло мелодию «К Элизе» Бетховена."
        },
        "en": {
            "text": "Which Beethoven melody appears in the guitar solo of Accept's Metal Heart?",
            "options": ["Moonlight Sonata", "Für Elise", "Ode to Joy", "Symphony No. 5"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "In Metal Heart (1985), Wolf Hoffmann quotes Beethoven's Für Elise in his guitar solo."
        }
    },
    {
        "id": "q4413",
        "ru": {
            "text": "В каких двух странах альбом Balls to the Wall получил золотой статус?",
            "options": ["Германия и Франция", "США и Канада", "Великобритания и Австралия", "Япония и Италия"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Balls to the Wall (1983) получил золотой статус в США и Канаде — главный коммерческий успех Accept."
        },
        "en": {
            "text": "In which two countries did Balls to the Wall achieve gold status?",
            "options": ["Germany and France", "USA and Canada", "UK and Australia", "Japan and Italy"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Balls to the Wall (1983) went gold in the US and Canada — Accept's biggest commercial achievement."
        }
    },
    {
        "id": "q5354",
        "ru": {
            "text": "Кто стал новым вокалистом Accept после возвращения группы в 2009 году?",
            "options": ["Udo Dirkschneider", "Mark Tornillo", "Michael Kiske", "Andi Deris"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "После перерыва Accept вернулись с американским вокалистом Mark Tornillo; первый а��ьбом — Blood of the Nations (2010)."
        },
        "en": {
            "text": "Who became Accept's vocalist after the band's return in 2009?",
            "options": ["Udo Dirkschneider", "Mark Tornillo", "Michael Kiske", "Andi Deris"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "After a hiatus, Accept returned with American vocalist Mark Tornillo; first album was Blood of the Nations (2010)."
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