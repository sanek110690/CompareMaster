#!/usr/bin/env python3
"""
Replace batch-generated questions (q6001+) with unique questions from our artist database.
"""
import json, os, re, random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'regenerate_report.txt'), 'w', encoding='utf-8')

random.seed(20261128)

# === ARTIST DATABASE ===
POP = [
    ("Michael Jackson", 1980, "pop", 13, 5, 50, "Имел синдром витилиго", "Thriller: 100 млн копий"),
    ("Madonna", 1985, "pop", 7, 0, 0, "Носила конусообразный бюстгалтер от Gaultier", "Самая продаваемая певица 400 млн"),
    ("Beyonce", 2010, "pop", 32, 0, 0, "Тейлор прервала VMA 2009", "Рекорд по Грэмми среди женщин 32"),
    ("Taylor Swift", 2014, "pop", 14, 0, 0, "Кота зовут Meredith Grey", "4 Альбома года Грэмми рекорд"),
    ("Lady Gaga", 2010, "pop", 13, 0, 0, "Носила платье из сырого мяса", "Главная поп-звезда 2010-х"),
    ("Rihanna", 2010, "pop", 9, 0, 0, "Бросила музыку ради Fenty", "14 песен 1 в Billboard"),
    ("Adele", 2015, "pop", 16, 0, 0, "Похудела на 45 кг после развода", "Альбом 21 продан 31 млн"),
    ("Britney Spears", 2000, "pop", 1, 0, 0, "Брилась наголо в 2007", "Baby One Time 30 млн"),
    ("Elvis Presley", 1960, "pop", 3, 0, 42, "Познакомился с Присциллой в 14", "600 млн записей"),
    ("Prince", 1985, "pop", 7, 0, 57, "Сменил имя на символ", "Purple Rain саундтрек 1"),
    ("Whitney Houston", 1990, "pop", 6, 0, 48, "Пела гимн США в 1991", "Самая награждаемая 90-х"),
    ("Mariah Carey", 1995, "pop", 5, 0, 0, "Хит All I Want for Christmas", "19 песен 1 в Billboard"),
    ("Freddie Mercury", 1980, "pop", 4, 4, 45, "Концерт для бабушки в Занзибаре", "Queen продали 300 млн"),
    ("Elton John", 1975, "pop", 5, 0, 0, "Дрался с Джоном Ленноном", "Rocket Man хит"),
    ("Shakira", 2005, "pop", 4, 0, 0, "Пела на 4 языках", "Hips Don't Lie 1 млрд"),
    ("Bruno Mars", 2015, "pop", 11, 0, 0, "Вырос в семье музыкантов", "Uptown Funk 500 млн"),
    ("Dua Lipa", 2020, "pop", 3, 0, 0, "Подрабатывала моделью", "Future Nostalgia альбом 2020"),
    ("Justin Bieber", 2012, "pop", 2, 0, 0, "Найден через YouTube", "Baby 2 млрд YouTube"),
    ("Selena Gomez", 2016, "pop", 0, 0, 0, "Страдает от волчанки", "Rare альбом 1"),
    ("Miley Cyrus", 2013, "pop", 0, 0, 0, "Была Ханна Монтана", "Wrecking Ball хит"),
    ("Kylie Minogue", 2003, "pop", 2, 0, 0, "Can't Get You Out of My Head", "8 альбомов 1 UK"),
    ("Cher", 1990, "pop", 3, 0, 0, "Первый автограф чек", "Believe автотюн"),
    ("Janet Jackson", 1990, "pop", 5, 0, 0, "Nipplegate 2004", "Rhythm Nation 1814"),
    ("Lana Del Rey", 2014, "pop", 2, 0, 0, "Выступала в клубах Нью-Йорка", "Born to Die альбом"),
    ("Billie Eilish", 2021, "pop", 9, 0, 0, "Писала с братом в спальне", "bad guy 2 млрд"),
]

