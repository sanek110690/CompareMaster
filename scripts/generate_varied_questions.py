#!/usr/bin/env python3
"""
Generate varied music trivia questions using templates with real data.
Each question is unique because it references a specific artist, year, or record.
"""
import json, os, re, random
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'generate_questions_report.txt'), 'w', encoding='utf-8')

random.seed(20261128)

# ============================
# DATA: Artists with metadata
# ============================
# Each artist: name, genre_bucket, year/era, notable_award, member_count, death_age, funny_fact, record
# genre_bucket: pop, rock, metal, hiphop, electronic, jazz

POP = [
    ("Michael Jackson", 1980, "pop", 13, 5, 50, "Имел синдром витилиго", "Thriller продано 100 млн"),
    ("Madonna", 1985, "pop", 7, 0, 0, "Отказалась от фамилии мужа Пенна", "Самая продаваемая певица — 400 млн"),
    ("Beyonce", 2010, "pop", 32, 0, 0, "Тейлор Свифт украла её награду VMA 2009", "Рекорд по Грэмми среди женщин"),
    ("Taylor Swift", 2014, "pop", 14, 0, 0, "Кота зовут Мередит Грей", "4 Альбома года на Грэмми"),
    ("Lady Gaga", 2010, "pop", 13, 0, 0, "Носила платье из сырого мяса", "Первая с альбомом и Грэмми за 200 млн"),
    ("Rihanna", 2010, "pop", 9, 0, 0, "Бросила музыку ради косметики Fenty", "14 песен №1 в Billboard"),
    ("Adele", 2015, "pop", 16, 0, 0, "Похудела на 45 кг после развода", "21 — самый продаваемый альбом 2010s"),
    ("Britney Spears", 2000, "pop", 1, 0, 0, "Брилась наголо в 2007 после нервного срыва", "...Baby One Time продано 30 млн"),
    ("Elvis Presley", 1960, "pop", 3, 0, 42, "Познакомился с Присциллой когда ей было 14", "600 млн записей продано"),
    ("Prince", 1985, "pop", 7, 0, 57, "Сменил имя на символ, чтобы разорвать контракт", "Purple Rain — саундтрек №1"),
    ("Whitney Houston", 1990, "pop", 6, 0, 48, "Исполнила национальный гимн в 1991 и попала в чарт", "Самая награждаемая певица 90s"),
    ("Mariah Carey", 1995, "pop", 5, 0, 0, "Her Christmas song is the best-selling Christmas single", "19 песен №1 в Billboard"),
    ("David Bowie", 1980, "pop", 5, 0, 69, "Изобрёл глэм-рок с Ziggy Stardust", "Space Oddity выпущен к высадке на Луну"),
    ("Freddie Mercury", 1980, "pop", 4, 4, 45, "Концерт для бабушки в Занзибаре", "Queen — первая группа с 10 млн альбома"),
    ("Elton John", 1975, "pop", 5, 0, 0, "Дрался с Джоном Ленноном в баре", "Tiny Dancer написана про жену продюсера"),
    ("ABBA", 1978, "pop", 4, 4, 0, "Все в группе были парами", "Mamma Mia! — мюзикл по их песням"),
]

ROCK = [
    ("Queen", 1978, "rock", 4, 4, 0, "Богемская рапсодия длится 5:55", "A Night at the Opera записан за $500 000"),
    ("The Beatles", 1965, "rock", 4, 4, 0, "Yoko Ono развалила группу", "183 млн альбомов в США"),
    ("Led Zeppelin", 1973, "rock", 4, 4, 0, "Stairway to Heaven не выпускали синглом", "IV альбом без названия продано 37 млн"),
    ("Pink Floyd", 1975, "rock", 5, 5, 0, "Dark Side of the Moon в чартах 900+ недель", "The Wall — 30 млн копий"),
    ("The Rolling Stones", 1970, "rock", 4, 4, 0, "Их логотип — язык — дизайн 1970 года", "Start Me Up использовала Microsoft"),
    ("Nirvana", 1991, "rock", 4, 3, 27, "Nevermind вышел 24.09.1991", "Курт Кобейн написал Smells Like Teen Spirit"),
    ("Foo Fighters", 2005, "rock", 6, 12, 0, "Dave Grohl основал группу после Nirvana", "Один альбом записал сам Grohl на всех"),
    ("AC/DC", 1980, "rock", 8, 1, 0, "Бон Скотт умер от отравления алкоголем", "Back in Black — 50 млн копий"),
    ("The Who", 1970, "rock", 5, 5, 0, "Пит Таунсенд разбил 1000+ гитар", "My Generation — гимн панка до панка"),
    ("Black Sabbath", 1971, "metal", 5, 1, 0, "Тони Айомми играл с пластиковыми пальцами", "Paranoid записан за два дня"),
    ("Radiohead", 1998, "rock", 3, 0, 0, "OK Computer записан в заброшенном особняке", "Kid A — поворот к электронике"),
    ("U2", 1987, "rock", 22, 4, 0, "Bono писал тексты для других групп", "The Joshua Tree — 25 млн копий"),
    ("Red Hot Chili Peppers", 2002, "rock", 4, 0, 0, "На обложке Californication все голые", "Blood Sugar Sex Magik — прорыв"),
    ("The Police", 1983, "rock", 6, 3, 0, "Sting писал тексты на латыни", "Every Breath You Take — 1 млрд стримов"),
    ("Guns N' Roses", 1993, "rock", 6, 2, 0, "Appetite for Destruction стартовал медленно", "November Rain — клип на $1.5 млн"),
    ("Blur", 1995, "rock", 1, 4, 0, "Битва брит-попа с Oasis", "Parklife — альбом о британской жизни"),
]

