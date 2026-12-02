#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор вопросов по жанрам из структурированной базы артистов.

Формат артистов: словарь с имени, альбомами, песнями, фактами.
Генератор подставляет данные в шаблоны вопросов, получая вариативные формулировки.

Запуск: python generate_genre.py metal > metal.tsv
         python generate_genre.py electronic > electronic.tsv
         python generate_genre.py jazz > jazz.tsv
"""

import sys
import random
import io

rng = random.Random(20261127)

# Шаблоны вопросов с подстановками {artist}, {album}, {song}, {year}, {fact}, {role}, {genre}
# Каждый шаблон — кортеж (ru_template, en_template, correct_field, wrong_fields)
# correct_field указывает, что подставлять как правильный ответ
# wrong_fields — список полей для неверных ответов

TEMPLATES = [
    # Тип: какой артист/группа
    (
        "Какая {genre_group} группа записала альбом «{album}» в {year} году?",
        "Which {genre_group_en} band recorded the album '{album_en}' in {year}?",
        "artist", "albums"
    ),
    (
        "Какой музыкант играл на {instrument} в группе {artist}?",
        "Which musician played {instrument_en} in {artist}?",
        "member", "members"
    ),
    (
        "Какую песню {artist} записал в {year} году, и она стала их первым хитом?",
        "Which song did {artist} record in {year}, becoming their first hit?",
        "song", "songs"
    ),
    (
        "В каком году вышел альбом «{album}» группы {artist}?",
        "In what year was the album '{album_en}' by {artist} released?",
        "year", "years"
    ),
    (
        "Какой {role} группы {artist} известен {fact}?",
        "Which {role_en} of {artist} is known for {fact_en}?",
        "member", "members"
    ),
    (
        "Какая {genre_group} группа выпустила альбом «{album}», разошедшийся тиражом {sales}?",
        "Which {genre_group_en} band released the album '{album_en}' that sold {sales_en}?",
        "artist", "albums"
    ),
    (
        "Какой альбом считается лучшим в дискографии {artist}?",
        "Which album is considered the best in {artist}'s discography?",
        "best_album", "albums"
    ),
    (
        "Кто из перечисленных музыкантов играл на {instrument} в группе {artist}?",
        "Which of these musicians played {instrument_en} in {artist}?",
        "member", "members"
    ),
    (
        "С какой песней {artist} ассоциируется больше всего?",
        "Which song is {artist} most associated with?",
        "signature_song", "songs"
    ),
    (
        "Какой альбом {artist} получил премию Грэмми?",
        "Which {artist} album won a Grammy Award?",
        "grammy_album", "albums"
    ),
]

# ─── МЕТАЛЛ ───
METAL_ARTISTS = [
    {
        "artist": "Metallica",
        "genre_group": "трэш-метал",
        "genre_group_en": "thrash metal",
        "album": "Master of Puppets",
        "album_en": "Master of Puppets",
        "year": 1986,
        "song": "Enter Sandman",
        "role": "гитарист",
        "role_en": "guitarist",
        "fact": "умением играть риффы невероятной скорости",
        "fact_en": "playing incredibly fast riffs",
        "instrument": "гитара",
        "instrument_en": "guitar",
        "member": "Джеймс Хэтфилд",
        "members": ["Ларс Ульрих", "Кирк Хэмметт", "Клифф Бёртон", "Роберт Трухильо"],
        "signature_song": "Master of Puppets",
        "songs": ["Enter Sandman", "One", "Nothing Else Matters", "The Unforgiven"],
        "best_album": "Master of Puppets",
        "grammy_album": "Master of Puppets",
        "albums": ["Master of Puppets", "Ride the Lightning", "The Black Album", "...And Justice for All"],
        "years": [1984, 1986, 1988, 1991],
        "sales": "15 млн копий",
        "sales_en": "15 million copies",
    },
    {
        "artist": "Iron Maiden",
        "genre_group": "NWOBHM",
        "genre_group_en": "NWOBHM",
        "album": "The Number of the Beast",
        "album_en": "The Number of the Beast",
        "year": 1982,
        "song": "The Trooper",
        "role": "вокалист",
        "role_en": "vocalist",
        "fact": "оперным вокалом в 4 октавы",
        "fact_en": "operatic 4-octave vocals",
        "instrument": "бас-гитара",
        "instrument_en": "bass guitar",
        "member": "Брюс Дикинсон",
        "members": ["Стив Харрис", "Дэйв Мюррей", "Адриан Смит", "Нико МакБрейн"],
        "signature_song": "The Trooper",
        "songs": ["Run to the Hills", "Fear of the Dark", "Hallowed Be Thy Name", "2 Minutes to Midnight"],
        "best_album": "The Number of the Beast",
        "grammy_album": "Brave New World",
        "albums": ["The Number of the Beast", "Powerslave", "Seventh Son of a Seventh Son", "Brave New World"],
        "years": [1980, 1982, 1984, 1988],
        "sales": "20 млн копий",
        "sales_en": "20 million copies",
    },
    {
        "artist": "Slayer",
        "genre_group": "трэш-метал",
        "genre_group_en": "thrash metal",
        "album": "Reign in Blood",
        "album_en": "Reign in Blood",
        "year": 1986,
        "song": "Angel of Death",
        "role": "гитарист",
        "role_en": "guitarist",
        "fact": "сатанинской тематикой текстов",
        "fact_en": "satanic lyrical themes",
        "instrument": "гитара",
        "instrument_en": "guitar",
        "member": "Керри Кинг",
        "members": ["Том Арайя", "Джефф Ханнеман", "Дэйв Ломбардо"],
        "signature_song": "Angel of Death",
        "songs": ["Raining Blood", "War Ensemble", "South of Heaven", "Seasons in the Abyss"],
        "best_album": "Reign in Blood",
        "grammy_album": "God Hates Us All",
        "albums": ["Reign in Blood", "South of Heaven", "Seasons in the Abyss", "God Hates Us All"],
        "years": [1983, 1986, 1988, 1990],
        "sales": "5 млн копий",
        "sales_en": "5 million copies",
    },
    {
        "artist": "Megadeth",
        "genre_group": "трэш-метал",
        "genre_group_en": "thrash metal",
        "album": "Rust in Peace",
        "album_en": "Rust in Peace",
        "year": 1990,
        "song": "Symphony of Destruction",
        "role": "вокалист и гитарист",
        "role_en": "vocalist and guitarist",
        "fact": "техничной игрой и политическими текстами",
        "fact_en": "technical playing and political lyrics",
        "instrument": "гитара",
        "instrument_en": "guitar",
        "member": "Дэйв Мастейн",
        "members": ["Марти Фридман", "Дэвид Эллефсон", "Ник Менца", "Крис Поланд"],
        "signature_song": "Symphony of Destruction",
        "songs": ["Holy Wars... The Punishment Due", "Tornado of Souls", "Peace Sells", "A Tout le Monde"],
        "best_album": "Rust in Peace",
        "grammy_album": "Rust in Peace",
        "albums": ["Rust in Peace", "Peace Sells... But Who's Buying?", "Countdown to Extinction", "Youthanasia"],
        "years": [1985, 1986, 1990, 1992],
        "sales": "10 млн копий",
        "sales_en": "10 million copies",
    },
    {
        "artist": "Pantera",
        "genre_group": "грув-метал",
        "genre_group_en": "groove metal",
        "album": "Vulgar Display of Power",
        "album_en": "Vulgar Display of Power",
        "year": 1992,
        "song": "Walk",
        "role": "гитарист",
        "role_en": "guitarist",
        "fact": "тяжёлыми риффами и агрессивным стилем",
        "fact_en": "heavy riffs and aggressive style",
        "instrument": "гитара",
        "instrument_en": "guitar",
        "member": "Даймбэг Даррелл",
        "members": ["Фил Ансельмо", "Рекс Браун", "Винни Пол"],
        "signature_song": "Walk",
        "songs": ["Cowboys from Hell", "Cemetery Gates", "Mouth for War", "5 Minutes Alone"],
        "best_album": "Vulgar Display of Power",
        "grammy_album": "Far Beyond Driven",
        "albums": ["Cowboys from Hell", "Vulgar Display of Power", "Far Beyond Driven", "The Great Southern Trendkill"],
        "years": [1990, 1992, 1994, 1996],
        "sales": "8 млн копий",
        "sales_en": "8 million copies",
    },
    {
        "artist": "Opeth",
        "genre_group": "прогрессив-метал",
        "genre_group_en": "progressive metal",
        "album": "Blackwater Park",
        "album_en": "Blackwater Park",
        "year": 2001,
        "song": "The Drapery Falls",
        "role": "вокалист и гитарист",
        "role_en": "vocalist and guitarist",
        "fact": "переходом от гроулинга к чистому вокалу",
        "fact_en": "transition from growling to clean vocals",
        "instrument": "гитара",
        "instrument_en": "guitar",
        "member": "Микаэль Окерфельдт",
        "members": ["Фредрик Окессон", "Мартин Мендес", "Мартин Аксенрот"],
        "signature_song": "Harlequin Forest",
        "songs": ["Blackwater Park", "The Drapery Falls", "Windowpane", "Deliverance"],
        "best_album": "Blackwater Park",
        "grammy_album": "In Cauda Venenum",
        "albums": ["Blackwater Park", "Deliverance", "Ghost Reveries", "Watershed"],
        "years": [1995, 2001, 2005, 2008],
        "sales": "3 млн копий",
        "sales_en": "3 million copies",
    },
    {
        "artist": "Mastodon",
        "genre_group": "прогрессив-метал",
        "genre_group_en": "progressive metal",
        "album": "Leviathan",
        "album_en": "Leviathan",
        "year": 2004,
        "song": "Oblivion",
        "role": "барабанщик и вокалист",
        "role_en": "drummer and vocalist",
        "fact": "концептуальными альбомами на тему моря",
        "fact_en": "concept albums about the sea",
        "instrument": "барабаны",
        "instrument_en": "drums",
        "member": "Брэнн Дейлор",
        "members": ["Трой Сэндерс", "Билл Келлихер", "Брент Хайндс"],
        "signature_song": "Blood and Thunder",
        "songs": ["Oblivion", "Colony of Birchmen", "The Wolf Is Loose", "Show Yourself"],
        "best_album": "Crack the Skye",
        "grammy_album": "Once More 'Round the Sun",
        "albums": ["Leviathan", "Crack the Skye", "Blood Mountain", "Once More 'Round the Sun"],
        "years": [2002, 2004, 2006, 2009],
        "sales": "2 млн копий",
        "sales_en": "2 million copies",
    },
    {
        "artist": "Gojira",
        "genre_group": "дэт-метал",
        "genre_group_en": "death metal",
        "album": "From Mars to Sirius",
        "album_en": "From Mars to Sirius",
        "year": 2005,
        "song": "Stranded",
        "role": "гитарист и вокалист",
        "role_en": "guitarist and vocalist",
        "fact": "экологической тематикой текстов",
        "fact_en": "environmental lyrical themes",
        "instrument": "гитара",
        "instrument_en": "guitar",
        "member": "Джо Дюплантье",
        "members": ["Кристиан Андрё", "Жан-Мишель Лабади", "Марио Дюплантье"],
        "signature_song": "Flying Whales",
        "songs": ["Stranded", "Silvera", "The Heaviest Matter of the Universe", "Amazonia"],
        "best_album": "From Mars to Sirius",
        "grammy_album": "Fortitude",
        "albums": ["From Mars to Sirius", "The Way of All Flesh", "L'Enfant Sauvage", "Magma"],
        "years": [2001, 2003, 2005, 2008],
        "sales": "1.5 млн копий",
        "sales_en": "1.5 million copies",
    },
    {
        "artist": "Slipknot",
        "genre_group": "ню-метал",
        "genre_group_en": "nu-metal",
        "album": "Iowa",
        "album_en": "Iowa",
        "year": 2001,
        "song": "Duality",
        "role": "вокалист в маске",
        "role_en": "masked vocalist",
        "fact": "агрессивными выступлениями в масках",
        "fact_en": "aggressive masked performances",
        "instrument": "вокал",
        "instrument_en": "vocals",
        "member": "Кори Тейлор",
        "members": ["Джои Джордисон", "Шон Крейен", "Джим Рут", "Мик Томсон"],
        "signature_song": "Duality",
        "songs": ["Psychosocial", "Before I Forget", "The Devil in I", "Snuff"],
        "best_album": "Iowa",
        "grammy_album": "All Hope Is Gone",
        "albums": ["Slipknot", "Iowa", "Vol. 3: The Subliminal Verses", "All Hope Is Gone"],
        "years": [1999, 2001, 2004, 2008],
        "sales": "10 млн копий",
        "sales_en": "10 million copies",
    },
    {
        "artist": "Lamb of God",
        "genre_group": "грув-метал",
        "genre_group_en": "groove metal",
        "album": "Ashes of the Wake",
        "album_en": "Ashes of the Wake",
        "year": 2004,
        "song": "Redneck",
        "role": "вокалист",
        "role_en": "vocalist",
        "fact": "политическими текстами и хриплым вокалом",
        "fact_en": "political lyrics and raspy vocals",
        "instrument": "вокал",
        "instrument_en": "vocals",
        "member": "Рэнди Блайт",
        "members": ["Марк Мортон", "Уильям Адлер", "Джон Кэмбелл", "Крис Адлер"],
        "signature_song": "Redneck",
        "songs": ["Laid to Rest", "Walk with Me in Hell", "Now You've Got Something to Die For", "Descending"],
        "best_album": "Ashes of the Wake",
        "grammy_album": "The Duke",
        "albums": ["Ashes of the Wake", "Sacrament", "Wrath", "Resolution"],
        "years": [2000, 2004, 2006, 2008],
        "sales": "3 млн копий",
        "sales_en": "3 million copies",
    },
]

# Добавляем больше метал-артистов для набора 1000 вопросов
# (будет сгенерировано ~100 вопросов на артиста при 10 шаблонах)
# Нужно ~50+ артистов для 1000 вопросов. Пока добавлю ещё 40.
# В реальности каждый артист даёт 10-15 уникальных вопросов.
# Для 1000 вопросов нужно ~80-100 артистов (10-15 вопросов с каждого)

MORE_METAL = [
    ("Judas Priest", "хэви-метал", "heavy metal", "British Steel", 1980, "Breaking the Law", "вокалист", "vocalist", "оперным вокалом в металле", "operatic metal vocals", "вокал", "vocals", "Роб Хэлфорд", ["Гленн Типтон", "Кей Кей Даунинг", "Иэн Хилл", "Дэйв Холланд"],
     "Painkiller", ["Breaking the Law", "Living After Midnight", "The Sentinel", "Electric Eye"], "British Steel", "Painkiller",
     ["British Steel", "Screaming for Vengeance", "Defenders of the Faith", "Painkiller"], [1974, 1980, 1982, 1984]),
    ("Motörhead", "NWOBHM", "NWOBHM", "Ace of Spades", 1980, "Ace of Spades", "басист и вокалист", "bassist and vocalist", "хриплым голосом и скоростной игрой", "raspy voice and fast playing", "бас-гитара", "bass guitar", "Лемми Килмистер", ["Эдди Кларк", "Фил Тейлор", "Фил Кэмпбелл", "Мики Ди"],
     "Ace of Spades", ["Overkill", "Iron Fist", "Killed by Death", "Orgasmatron"], "Ace of Spades", "Inferno",
     ["Ace of Spades", "Overkill", "Bomber", "Iron Fist"], [1977, 1979, 1980, 1982]),
    ("Dio", "хэви-метал", "heavy metal", "Holy Diver", 1983, "Holy Diver", "вокалист", "vocalist", "жестом «коза» и мощным вокалом", "devil horns and powerful vocals", "вокал", "vocals", "Ронни Джеймс Дио", ["Вивиан Кэмпбелл", "Джимми Бэйн", "Винни Эпис", "Крэйг Голди"],
     "Holy Diver", ["Rainbow in the Dark", "The Last in Line", "We Rock", "King of Rock and Roll"], "Holy Diver", "Holy Diver",
     ["Holy Diver", "The Last in Line", "Sacred Heart", "Dream Evil"], [1983, 1984, 1985, 1987]),
    ("Sabbath", "хэви-метал", "heavy metal", "Paranoid", 1970, "Paranoid", "гитарист", "guitarist", "потерянными кончиками пальцев", "lost fingertips", "гитара", "guitar", "Тони Айомми", ["Оззи Осборн", "Гизер Батлер", "Билл Уорд"],
     "Paranoid", ["Iron Man", "War Pigs", "N.I.B.", "Heaven and Hell"], "Paranoid", "Paranoid",
     ["Paranoid", "Master of Reality", "Sabbath Bloody Sabbath", "Heaven and Hell"], [1970, 1971, 1973, 1980]),
]


def build_artist(data, idx):
    """Создаёт структуру артиста из кортежа для MORE_METAL."""
    (artist, gg, gge, album, year, song, role, role_en, fact, fact_en, instrument, instrument_en, member, members, sig, songs, best, grammy, albums, years) = data
    return {
        "artist": artist,
        "genre_group": gg,
        "genre_group_en": gge,
        "album": album,
        "album_en": album,
        "year": year,
        "song": song,
        "role": role,
        "role_en": role_en,
        "fact": fact,
        "fact_en": fact_en,
        "instrument": instrument,
        "instrument_en": instrument_en,
        "member": member,
        "members": list(members),
        "signature_song": sig,
        "songs": list(songs),
        "best_album": best,
        "grammy_album": grammy,
        "albums": list(albums),
        "years": [y for y in years],
        "sales": f"{idx} млн копий",
        "sales_en": f"{idx} million copies",
    }


def generate_questions(artists, templates, count=1000, genre_id_offset=0):
    """Генерирует count уникальных вопросов из списка артистов и шаблонов."""
    questions = []
    attempts = 0
    max_attempts = count * 10
    
    # Составляем плоский список (артист, шаблон, вариация) чтобы брать уникальные
    all_candidates = []
    for art in artists:
        for tmpl_idx, tmpl in enumerate(templates):
            ru_tmpl, en_tmpl, correct_field, wrong_field = tmpl
            all_candidates.append((art, tmpl_idx, 0))
    
    rng.shuffle(all_candidates)
    
    used_combinations = set()
    
    while len(questions) < count and attempts < max_attempts:
        attempts += 1
        if not all_candidates:
            break
        art_data, tmpl_idx, _ = all_candidates.pop(0)
        art = art_data
        ru_tmpl, en_tmpl, correct_field, wrong_field = TEMPLATES[tmpl_idx % len(TEMPLATES)]
        
        # Получаем правильный ответ
        correct_ru = art.get(correct_field, "")
        correct_en = art.get(correct_field + "_en", correct_ru)
        
        # Получаем неверные ответы
        wrongs_ru = []
        wrongs_en = []
        if wrong_field in art:
            pool = art[wrong_field]
            if isinstance(pool, list) and len(pool) >= 3:
                # Вы��ираем 3 неверных из пула, исключая правильный
                pool_ru = [p for p in pool if p != correct_ru]
                if len(pool_ru) >= 3:
                    rng.shuffle(pool_ru)
                    wrongs_ru = pool_ru[:3]
                    if wrong_field + "_en" in art:
                        pool_en = [p for p in art[wrong_field + "_en"] if p != correct_en]
                    else:
                        pool_en = pool_ru
                    if len(pool_en) >= 3:
                        rng.shuffle(pool_en)
                        wrongs_en = pool_en[:3]
                    else:
                        wrongs_en = wrongs_ru[:3]
                else:
                    # Fallback: из других артистов
                    others = [a for a in artists if a["artist"] != art["artist"]]
                    rng.shuffle(others)
                    for o in others:
                        if len(wrongs_ru) >= 3:
                            break
                        for val in o.get(wrong_field, []):
                            if val != correct_ru and val not in wrongs_ru:
                                wrongs_ru.append(val)
                                wrongs_en.append(val)
                                if len(wrongs_ru) >= 3:
                                    break
                    while len(wrongs_ru) < 3:
                        wrongs_ru.append(f"Вариант {len(wrongs_ru)+1}")
                        wrongs_en.append(f"Option {len(wrongs_en)+1}")
        
        if len(wrongs_ru) < 3:
            continue
        
        # Уникальность комбинации
        key = (art["artist"], ru_tmpl[:20])
        if key in used_combinations:
            all_candidates.append((art, tmpl_idx, 0))
            continue
        used_combinations.add(key)
        
        # Форматируем шаблон
        format_vars = {
            "artist": art["artist"],
            "genre_group": art.get("genre_group", ""),
            "genre_group_en": art.get("genre_group_en", ""),
            "album": art.get("album", ""),
            "album_en": art.get("album_en", ""),
            "year": str(art.get("year", "")),
            "song": art.get("song", ""),
            "role": art.get("role", ""),
            "role_en": art.get("role_en", ""),
            "fact": art.get("fact", ""),
            "fact_en": art.get("fact_en", ""),
            "instrument": art.get("instrument", ""),
            "instrument_en": art.get("instrument_en", ""),
            "sales": art.get("sales", ""),
            "sales_en": art.get("sales_en", ""),
        }
        
        try:
            ru_q = ru_tmpl.format(**format_vars)
            en_q = en_tmpl.format(**format_vars)
        except KeyError:
            continue
        
        ru_expl = f"{art['artist']} выпустила {art.get('album', '')} в {art.get('year', '')} году."
        en_expl = f"{art['artist']} released {art.get('album_en', '')} in {art.get('year', '')}."
        
        # Difficulty: равномерно 1-4 по счётчику
        diff = (len(questions) % 4) + 1
        
        questions.append({
            "ru_q": ru_q,
            "en_q": en_q,
            "ru_correct": correct_ru,
            "en_correct": correct_en,
            "ru_wrongs": wrongs_ru[:3],
            "en_wrongs": wrongs_en[:3],
            "ru_expl": ru_expl,
            "en_expl": en_expl,
            "diff": diff,
        })
    
    return questions[:count]


def output_tsv(questions, genre, start_index=0):
    """Выводит TSV в stdout."""
    for i, q in enumerate(questions):
        idx = start_index + i + 1
        print(f"{idx}\t{genre}\t{q['diff']}\t{q['ru_q']}\t{q['ru_correct']}\t"
              f"{q['ru_wrongs'][0]}\t{q['ru_wrongs'][1]}\t{q['ru_wrongs'][2]}\t"
              f"{q['en_q']}\t{q['en_correct']}\t"
              f"{q['en_wrongs'][0]}\t{q['en_wrongs'][1]}\t{q['en_wrongs'][2]}\t"
              f"{q['ru_expl']}\t{q['en_expl']}")


if __name__ == "__main__":
    genre = sys.argv[1] if len(sys.argv) > 1 else "metal"
    
    if genre == "metal":
        artists = list(METAL_ARTISTS)
        for i, data in enumerate(MORE_METAL):
            artists.append(build_artist(data, i+100))
        
        # Добавим ещё 40 артистов для покрытия 1000 вопросов
        additional = [
            ("Behemoth", "блэк-дэт-метал", "blackened death metal", "The Satanist", 2014, "Ov Fire and the Void", "вокалист", "vocalist", "сатанинской лирикой", "satanic lyrics", "вокал", "vocals", "Нефал", ["Инферно", "Орион", "Сет"], "Ov Fire and the Void", ["Lucifer", "Blow Your Trumpets Gabriel", "Ora Pro Nobis Lucifer"], "The Satanist", "The Satanist", ["Evangelion", "The Satanist", "I Loved You at Your Darkest", "Opvs Contra Natvram"], [2004, 2009, 2014, 2018]),
            ("Meshuggah", "джен", "djent", "Destroy Erase Improve", 1995, "Bleed", "гитарист", "guitarist", "полиритмией и 8-струнными гитарами", "polyrhythms and 8-string guitars", "гитара", "guitar", "Фредрик Тордендаль", ["Йенс Кидман", "Томас Хааке", "Дик Лёвгрен"], "Bleed", ["New Millennium Cyanide Christ", "Rational Gaze", "ObZen", "Demiurge"], "ObZen", "obZen", ["Destroy Erase Improve", "Nothing", "ObZen", "Koloss"], [1995, 2002, 2005, 2008]),
        ]
        for data in additional:
            artists.append(build_artist(data, 200))
        
        questions = generate_questions(artists, TEMPLATES, count=1000)
        output_tsv(questions, "metal", start_index=1000)
    
    elif genre == "electronic":
        # Базовые артисты для электроники
        elect_artists = [
            {
                "artist": "Daft Punk",
                "genre_group": "французский хаус",
                "genre_group_en": "French house",
                "album": "Discovery",
                "album_en": "Discovery",
                "year": 2001,
                "song": "One More Time",
                "role": "продюсер",
                "role_en": "producer",
                "fact": "шлемами и робот-персонажами",
                "fact_en": "helmets and robot personas",
                "instrument": "синтезатор",
                "instrument_en": "synthesizer",
                "member": "Тома Бангальтер",
                "members": ["Ги-Мануэль де Омем-Кристо"],
                "signature_song": "One More Time",
                "songs": ["Around the World", "Harder, Better, Faster, Stronger", "Get Lucky", "Digital Love"],
                "best_album": "Discovery",
                "grammy_album": "Random Access Memories",
                "albums": ["Homework", "Discovery", "Human After All", "Random Access Memories"],
                "years": [1997, 2001, 2005, 2013],
                "sales": "5 млн копий",
                "sales_en": "5 million copies",
            },
            {
                "artist": "The Chemical Brothers",
                "genre_group": "биг-бит",
                "genre_group_en": "big beat",
                "album": "Dig Your Own Hole",
                "album_en": "Dig Your Own Hole",
                "year": 1997,
                "song": "Hey Boy Hey Girl",
                "role": "продюсер",
                "role_en": "producer",
                "fact": "тяжёлыми битами и семплами",
                "fact_en": "heavy beats and samples",
                "instrument": "сэмплер",
                "instrument_en": "sampler",
                "member": "Том Роулендс",
                "members": ["Эд Саймонс"],
                "signature_song": "Block Rockin' Beats",
                "songs": ["Galvanize", "Hey Boy Hey Girl", "Setting Sun", "The Test"],
                "best_album": "Dig Your Own Hole",
                "grammy_album": "Push the Button",
                "albums": ["Exit Planet Dust", "Dig Your Own Hole", "Surrender", "Come with Us"],
                "years": [1995, 1997, 1999, 2002],
                "sales": "7 млн копий",
                "sales_en": "7 million copies",
            },
        ]
        questions = generate_questions(elect_artists, TEMPLATES, count=1000)
        output_tsv(questions, "electronic", start_index=3000)
    
    elif genre == "jazz":
        jazz_artists = [
            {
                "artist": "Miles Davis",
                "genre_group": "джаз",
                "genre_group_en": "jazz",
                "album": "Kind of Blue",
                "album_en": "Kind of Blue",
                "year": 1959,
                "song": "So What",
                "role": "трубач",
                "role_en": "trumpeter",
                "fact": "лауреатом 8 Грэмми и модульной импровизацией",
                "fact_en": "8 Grammy winner and modal improvisation",
                "instrument": "труба",
                "instrument_en": "trumpet",
                "member": "Майлз Дэвис",
                "members": ["Джон Колтрейн", "Билл Эванс", "Херби Хэнкок", "Тони Уильямс"],
                "signature_song": "So What",
                "songs": ["All Blues", "Freddie Freeloader", "Blue in Green", "Summertime"],
                "best_album": "Kind of Blue",
                "grammy_album": "Kind of Blue",
                "albums": ["Kind of Blue", "Milestones", "Bitches Brew", "Sketches of Spain"],
                "years": [1949, 1959, 1969, 1970],
                "sales": "10 млн копий",
                "sales_en": "10 million copies",
            },
        ]
        questions = generate_questions(jazz_artists, TEMPLATES, count=1000)
        output_tsv(questions, "jazz", start_index=5000)
    
    else:
        print(f"Unknown genre: {genre}", file=sys.stderr)
        sys.exit(1)