ROCK = [
    ("Queen", 1978, "rock", 4, 4, 0, "Богемская рапсодия 5:55", "A Night at the Opera"),
    ("The Beatles", 1965, "rock", 4, 4, 0, "Yoko Ono развалила группу", "183 млн в США"),
    ("Led Zeppelin", 1973, "rock", 4, 4, 0, "Stairway не выпускали синглом", "IV альбом 37 млн"),
    ("Pink Floyd", 1975, "rock", 5, 5, 0, "Dark Side в чартах 900+ недель", "The Wall 30 млн"),
    ("The Rolling Stones", 1970, "rock", 4, 4, 0, "Логотип язык дизайн 1970", "Start Me Up Microsoft"),
    ("Nirvana", 1991, "rock", 3, 3, 27, "Nevermind вышел 24.09.1991", "Smells Like Teen Spirit"),
    ("Foo Fighters", 2005, "rock", 12, 6, 0, "Grohl основал после Nirvana", "Один альбом сам Grohl"),
    ("AC/DC", 1980, "rock", 1, 5, 0, "Бон Скотт умер 19.02.1980", "Back in Black 50 млн"),
    ("The Who", 1970, "rock", 5, 5, 0, "Таунсенд разбил 1000+ гитар", "My Generation"),
    ("U2", 1987, "rock", 22, 4, 0, "Bono писал тексты другим", "Joshua Tree 25 млн"),
    ("Radiohead", 1998, "rock", 3, 5, 0, "OK Computer в особняке", "Kid A поворот"),
    ("Red Hot Chili Peppers", 2002, "rock", 4, 4, 0, "Californication все голые", "Blood Sugar прорыв"),
    ("Guns N Roses", 1993, "rock", 2, 5, 0, "Axl Rose не выходил на сцену", "Appetite 30 млн"),
    ("Aerosmith", 1985, "rock", 4, 5, 0, "Dream On написана в 17", "Walk This Way с Run-DMC"),
    ("Bruce Springsteen", 1984, "rock", 20, 0, 0, "Born in the USA не патриотична", "Born to Run альбом"),
    ("Tom Petty", 1994, "rock", 3, 3, 66, "Учился с Доном Хенли", "Free Fallin хит"),
    ("Green Day", 2004, "rock", 5, 4, 0, "Dookie записан за 3 недели", "American Idiot"),
    ("Pearl Jam", 1992, "rock", 3, 5, 0, "Бойкотировал Ticketmaster", "Ten 13 млн"),
    ("Soundgarden", 1994, "rock", 2, 4, 0, "Крис Корнелл повесился", "Black Hole Sun"),
    ("Oasis", 1996, "rock", 0, 5, 0, "Братья Gallagher дрались", "Wonderwall хит"),
    ("Blur", 1995, "rock", 1, 4, 0, "Битва с Oasis 1995", "Parklife"),
    ("Coldplay", 2005, "rock", 9, 4, 0, "Yellow написан за 10 минут", "Viva la Vida хит"),
    ("Arctic Monkeys", 2007, "rock", 1, 4, 0, "Дебют через MySpace", "AM альбом 2013"),
    ("The Strokes", 2003, "rock", 1, 5, 0, "Is This It обложка", "Last Nite"),
    ("Kings of Leon", 2010, "rock", 3, 4, 0, "Use Somebody 2 Грэмми", "Sex on Fire"),
]