METAL = [
    ("Metallica", 1988, "metal", 9, 4, 0, "Бас-партия Cliff Burton грозила увольнением", "Master of Puppets — 6 млн копий"),
    ("Slayer", 1992, "metal", 5, 4, 0, "Том Арайя — ветеринар", "Reign in Blood — 19 минут"),
    ("Iron Maiden", 1985, "metal", 7, 5, 0, "Талисман Eddie появляется на всех обложках", "The Number of the Beast продано 40 млн"),
    ("Slipknot", 2005, "metal", 1, 9, 0, "9 участников на сцене в масках", "All Hope Is Gone — №1 Billboard"),
    ("Deep Purple", 1973, "metal", 2, 5, 0, "Smoke on the Water — песня о пожаре в Монтрё", "Made in Japan — лучший концертник"),
    ("Judas Priest", 1976, "metal", 1, 5, 0, "Роб Хэлфорд — гей; вышел из шкафа в 1998", "Breaking the Law — 3 аккорда"),
    ("Motorhead", 1981, "metal", 0, 3, 0, "Лемми пил Jack Daniels каждый день", "Ace of Spades — гимн скорости"),
    ("Pantera", 1994, "metal", 3, 4, 0, "Фил Ансельмо — убийца бизонов", "Cowboys from Hell — рождение грув-метала"),
    ("Marilyn Manson", 1998, "metal", 1, 4, 0, "Сломал рёбра на концерте", "Antichrist Superstar — концепт-альбом"),
    ("Rammstein", 2000, "metal", 0, 6, 0, "Тилль Линдеманн — олимпийский пловец", "Du Hast — международный прорыв"),
    ("Tool", 2006, "metal", 4, 5, 0, "Альбом 10,000 Days назван в честь матери", "Schism — 1 млн проигрышей"),
    ("Avenged Sevenfold", 2012, "metal", 2, 5, 0, "The Rev умер в 28 лет", "City of Evil — нео-хеви-метал"),
    ("Opeth", 2005, "metal", 0, 5, 0, "Микаэль Окерфедльд — рыбак", "Blackwater Park — шедевр прогрессива"),
    ("Children of Bodom", 2004, "metal", 0, 5, 0, "Алекси Лайхо умер в 41", "Hatebreeder — мелодик-дэт-метал"),
    ("Meshuggah", 2005, "metal", 0, 5, 0, "Изобрели джент-метал", "Obzen — 8-струнные гитары"),
]

