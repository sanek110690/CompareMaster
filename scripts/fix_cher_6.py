import json

batch = [
    {
        "id": "q2195",
        "ru": {
            "text": "Какой эффект сделал вокал Шер в песне Believe узнаваемым?",
            "options": ["Реверберация", "Auto-Tune", "Дисторшн", "Хорус"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "Продюсер Mark Taylor выкрутил настройки Auto-Tune так, что голос начал резко перескакивать между нотами."
        },
        "en": {
            "text": "What effect made Cher's vocal on Believe so distinctive?",
            "options": ["Reverb", "Auto-Tune", "Distortion", "Chorus"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "pop",
            "explanation": "Producer Mark Taylor pushed Auto-Tune settings until Cher's voice jumped abruptly between notes."
        }
    },
    {
        "id": "q2619",
        "ru": {
            "text": "За сколько лет до выхода Believe появилась её ранняя версия?",
            "options": ["За 2 года", "За 5 лет", "За 8 лет", "За 10 лет"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Brian Higgins создал раннюю версию примерно в 1990 году — за 8 лет до релиза альбома."
        },
        "en": {
            "text": "How many years before its release was the early version of Believe written?",
            "options": ["2 years", "5 years", "8 years", "10 years"],
            "correctIndex": 2,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Brian Higgins created an early version around 1990 — 8 years before the album came out."
        }
    },
    {
        "id": "q3847",
        "ru": {
            "text": "Кто настоял на сохранении необычного Auto-Tune эффекта в Believe?",
            "options": ["Продюсер", "Сама Шер", "Лейбл", "Автор песни"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Продюсеры сомневались, но Cher категорически отказалась убирать роботизированный эффект."
        },
        "en": {
            "text": "Who insisted on keeping the unusual Auto-Tune effect on Believe?",
            "options": ["The producer", "Cher herself", "The label", "The songwriter"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Producers had doubts, but Cher flatly refused to remove the robotic effect."
        }
    },
    {
        "id": "q4586",
        "ru": {
            "text": "В какой студии в Англии записали хит Шер Believe?",
            "options": ["Abbey Road", "Dreamhouse Studios", "AIR Studios", "Olympic Studios"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Песню записали в Dreamhouse Studios продюсеров Mark Taylor и Brian Rawling в графстве Суррей."
        },
        "en": {
            "text": "At which English studio was Cher's hit Believe recorded?",
            "options": ["Abbey Road", "Dreamhouse Studios", "AIR Studios", "Olympic Studios"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "The song was recorded at Dreamhouse Studios by producers Mark Taylor and Brian Rawling in Surrey."
        }
    },
    {
        "id": "q4750",
        "ru": {
            "text": "С какой британской поп-группой известна продюсерская команда Xenomania, один из авторов Believe?",
            "options": ["Spice Girls", "Girls Aloud", "Sugababes", "Little Mix"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Brian Higgins из Xenomania позже создавал хиты для Girls Aloud и других британских поп-групп."
        },
        "en": {
            "text": "Which British pop group is the Xenomania production team (co-writers of Believe) best known for working with?",
            "options": ["Spice Girls", "Girls Aloud", "Sugababes", "Little Mix"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "pop",
            "explanation": "Brian Higgins of Xenomania later produced hits for Girls Aloud and other British pop acts."
        }
    },
    {
        "id": "q4939",
        "ru": {
            "text": "Какую премию Grammy получила Шер за песню Believe в 2000 году?",
            "options": ["Поп-альбом года", "Лучшая танцевальная запись", "Лучшее поп-исполнение", "Песня года"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Believe победила в категории Best Dance Recording — это единственная Grammy в карьере Cher."
        },
        "en": {
            "text": "Which Grammy award did Cher win for Believe in 2000?",
            "options": ["Pop Album of the Year", "Best Dance Recording", "Best Pop Performance", "Song of the Year"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "pop",
            "explanation": "Believe won Best Dance Recording — Cher's first and only Grammy to date."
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