METAL = [
    ("Metallica", 1988, "metal", 9, 4, 0, "Клифф Бёртон оркестр", "Master 6 млн"),
    ("Slayer", 1992, "metal", 5, 4, 0, "Том Арайя ветеринар", "Reign in Blood 19 мин"),
    ("Iron Maiden", 1985, "metal", 0, 5, 0, "Талисман Eddie", "Number of Beast 40 млн"),
    ("Slipknot", 2005, "metal", 1, 9, 0, "9 человек в масках", "All Hope Is Gone 1"),
    ("Black Sabbath", 1971, "metal", 1, 4, 0, "Айомми играл без пальцев", "Paranoid за 2 дня"),
    ("Judas Priest", 1976, "metal", 1, 5, 0, "Роб Хэлфорд вышел из шкафа", "Breaking the Law"),
    ("Motorhead", 1981, "metal", 0, 3, 0, "Lemmy Jack Daniels каждый день", "Ace of Spades"),
    ("Pantera", 1994, "metal", 0, 4, 0, "Фил Ансельмо убийца бизонов", "Cowboys грув-метал"),
    ("Rammstein", 2000, "metal", 0, 6, 0, "Тилль олимпийский пловец", "Du Hast прорыв"),
    ("Tool", 2006, "metal", 4, 5, 0, "10000 Days в честь матери", "Schism Клифф"),
    ("Avenged Sevenfold", 2012, "metal", 0, 5, 0, "The Rev умер 28", "City of Evil"),
    ("Opeth", 2005, "metal", 0, 5, 0, "Микаэль рыбак", "Blackwater Park"),
    ("Children of Bodom", 2004, "metal", 0, 5, 0, "Алекси Лайхо умер 41", "Hatebreeder"),
    ("Meshuggah", 2005, "metal", 0, 5, 0, "Изобрели джент", "Obzen"),
    ("Marilyn Manson", 1998, "metal", 0, 4, 0, "Сломал рёбра на концерте", "Antichrist Superstar"),
    ("Sepultura", 1994, "metal", 0, 4, 0, "Макс Кавалера ушёл", "Roots Bloody Roots"),
    ("Megadeth", 1992, "metal", 0, 4, 0, "Дэйв Мастейн уволен из Metallica", "Rust in Peace"),
    ("Slipknot", 2005, "metal", 1, 9, 0, "Маски 9 штук", "Duality"),
    ("Lamb of God", 2006, "metal", 1, 5, 0, "Рэнди Блайт тюрьма", "Sacrament"),
    ("Gojira", 2016, "metal", 0, 4, 0, "Экологический активизм", "Silvera"),
]

HIPHOP = [
    ("Tupac Shakur", 1996, "hiphop", 0, 0, 25, "Застрелен в Вегасе 13.09.1996", "All Eyez on Me 10 млн"),
    ("The Notorious BIG", 1994, "hiphop", 0, 0, 24, "Убит через 6 мес после Тупака", "Ready to Die 6 млн"),
    ("Jay Z", 2003, "hiphop", 24, 0, 0, "Первый рэпер-миллиардер", "99 Problems 3 млн"),
    ("Kanye West", 2015, "hiphop", 24, 0, 0, "Прервал Тейлор на VMA 2009", "College Dropout 3 млн"),
    ("Eminem", 2003, "hiphop", 15, 0, 0, "Оскар за Lose Yourself", "Marshall Mathers LP 35 млн"),
    ("Kendrick Lamar", 2017, "hiphop", 17, 0, 0, "DAMN Пулитцер", "To Pimp a Butterfly"),
    ("Drake", 2016, "hiphop", 5, 0, 0, "Актёр Degrassi", "Gods Plan благотворит"),
    ("Lil Wayne", 2010, "hiphop", 5, 0, 0, "Тату на лице", "Tha Carter III 3.5"),
    ("Nicki Minaj", 2014, "hiphop", 0, 0, 0, "Отказалась от наркотиков", "Anaconda 1 млрд"),
    ("Cardi B", 2020, "hiphop", 1, 0, 0, "Была стриптизёршей", "Bodak Yellow 1"),
    ("Outkast", 2004, "hiphop", 6, 2, 0, "Speakerboxxx 2 альбома", "Hey Ya 10 млн"),
    ("Wu Tang Clan", 1997, "hiphop", 0, 10, 0, "10 участников", "Enter Wu 8 млн"),
    ("Dr Dre", 1992, "hiphop", 7, 0, 0, "Основал Death Row", "The Chronic 10 млн"),
    ("Snoop Dogg", 1996, "hiphop", 0, 0, 0, "Был бандитом Crips", "Doggystyle 11 млн"),
    ("Nas", 1994, "hiphop", 0, 0, 0, "Illmatic в 20 лет", "Ether дисс"),
    ("Lauryn Hill", 1998, "hiphop", 8, 0, 0, "Miseducation 8 Грэмми", "Miseducation 20 млн"),
    ("Missy Elliott", 2005, "hiphop", 4, 0, 0, "Работает с Timbaland", "Work It хит"),
    ("Lil Nas X", 2020, "hiphop", 3, 0, 0, "Old Town Road TikTok", "Montero альбом"),
    ("Megan Thee Stallion", 2021, "hiphop", 3, 0, 0, "Застрелили Tory Lanez", "Savage хит"),
    ("Tyler the Creator", 2021, "hiphop", 3, 0, 0, "Goblin в 19 лет", "IGOR 1"),
]