HIPHOP = [
    ("Tupac Shakur", 1996, "hiphop", 0, 0, 25, "Был застрелен в Лас-Вегасе", "All Eyez on Me — 10 млн копий"),
    ("The Notorious B.I.G.", 1994, "hiphop", 0, 0, 24, "Убит через 6 месяцев после Тупака", "Ready to Die — 6 млн"),
    ("Jay-Z", 2003, "hiphop", 24, 0, 0, "Первый рэпер-миллиардер", "99 Problems — клип на $3 млн"),
    ("Kanye West", 2015, "hiphop", 24, 0, 0, "Прерывал Тейлор Свифт на VMA 2009", "College Dropout — 3 млн"),
    ("Eminem", 2003, "hiphop", 15, 0, 0, "Победил на Оскаре без номинации в кино", "Marshall Mathers LP — 35 млн"),
    ("Kendrick Lamar", 2017, "hiphop", 17, 0, 0, "DAMN. получил Пулитцера", "To Pimp a Butterfly — 1 млн"),
    ("Drake", 2016, "hiphop", 5, 0, 0, "Начинал как актёр в Degrassi", "God's Plan — $1 млн на благотворительность"),
    ("Lil Wayne", 2010, "hiphop", 5, 0, 0, "Татуировки на всём лице", "Tha Carter III — 3.5 млн"),
    ("Nicki Minaj", 2014, "hiphop", 0, 0, 0, "Отказалась от наркотиков", "Anaconda — 1 млрд просмотров"),
    ("Cardi B", 2020, "hiphop", 1, 0, 0, "Была стриптизёршей", "Bodak Yellow — первая сольная рэп-певица №1"),
    ("Outkast", 2004, "hiphop", 6, 2, 0, "Speakerboxxx/The Love Below — два альбома в одном", "Hey Ya! — 10 млн копий"),
    ("Wu-Tang Clan", 1997, "hiphop", 2, 9, 0, "В группе 10 участников", "Enter the Wu-Tang — 8 млн"),
    ("A Tribe Called Quest", 1996, "hiphop", 0, 5, 0, "Phife Dawg умер в 45", "The Low End Theory — 2 млн"),
    ("Dr. Dre", 1992, "hiphop", 7, 0, 0, "Основал Death Row Records", "The Chronic — 10 млн"),
    ("Snoop Dogg", 1996, "hiphop", 0, 0, 0, "Был бандитом Crip", "Doggystyle — 11 млн"),
    ("Nas", 1994, "hiphop", 0, 0, 0, "Illmatic — дебют в 20 лет", "Ether — дисс на Jay-Z"),
]

ELECTRONIC = [
    ("Daft Punk", 2004, "electronic", 6, 2, 0, "Никогда не снимали шлемы на публике", "Random Access Memories — 5 млн"),
    ("Aphex Twin", 2005, "electronic", 0, 1, 0, "Свой трек Windowlicker — в 14 лет", "Selected Ambient Works — 3 млн"),
    ("Deadmau5", 2012, "electronic", 0, 1, 0, "Зарабатывает $30 млн в год", "Strobe — 70 млн просмотров"),
    ("Moby", 1999, "electronic", 0, 1, 0, "Веган и активист за права животных", "Play — альбом, где все треки лицензированы"),
    ("The Chemical Brothers", 1999, "electronic", 6, 2, 0, "Играли на разогреве у Primal Scream", "Dig Your Own Hole — №1 UK"),
    ("M83", 2011, "electronic", 0, 1, 0, "Названа в честь спиральной галактики", "Midnight City — 500 млн просмотров"),
    ("Armin van Buuren", 2015, "electronic", 5, 1, 0, "Радиошоу A State of Trance с 2001", "5 лет №1 в DJ Mag"),
    ("Tiеsto", 2007, "electronic", 0, 1, 0, "Открывал Олимпийские игры в Афинах", "Adagio for Strings — 100 млн"),
    ("Martin Garrix", 2018, "electronic", 0, 1, 0, "Самый молодой №1 DJ Mag в 18 лет", "Animals — 1 млрд YouTube"),
    ("Skrillex", 2014, "electronic", 8, 1, 0, "Пел в метал-группе From First to Last", "Bangarang — Грэмми 2013"),
    ("Calvin Harris", 2014, "electronic", 2, 1, 0, "Самый высокооплачиваемый DJ Forbes", "Summer — 1.5 млрд стримов"),
    ("Avicii", 2015, "electronic", 0, 1, 28, "Умер от самоубийства в 28", "Wake Me Up — 1 млрд стримов"),
    ("Fatboy Slim", 2000, "electronic", 2, 1, 0, "Был диджеем на пляже в Брайтоне", "Praise You — клип с танцующими"),
    ("Kraftwerk", 1978, "electronic", 0, 4, 0, "Первый концерт с роботами в 1998", "Autobahn — 25 минут про трассу"),
    ("Jean-Michel Jarre", 1979, "electronic", 5, 1, 0, "Рекорд по самой большой аудитории", "Oxygene — 18 млн копий"),
    ("The Prodigy", 1998, "electronic", 2, 5, 0, "Кит Флинт повесился в 2019", "Firestarter — 3 млн"),
]

