import json

batch = [
    {
        "id": "q0718",
        "ru": {
            "text": "Какой режиссёр снял фильм, вдохновивший название альбома Paradise Lost Gothic?",
            "options": ["Кен Рассел", "Клайв Баркер", "Дэвид Кроненберг", "Питер Гринуэй"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Гитарист Gregor Mackintosh предложил название после просмотра фильма Кена Рассела Gothic (1986) о встрече Шелли и Байрона."
        },
        "en": {
            "text": "Which director made the film that inspired the title of Paradise Lost's Gothic?",
            "options": ["Ken Russell", "Clive Barker", "David Cronenberg", "Peter Greenaway"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Guitarist Gregor Mackintosh suggested the title after watching Ken Russell's Gothic (1986) about Shelley and Byron."
        }
    },
    {
        "id": "q0719",
        "ru": {
            "text": "Какой музыкальный стиль Paradise Lost добавили к дум- и дэт-металу на альбоме Gothic?",
            "options": ["Пост-панк", "Готик-рок", "Электроника", "Фолк"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Paradise Lost не планировали создавать новый жанр — они просто экспериментировали, добавив готик-рок к своему звучанию."
        },
        "en": {
            "text": "Which musical style did Paradise Lost add to doom and death metal on Gothic?",
            "options": ["Post-punk", "Gothic rock", "Electronic", "Folk"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Paradise Lost didn't plan to create a new genre — they just experimented by adding gothic rock to their sound."
        }
    },
    {
        "id": "q1095",
        "ru": {
            "text": "Как звали приглашённую вокалистку, исполнившую женский вокал на альбоме Gothic?",
            "options": ["Сара Мэрион", "Энн Хэтуэй", "Лиза Джеррард", "Ширли Мэнсон"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Sarah Marrion исполнила вокал на трёх композициях: Gothic, The Painless и Shattered."
        },
        "en": {
            "text": "What was the name of the guest vocalist who sang on Paradise Lost's Gothic?",
            "options": ["Sarah Marrion", "Anne Hathaway", "Lisa Gerrard", "Shirley Manson"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "Sarah Marrion provided vocals on three tracks: Gothic, The Painless and Shattered."
        }
    },
    {
        "id": "q1982",
        "ru": {
            "text": "Как назывался оркестр, участвовавший в записи альбома Paradise Lost Gothic?",
            "options": ["The Raptured Symphony Orchestra", "The London Session Orchestra", "The Philharmonia Orchestra", "The Prague Symphony"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The Raptured Symphony Orchestra привлекли для оркестровых партий, создавших мрачную атмосферу."
        },
        "en": {
            "text": "What was the name of the orchestra that performed on Paradise Lost's Gothic?",
            "options": ["The Raptured Symphony Orchestra", "The London Session Orchestra", "The Philharmonia Orchestra", "The Prague Symphony"],
            "correctIndex": 0,
            "difficulty": 3,
            "genre": "metal",
            "explanation": "The Raptured Symphony Orchestra was brought in for orchestral parts, creating a dark atmosphere."
        }
    },
    {
        "id": "q3655",
        "ru": {
            "text": "В какой студии в Йоркшире записывали альбом Paradise Lost Gothic?",
            "options": ["Abbey Road", "Academy Studios", "Sunset Sound", "Rockfield"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Academy Studios в Йоркшире — там же записывались My Dying Bride, Anathema и Cradle of Filth."
        },
        "en": {
            "text": "At which Yorkshire studio was Paradise Lost's Gothic recorded?",
            "options": ["Abbey Road", "Academy Studios", "Sunset Sound", "Rockfield"],
            "correctIndex": 1,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Academy Studios in Yorkshire — also used by My Dying Bride, Anathema and Cradle of Filth."
        }
    },
    {
        "id": "q5406",
        "ru": {
            "text": "Какая британская дум-метал-группа вдохновилась выступлением Paradise Lost и позже стала классикой жанра?",
            "options": ["My Dying Bride", "Anathema", "Cathedral", "Electric Wizard"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Matt Archer вспоминал, что My Dying Bride вдохновились выступлением Paradise Lost в Брэдфорде в 1990–1991 годах."
        },
        "en": {
            "text": "Which British doom metal band was inspired by a Paradise Lost show and later became a genre classic?",
            "options": ["My Dying Bride", "Anathema", "Cathedral", "Electric Wizard"],
            "correctIndex": 0,
            "difficulty": 2,
            "genre": "metal",
            "explanation": "Matt Archer recalled that My Dying Bride was inspired by a Paradise Lost show in Bradford in 1990–1991."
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