ELECTRONIC = [
    ("Daft Punk", 2004, "electronic", 6, 2, 0, "Никогда без шлема", "RAM 5 млн"),
    ("Aphex Twin", 2005, "electronic", 0, 1, 0, "Windowlicker в 14 лет", "Selected Ambient"),
    ("Deadmau5", 2012, "electronic", 0, 1, 0, "30 млн в год", "Strobe 70 млн"),
    ("Moby", 1999, "electronic", 0, 1, 0, "Веган активист", "Play все треки лиценз"),
    ("The Chemical Brothers", 1999, "electronic", 6, 2, 0, "Разогрев Primal Scream", "Dig Your Own Hole"),
    ("M83", 2011, "electronic", 0, 1, 0, "Названа в честь галактики", "Midnight City 500 млн"),
    ("Armin van Buuren", 2015, "electronic", 0, 1, 0, "A State of Trance с 2001", "5 лет 1 DJ Mag"),
    ("Tiеsto", 2007, "electronic", 0, 1, 0, "Открывал Олимпиаду", "Adagio for Strings"),
    ("Martin Garrix", 2018, "electronic", 0, 1, 0, "Самый молодой 1 DJ Mag 18", "Animals 1 млрд"),
    ("Skrillex", 2014, "electronic", 8, 1, 0, "Пел в метал From First", "Bangarang Грэмми"),
    ("Calvin Harris", 2014, "electronic", 2, 1, 0, "Самый высокооплачемый DJ", "Summer 1.5 млрд"),
    ("Avicii", 2015, "electronic", 0, 1, 28, "Умер в 28 Омане", "Wake Me Up 1 млрд"),
    ("Fatboy Slim", 2000, "electronic", 1, 1, 0, "The Rockafeller Skank", "Praise You"),
    ("Kraftwerk", 1978, "electronic", 3, 4, 0, "Первые с роботами 1998", "Autobahn 25 мин"),
    ("Jean Michel Jarre", 1979, "electronic", 5, 1, 0, "Рекорд аудитории", "Oxygene 18 млн"),
    ("The Prodigy", 1998, "electronic", 2, 5, 0, "Кит Флинт повесился 2019", "Firestarter 3 млн"),
    ("Marshmello", 2018, "electronic", 0, 1, 0, "Всегда в шлеме", "Happier 2 млрд"),
    ("Diplo", 2017, "electronic", 2, 1, 0, "Основал Major Lazer", "Where Are U Now"),
    ("Boys Noize", 2014, "electronic", 0, 1, 0, "Немецкая точность", "Oi Oi Oi"),
]