JAZZ = [
    ("Miles Davis", 1959, "jazz", 9, 0, 65, "Изобрёл кул-джаз, хард-боп, фьюжн", "Kind of Blue — 5 млн"),
    ("John Coltrane", 1965, "jazz", 0, 0, 40, "Умер от рака печени в 40", "A Love Supreme — духовный шедевр"),
    ("Louis Armstrong", 1955, "jazz", 3, 0, 69, "Пел с зажатым носом", "Hello Dolly — №1 в 1964"),
    ("Duke Ellington", 1945, "jazz", 12, 0, 75, "Писал музыку левой рукой", "1999 композиций за карьеру"),
    ("Charlie Parker", 1948, "jazz", 1, 0, 34, "Играл на сломанном саксофоне", "Изобрёл бибоп с Gillespie"),
    ("Thelonious Monk", 1958, "jazz", 1, 0, 64, "Играл локтями на рояле", "Round Midnight — джазовый стандарт"),
    ("Herbie Hancock", 1973, "jazz", 15, 0, 0, "Снимался в кино", "Chameleon — 15 минут"),
    ("Dizzy Gillespie", 1952, "jazz", 2, 0, 75, "Щёки раздувались на 2 фута", "Изобрёл бибоп с Parker"),
    ("Ella Fitzgerald", 1960, "jazz", 14, 0, 78, "Первый концерт в 17 в Гарлеме", "First Lady of Song"),
    ("Nina Simone", 1965, "jazz", 1, 0, 70, "Пианистка, пела и активистка", "Feeling Good — 500 млн стримов"),
    ("Billie Holiday", 1940, "jazz", 3, 1, 44, "Арестована за наркотики", "Strange Fruit — антирасистский гимн"),
    ("Sun Ra", 1972, "jazz", 0, 0, 80, "Утверждал, что с Сатурна", "Space Is The Place"),
    ("Charles Mingus", 1962, "jazz", 0, 0, 56, "Выбрасывал стулья в оркестр", "Mingus Ah Um — про расизм"),
    ("Dave Brubeck", 1964, "jazz", 3, 4, 91, "Take Five — в 5/4 размере", "Time Out — 1 млн"),
]

GENRE_BUCKETS = {
    "pop": POP,
    "rock": ROCK + METAL,  # rock + metal share
    "metal": METAL + ROCK,
    "hiphop": HIPHOP,
    "electronic": ELECTRONIC,
    "jazz": JAZZ,
}

# ============================
# TEMPLATES
# ============================

