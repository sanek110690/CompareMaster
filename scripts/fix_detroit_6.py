import json

batch = [
    {
        "id": "q1473",
        "ru": {
            "text": "Как называют трёх основоположников Detroit techno из пригорода Belleville?",
            "options": ["The Belleville Three", "The Techno Trinity", "The Motor City Three", "The Detroit Pioneers"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Juan Atkins, Derrick May и Kevin Saunderson из Belleville стали основателями Detroit techno."
        },
        "en": {
            "text": "What are the three founders of Detroit techno from Belleville called?",
            "options": ["The Belleville Three", "The Techno Trinity", "The Motor City Three", "The Detroit Pioneers"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Juan Atkins, Derrick May and Kevin Saunderson from Belleville founded the Detroit techno sound."
        }
    },
    {
        "id": "q3329",
        "ru": {
            "text": "Какая немецкая группа повлияла на звучание раннего Detroit techno?",
            "options": ["Tangerine Dream", "Kraftwerk", "Can", "Neu!"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "electronic",
            "explanation": "Belleville Three соединили холодные электронные текстуры Kraftwerk с фанком Parliament-Funkadelic."
        },
        "en": {
            "text": "Which German band influenced the sound of early Detroit techno?",
            "options": ["Tangerine Dream", "Kraftwerk", "Can", "Neu!"],
            "correctIndex": 1,
            "difficulty": 1,
            "genre": "electronic",
            "explanation": "The Belleville Three blended Kraftwerk's cold electronic textures with Parliament-Funkadelic's funk."
        }
    },
    {
        "id": "q3922",
        "ru": {
            "text": "Как назывался сборник 1988 года, закрепивший название «techno» как жанра?",
            "options": ["Techno! The New Dance Sound of Detroit", "Detroit Techno: The Early Years", "The Sound of the Motor City", "Techno Revolution"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Британский релиз сборника Techno! The New Dance Sound of Detroit популяризировал термин по всему миру."
        },
        "en": {
            "text": "What was the 1988 compilation called that cemented 'techno' as a genre name?",
            "options": ["Techno! The New Dance Sound of Detroit", "Detroit Techno: The Early Years", "The Sound of the Motor City", "Techno Revolution"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "The UK release of Techno! The New Dance Sound of Detroit popularized the term worldwide."
        }
    },
    {
        "id": "q3946",
        "ru": {
            "text": "Под каким псевдонимом Juan Atkins записал классическую No UFO's?",
            "options": ["Model 500", "Cybotron", "Rhythim Is Rhythim", "Metroplex"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Atkins основал лейбл Metroplex и записывался как Model 500; No UFO's стала знаковой записью."
        },
        "en": {
            "text": "Under what alias did Juan Atkins record the classic No UFO's?",
            "options": ["Model 500", "Cybotron", "Rhythim Is Rhythim", "Metroplex"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "Atkins founded Metroplex and recorded as Model 500; No UFO's became an iconic early techno track."
        }
    },
    {
        "id": "q4519",
        "ru": {
            "text": "Под каким псевдонимом Derrick May выпустил гимн Detroit techno Strings of Life?",
            "options": ["Model 500", "Rhythim Is Rhythim", "Inner City", "Transmat"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "May выпустил Strings of Life как Rhythim Is Rhythim в 1987 году — сочетание ритма, фортепиано и струнных."
        },
        "en": {
            "text": "Under what alias did Derrick May release the Detroit techno anthem Strings of Life?",
            "options": ["Model 500", "Rhythim Is Rhythim", "Inner City", "Transmat"],
            "correctIndex": 1,
            "difficulty": 3,
            "genre": "electronic",
            "explanation": "May released Strings of Life as Rhythim Is Rhythim in 1987 — a blend of rhythm, piano and strings."
        }
    },
    {
        "id": "q5869",
        "ru": {
            "text": "Как назывался коллектив Jeff Mills и Mike Banks, боровшийся против коммерциализации Detroit techno?",
            "options": ["Underground Resistance", "Detroit Techno Militia", "The Resistance", "Motor City Movement"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Underground Resistance поддерживал независимый экспериментальный дух детройтской сцены."
        },
        "en": {
            "text": "What was the collective founded by Jeff Mills and Mike Banks that opposed the commercialization of Detroit techno?",
            "options": ["Underground Resistance", "Detroit Techno Militia", "The Resistance", "Motor City Movement"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "electronic",
            "explanation": "Underground Resistance maintained the independent, experimental spirit of the Detroit scene."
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