JAZZ = [
    ("Miles Davis", 1959, "jazz", 9, 0, 65, "Изобрёл кул-джаз фьюжн", "Kind of Blue 5 млн"),
    ("John Coltrane", 1965, "jazz", 0, 0, 40, "Умер от рака в 40", "A Love Supreme"),
    ("Louis Armstrong", 1955, "jazz", 3, 0, 69, "Пел с зажатым носом", "Hello Dolly 1"),
    ("Duke Ellington", 1945, "jazz", 12, 0, 75, "Писал левой рукой", "1999 композиций"),
    ("Charlie Parker", 1948, "jazz", 1, 0, 34, "Играл на сломанном саксофоне", "Изобрёл бибоп"),
    ("Thelonious Monk", 1958, "jazz", 1, 0, 64, "Играл локтями", "Round Midnight"),
    ("Herbie Hancock", 1973, "jazz", 15, 0, 0, "Снимался в кино", "Chameleon 15 мин"),
    ("Dizzy Gillespie", 1952, "jazz", 2, 0, 75, "Щёки на 2 фута", "Изобрёл бибоп"),
    ("Ella Fitzgerald", 1960, "jazz", 14, 0, 78, "Первый концерт в 17", "First Lady"),
    ("Nina Simone", 1965, "jazz", 1, 0, 70, "Пианистка активистка", "Feeling Good 500 млн"),
    ("Billie Holiday", 1940, "jazz", 3, 1, 44, "Арест за наркотики", "Strange Fruit"),
    ("Sun Ra", 1972, "jazz", 0, 0, 80, "Утверждал что с Сатурна", "Space Is The Place"),
    ("Charles Mingus", 1962, "jazz", 0, 0, 56, "Выбрасывал стулья", "Mingus Ah Um"),
    ("Dave Brubeck", 1964, "jazz", 3, 4, 91, "Take Five в 5/4", "Time Out 1 млн"),
    ("Art Blakey", 1958, "jazz", 3, 0, 71, "Смена состава каждые 5 лет", "Moanin"),
    ("Wayne Shorter", 1968, "jazz", 10, 0, 89, "Писал для Weather Report", "Footprints"),
    ("Chet Baker", 1960, "jazz", 0, 0, 59, "Потерял зубы в драке", "My Funny Valentine"),
    ("Count Basie", 1950, "jazz", 9, 0, 79, "Оркестр из эпохи свинга", "April in Paris"),
    ("Ornette Coleman", 1965, "jazz", 2, 0, 85, "Изобрёл фри-джаз", "Shape of Jazz to Come"),
]

GENRE_ARTISTS = {
    "pop": POP, "rock": ROCK, "metal": METAL, "hiphop": HIPHOP, "electronic": ELECTRONIC, "jazz": JAZZ,
}

GENRE_NAMES = {"pop":"pop","rock":"rock","metal":"metal","hiphop":"hiphop","electronic":"electronic","jazz":"jazz"}