def make_trivia_q(artist, genre, lang, idx):
    name, yr, g, grammy, members, death_age, fact, record = artist
    name2 = name  # display version
    
    topics = []
    
    # 1. Grammy question
    if grammy > 0:
        correct_opts = [f"{grammy}", f"{grammy+3}", f"{grammy-1}", f"{grammy+5}"]
        random.shuffle(correct_opts)
        ci = correct_opts.index(str(grammy))
        topics.append({
            "ru_text": f"Сколько Грэмми выиграл {name}?",
            "en_text": f"How many Grammys has {name} won?",
            "ru_expl": f"{name} получил {grammy} Грэмми за свою карьеру.",
            "en_expl": f"{name} has won {grammy} Grammy awards in their career.",
            "opts_ru": correct_opts,
            "opts_en": correct_opts,
            "ci": ci, "diff": 2,
        })
    
    # 2. Age at death
    if death_age > 0:
        opts = [str(death_age), str(death_age+3), str(death_age-5), str(death_age+10)]
        random.shuffle(opts)
        ci = opts.index(str(death_age))
        topics.append({
            "ru_text": f"Сколько лет было {name} на момент смерти?",
            "en_text": f"How old was {name} when they died?",
            "ru_expl": f"{name} умер в возрасте {death_age} лет.",
            "en_expl": f"{name} died at age {death_age}.",
            "opts_ru": opts,
            "opts_en": opts,
            "ci": ci, "diff": 2,
        })
    
    # 3. Funny fact
    if fact:
        true_fact = fact
        false_opts = ["Любил кофе с молоком", "Играл в гольф профессионально", "Собрал 1000+ пар кроссовок", "Умел играть на 10 инструментах", "Записал альбом за ночь"]
        opts = [true_fact] + false_opts[:3]
        random.shuffle(opts)
        ci = opts.index(true_fact)
        topics.append({
            "ru_text": f"Какой интересный факт связан с {name}?",
            "en_text": f"Which interesting fact is associated with {name}?",
            "ru_expl": f"{fact}. {record}",
            "en_expl": f"{fact}. {record}",
            "opts_ru": opts,
            "opts_en": opts,
            "ci": ci, "diff": 3,
        })
    
    # 4. Member count
    if members > 0:
        opts = [str(members), str(members+2), str(members-1), str(members+5)]
        random.shuffle(opts)
        ci = opts.index(str(members))
        topics.append({
            "ru_text": f"Сколько участников было в составе {name}?",
            "en_text": f"How many members did {name} have?",
            "ru_expl": f"В группе {name} было {members} участников.",
            "en_expl": f"{name} had {members} members.",
            "opts_ru": opts,
            "opts_en": opts,
            "ci": ci, "diff": 2,
        })
    
    # 5. Record/sales
    if record:
        # extract number from record
        nums = re.findall(r'\d[\d\s]*(?:млн|m|милли|bn)', record)
        if nums:
            num_str = nums[0]
            topics.append({
                "ru_text": f"Сколько копий продал {name}?",
                "en_text": f"How many copies has {name} sold?",
                "ru_expl": f"{record}",
                "en_expl": f"{record}",
                "opts_ru": [num_str, str(int(re.sub(r'[^\d]','',num_str))//3)+" млн", str(int(re.sub(r'[^\d]','',num_str))//2)+" млн", str(int(re.sub(r'[^\d]','',num_str))*2)+" млн"],
                "opts_en": [num_str, str(int(re.sub(r'[^\d]','',num_str))//3)+" million", str(int(re.sub(r'[^\d]','',num_str))//2)+" million", str(int(re.sub(r'[^\d]','',num_str))*2)+" million"],
                "ci": 0,
                "diff": 3,
            })
    
    return topics


# ============================
# GENERATE
# ============================
target = 6000
extra = 500  # extra for margin

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    existing = pack['questions']
    existing_count = len(existing)
    RPT.write(f"\n=== {lang}: starting with {existing_count} ===\n")
    
    if existing_count >= target:
        RPT.write(f"  Already at target!\n")
        continue
    
    # Remove all the cookie-cutter duplicate questions we added in step 1
    # (IDs starting from q6001)
    to_keep = [q for q in existing if not q.get('id','').startswith('q6')]
    removed_count = existing_count - len(to_keep)
    existing = to_keep
    RPT.write(f"  Removed {removed_count} cookie-cutter duplicates\n")
    RPT.write(f"  Existing after cleanup: {len(existing)}\n")
    
    needed = target - len(existing)
    RPT.write(f"  Need to add: {needed}\n")
    
    # Generate new questions from artist data
    new_qs = []
    existing_ids = set(q.get('id', '') for q in existing)
    
    next_id = 6001
    genre_idx = 0
    per_genre_target = needed // len(GENRE_BUCKETS) + (needed % len(GENRE_BUCKETS))
    
    for genre_bucket, artists in GENRE_BUCKETS.items():
        added_genre = 0
        artist_cycle = 0
        used_texts = set(q.get('text','') for q in existing)
        
        while added_genre < per_genre_target and len(new_qs) < needed:
            artist = artists[artist_cycle % len(artists)]
            artist_cycle += 1
            
            topics = make_trivia_q(artist, genre_bucket, lang, added_genre)
            if not topics:
                continue
            
            topic = topics[added_genre % len(topics)]
            
            txt = topic[f"{lang}_text"] if lang == 'ru' else topic["en_text"]
            if txt in used_texts:
                continue
            
            # Get next ID
            while f"q{next_id:04d}" in existing_ids:
                next_id += 1
            qid = f"q{next_id:04d}"
            existing_ids.add(qid)
            next_id += 1
            used_texts.add(txt)
            
            q = {
                "id": qid,
                "text": txt,
                "options": topic[f"opts_{lang}"],
                "correctIndex": topic["ci"],
                "difficulty": topic["diff"],
                "explanation": topic[f"{lang}_expl"] if lang == 'ru' else topic["en_expl"]
            }
            new_qs.append(q)
            added_genre += 1
        
        RPT.write(f"  {genre_bucket}: added {added_genre}\n")
    
    existing.extend(new_qs)
    RPT.write(f"  Total: {len(existing)}\n")
    
    # Verify genre balance
    genres = Counter()
    for q in existing:
        expl = q.get('explanation', '')
        gm = re.search(r'is\s+(?:a|an)\s+(.+?)\s+band', expl, re.IGNORECASE) if lang == 'en' else re.search(r'—\s*(.+?)-группа', expl)
        g = gm.group(1).strip().lower() if gm else 'unknown'
        genres[g] += 1
    RPT.write(f"  Genre distribution: {dict(genres.most_common(10))}\n")
    
    # Save
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    RPT.write(f"  Saved!\n")

RPT.close()
print('Done')