# === GENERATION ===
for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Remove questions with id q6001+ (cookie-cutter batch)
    old_keep = [q for q in qs if not q.get('id','').startswith('q6')]
    old_removed = len(qs) - len(old_keep)
    qs = old_keep
    RPT.write(f"{lang}: removed {old_removed} batch questions, kept {len(qs)}\n")
    
    # Need to add to 6000
    needed = 6000 - len(qs)
    RPT.write(f"  Need to add: {needed}\n")
    
    new_qs = []
    existing_ids = set(q.get('id','') for q in qs)
    existing_texts = set(q.get('text','') for q in qs)
    next_id = 6001
    
    per_genre = needed // len(GENRE_ARTISTS) + 1
    
    for genre, artists in GENRE_ARTISTS.items():
        added = 0
        art_idx = 0
        
        while added < per_genre and len(new_qs) < needed:
            artist = artists[art_idx % len(artists)]
            art_idx += 1
            name, yr, g, grammy, members, death, fact, rec = artist
            
            # Pick random template for this artist
            templates = []
            
            if grammy > 0:
                wrong = sorted([grammy-5, grammy+1, grammy+3, grammy-2, grammy+5, max(1,grammy//2)])
                opts = [str(grammy)] + [str(w) for w in random.sample(wrong, 3)]
                random.shuffle(opts)
                ci = opts.index(str(grammy))
                templates.append({
                    "ru": f"Сколько Грэмми получил {name}?",
                    "en": f"How many Grammys has {name} won?",
                    "ru_expl": f"{name} получил {grammy} наград Грэмми.",
                    "en_expl": f"{name} has won {grammy} Grammy awards.",
                    "opts": opts, "ci": ci, "diff": 2,
                })
            
            if death > 0:
                wrong = [str(death-3), str(death+2), str(death+5)]
                opts = [str(death)] + wrong
                random.shuffle(opts)
                ci = opts.index(str(death))
                templates.append({
                    "ru": f"Сколько лет было {name} на момент смерти?",
                    "en": f"How old was {name} when they died?",
                    "ru_expl": f"{name} умер в возрасте {death} лет.",
                    "en_expl": f"{name} died at age {death}.",
                    "opts": opts, "ci": ci, "diff": 2,
                })
            
            if fact:
                false = ["Любил кофе с молоком", "Играл в гольф", "Собрал 1000 кроссовок", "Умел на 10 инструментах", "Записал альбом за ночь", "Был шеф-поваром", "Водил такси", "Работал почтальоном", "Спал 2 часа в сутки"]
                opts = [fact] + random.sample(false, 3)
                random.shuffle(opts)
                ci = opts.index(fact)
                templates.append({
                    "ru": f"Какой факт связан с {name}?",
                    "en": f"Which fact is associated with {name}?",
                    "ru_expl": f"{fact}. {rec}",
                    "en_expl": f"{fact}. {rec}",
                    "opts": opts, "ci": ci, "diff": 3,
                })
            
            if members > 0:
                wrong = [str(members-1), str(members+2), str(members+5), str(max(1,members-2))]
                opts = [str(members)] + random.sample(wrong, 3)
                random.shuffle(opts)
                ci = opts.index(str(members))
                templates.append({
                    "ru": f"Сколько участников в {name}?",
                    "en": f"How many members does {name} have?",
                    "ru_expl": f"В {name} {members} участников.",
                    "en_expl": f"{name} has {members} members.",
                    "opts": opts, "ci": ci, "diff": 2,
                })
            
            # Year question
            if yr:
                wrong = [str(yr-5), str(yr+3), str(yr+10)]
                opts = [str(yr)] + wrong
                random.shuffle(opts)
                ci = opts.index(str(yr))
                templates.append({
                    "ru": f"В какое десятилетие {name} был на пике?",
                    "en": f"In which decade was {name} at their peak?",
                    "ru_expl": f"{name} был на пике в {yr}-е.",
                    "en_expl": f"{name} peaked in the {yr}s.",
                    "opts": opts, "ci": ci, "diff": 1,
                })
            
            if not templates:
                continue
            
            t = templates[added % len(templates)]
            
            txt = t["ru"] if lang == "ru" else t["en"]
            if txt in existing_texts:
                continue
            
            while f"q{next_id:04d}" in existing_ids:
                next_id += 1
            qid = f"q{next_id:04d}"
            existing_ids.add(qid)
            existing_texts.add(txt)
            next_id += 1
            
            q = {
                "id": qid,
                "text": txt,
                "options": t["opts"],
                "correctIndex": t["ci"],
                "difficulty": t["diff"],
                "explanation": t["ru_expl"] if lang == "ru" else t["en_expl"],
            }
            new_qs.append(q)
            added += 1
        
        RPT.write(f"  {genre}: added {added}\n")
    
    qs.extend(new_qs)
    RPT.write(f"  Total: {len(qs)}\n")
    
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    RPT.write(f"  Saved!\n")

RPT.close()
print('Done')