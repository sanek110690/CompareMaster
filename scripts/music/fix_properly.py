#!/usr/bin/env python3
"""Complete EN fix for music questions, in correct order."""

import json, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EN_PATH = os.path.join(BASE, "app", "src", "music", "assets", "questions-en.json")
RU_PATH = os.path.join(BASE, "app", "src", "music", "assets", "questions-ru.json")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix_proper_report.txt')
sys.stdout = open(OUT, 'w', encoding='utf-8')

print("Step 1: Load files")
with open(EN_PATH, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)
with open(RU_PATH, 'r', encoding='utf-8') as f:
    ru_pack = json.load(f)

en_qs = en_pack['questions']
ru_qs = ru_pack['questions']
ru_lookup = {q['id']: q for q in ru_qs}

year_pat = re.compile(r'^\d{4}$')

# =======================================================
# STEP 1: Fix Cyrillic in EN (same as before)
# =======================================================
print("\nStep 2: Fix Cyrillic")

# Comprehensive RU→EN dictionary
RU_TO_EN = {}

# Genres and music terms
RU_TO_EN.update({
    "рок": "rock", "поп": "pop", "джаз": "jazz", "метал": "metal",
    "классика": "classical", "блюз": "blues", "соул": "soul",
    "фанк": "funk", "регги": "reggae", "кантри": "country",
    "хип-хоп": "hip-hop", "рэп": "rap", "R&B": "R&B",
    "электро": "electronic", "техно": "techno", "хаус": "house",
    "транс": "trance", "дабстеп": "dubstep",
    "инди": "indie", "альтернатива": "alternative",
    "гранж": "grunge", "панк": "punk", "хардкор": "hardcore",
    "психоделика": "psychedelic", "прогрессив": "progressive",
    "синти-поп": "synth-pop", "нью-вейв": "new wave",
    "пост-панк": "post-punk", "пост-рок": "post-rock",
    "эмбиент": "ambient", "дрим-поп": "dream pop",
    "нойз": "noise", "экспериментал": "experimental",
    "авангард": "avant-garde", "фолк": "folk",
    "шугейз": "shoegaze", "синтвейв": "synthwave",
    "латин": "Latin", "диско": "disco", "готика": "gothic",
    "альт": "alt", "инди-рок": "indie rock",
    "математический рок": "math rock", "стоунер-рок": "stoner rock",
    "гаражный рок": "garage rock", "серф-рок": "surf rock",
    "арт-рок": "art rock", "краут-рок": "krautrock",
    "прог-рок": "prog rock", "блюз-рок": "blues rock",
    "фолк-рок": "folk rock", "софт-рок": "soft rock",
    "хард-рок": "hard rock", "хеви-метал": "heavy metal",
    "трэш-метал": "thrash metal", "дум-метал": "doom metal",
    "блэк-метал": "black metal", "дэт-метал": "death metal",
    "пауэр-метал": "power metal", "симфо-метал": "symphonic metal",
    "готик-метал": "gothic metal", "фолк-метал": "folk metal",
    "ню-метал": "nu-metal", "металкор": "metalcore",
    "дэткор": "deathcore", "грайндкор": "grindcore",
    "прогрессив-метал": "progressive metal",
    "пост-метал": "post-metal", "сладж": "sludge",
    "стоунер-метал": "stoner metal",
    "викинг-метал": "viking metal", "пэган-метал": "pagan metal",
    "синти-поп": "synth-pop", "электроника": "electronic",
    "индастриал": "industrial", "IDM": "IDM",
    "даб": "dub", "даунтемпо": "downtempo",
    "трип-хоп": "trip-hop", "брейкбит": "breakbeat",
    "джангл": "jungle", "драм-н-бейс": "drum and bass",
    "хардс��айл": "hardstyle", "хард-транс": "hard trance",
    "минимал": "minimal", "глитч": "glitch",
    "электро-хаус": "electro house", "прогрессив-хаус": "progressive house",
    "дип-хаус": "deep house", "чикаго-хаус": "Chicago house",
    "детройт-техно": "Detroit techno",
    "эмбиент-техно": "ambient techno",
    "эсид-хаус": "acid house",
    "балтимор-клаб": "Baltimore club",
    "фьюче-гараж": "future garage",
    "wонки": "wonky",
})

# Instruments
RU_TO_EN.update({
    "гитара": "guitar", "бас-гитара": "bass guitar",
    "барабаны": "drums", "ударные": "drums",
    "клавишные": "keyboards", "пианино": "piano",
    "саксофон": "saxophone", "труба": "trumpet",
    "тромбон": "trombone", "кларнет": "clarinet",
    "флейта": "flute", "скрипка": "violin",
    "виолончель": "cello", "контрабас": "double bass",
    "арфа": "harp", "аккордеон": "accordion",
    "орган": "organ", "синтезатор": "synthesizer",
    "терменвокс": "theremin", "меллотрон": "mellotron",
    "семплер": "sampler", "драм-машина": "drum machine",
    "вертушки": "turntables",
    "вокал": "vocals", "вокалист": "vocalist",
    "певец": "singer", "певица": "singer",
})

# Nationalities/adjectives
RU_TO_EN.update({
    "американский": "American", "британский": "British",
    "английский": "English", "французский": "French",
    "немецкий": "German", "итальянский": "Italian",
    "испанский": "Spanish", "португальский": "Portuguese",
    "голландский": "Dutch", "шведский": "Swedish",
    "норвежский": "Norwegian", "датский": "Danish",
    "финский": "Finnish", "исландский": "Icelandic",
    "австралийский": "Australian", "канадский": "Canadian",
    "шотландский": "Scottish", "ирландский": "Irish",
    "уэльский": "Welsh", "бразильский": "Brazilian",
    "кубинский": "Cuban", "мексиканский": "Mexican",
    "аргентинский": "Argentine", "японский": "Japanese",
    "китайский": "Chinese", "корейский": "Korean",
    "индийский": "Indian", "африканский": "African",
    "израильский": "Israeli", "турецкий": "Turkish",
    "греческий": "Greek", "румынский": "Romanian",
    "болгарский": "Bulgarian", "сербский": "Serbian",
    "хорватский": "Croatian", "польский": "Polish",
    "чешский": "Czech", "словацкий": "Slovak",
    "венгерский": "Hungarian", "латвийский": "Latvian",
    "литовский": "Lithuanian",
    "русский": "Russian", "советский": "Soviet",
    "африка": "Africa", "европейский": "European",
})

# Known musician names
NAMES = {
    # Full names - sorted by length desc later
    "Амели Ленс": "Amelie Lens",
    "Антониу Карлос Жобин": "Antonio Carlos Jobim",
    "Аль Ди Меола": "Al Di Meola",
    "Анжела Госсов": "Angela Gossow",
    "Арт Блэйки": "Art Blakey",
    "Баден Пауэлл": "Baden Powell",
    "Бен Бёмер": "Ben Böhmer",
    "Билли Холидей": "Billie Holiday",
    "Брэд Мелдау": "Brad Mehldau",
    "Бруно Марс": "Bruno Mars",
    "Виз Халифа": "Wiz Khalifa",
    "Гато Барбьери": "Gato Barbieri",
    "Гленн Миллер": "Glenn Miller",
    "Гораций Силвер": "Horace Silver",
    "Дайана Кролл": "Diana Krall",
    "Джек ДеДжонетт": "Jack DeJohnette",
    "Джеймс Тейлор": "James Taylor",
    "Диззи Гиллеспи": "Dizzy Gillespie",
    "Джон Дигвид": "John Digweed",
    "Джон Зорн": "John Zorn",
    "Джон Колтрейн": "John Coltrane",
    "Джон Маклафлин": "John McLaughlin",
    "Джордж Бенсон": "George Benson",
    "Джошуа Редман": "Joshua Redman",
    "Дэйв Брубек": "Dave Brubeck",
    "Дюк Эллингтон": "Duke Ellington",
    "Жуан Жилберту": "João Gilberto",
    "Камаси Вашингтон": "Kamasi Washington",
    "Каунт Бейси": "Count Basie",
    "Кейт Буш": "Kate Bush",
    "Кенни Гарретт": "Kenny Garrett",
    "Клиффорд Браун": "Clifford Brown",
    "Коулмен Хокинс": "Coleman Hawkins",
    "Крис Поттер": "Chris Potter",
    "Кристиан Макбрайд": "Christian McBride",
    "Лестер Боуи": "Lester Bowie",
    "Лестер Янг": "Lester Young",
    "Ли Морган": "Lee Morgan",
    "Лил Нас Икс": "Lil Nas X",
    "Лил' Ким": "Lil' Kim",
    "Макото Одзонэ": "Makoto Ozone",
    "Маккой Тайнер": "McCoy Tyner",
    "Майлз Дэвис": "Miles Davis",
    "Мелоди Гардо": "Melody Gardot",
    "Мадлен Пейру": "Madeleine Peyroux",
    "Мэрайя Кэри": "Mariah Carey",
    "Нина Симон": "Nina Simone",
    "Нора Джонс": "Norah Jones",
    "Оулавюр Арнальдс": "Ólafur Arnalds",
    "Пако де Лусия": "Paco de Lucía",
    "Пэт Мэтини": "Pat Metheny",
    "Рабих Абу-Халиль": "Rabih Abou-Khalil",
    "Роберт Гласпер": "Robert Glasper",
    "Сара Воан": "Sarah Vaughan",
    "Сесил Тейлор": "Cecil Taylor",
    "Сонни Роллинз": "Sonny Rollins",
    "Стэн Гетц": "Stan Getz",
    "Теллониус Монк": "Thelonious Monk",
    "Тони Уильямс": "Tony Williams",
    "Трэвис Скотт": "Travis Scott",
    "Уинтон Келли": "Wynton Kelly",
    "Уинтон Марсалис": "Wynton Marsalis",
    "Уэйн Шортер": "Wayne Shorter",
    "Фредди Хаббард": "Freddie Hubbard",
    "Херби Хэнкок": "Herbie Hancock",
    "Хуан Аткинс": "Juan Atkins",
    "Чарли Паркер": "Charlie Parker",
    "Чарльз Мингус": "Charles Mingus",
    "Чик Кориа": "Chick Corea",
    "Шарлотта де Витт": "Charlotte de Witte",
    "Элла Фицджеральд": "Ella Fitzgerald",
    "Эрик Придз": "Eric Prydz",
    "Эсперанса Сполдинг": "Esperanza Spalding",
    "Ян Тирсен": "Yann Tiersen",
    "Арильд Андерсен": "Arild Andersen",
    "Тайлер, Создатель": "Tyler, the Creator",
    "Сэм Смит": "Sam Smith",
    "Майли Сайрус": "Miley Cyrus",
    "Рианна": "Rihanna",
    "Принс": "Prince",
    "Леди Гага": "Lady Gaga",
    "Кэти Перри": "Katy Perry",
    "Тейлор Свифт": "Taylor Swift",
    "Бритни Спирс": "Britney Spears",
    "Кристина Агилера": "Christina Aguilera",
    "Шакира": "Shakira",
    "Рики Мартин": "Ricky Martin",
    "Джастин Тимберлейк": "Justin Timberlake",
    "Энрике Иглесиас": "Enrique Iglesias",
    "Роберт Плант": "Robert Plant",
    "Джимми Пейдж": "Jimmy Page",
    "Джим Моррисон": "Jim Morrison",
    "Курт Кобейн": "Kurt Cobain",
    "Эдди Веддер": "Eddie Vedder",
    "Брюс Спрингстин": "Bruce Springsteen",
    "Стивен Тайлер": "Steven Tyler",
    "Аксель Роуз": "Axl Rose",
    "Слэш": "Slash",
    "Мик Джаггер": "Mick Jagger",
    "Кит Ричардс": "Keith Richards",
    "Дэвид Гилмор": "David Gilmour",
    "Роджер Уотерс": "Roger Waters",
    "Фредди Меркьюри": "Freddie Mercury",
    "Брайан Мэй": "Brian May",
    "Эрик Клэптон": "Eric Clapton",
    "Джефф Бек": "Jeff Beck",
    "Марк Нопфлер": "Mark Knopfler",
    "Дэвид Боуи": "David Bowie",
    "Эдди Ван Хален": "Eddie Van Halen",
    "Томми Ли": "Tommy Lee",
    "Никки Сикс": "Nikki Sixx",
    "Винс Нил": "Vince Neil",
    "Пол Стэнли": "Paul Stanley",
    "Джин Симмонс": "Gene Simmons",
    "Элис Купер": "Alice Cooper",
    "Оззи Осборн": "Ozzy Osbourne",
    "Закк Уайлд": "Zakk Wylde",
    "Керри Кинг": "Kerry King",
    "Джеймс Хэтфилд": "James Hetfield",
    "Ларс Ульрих": "Lars Ulrich",
    "Кирк Хэмметт": "Kirk Hammett",
    "Клифф Бёртон": "Cliff Burton",
    "Дэйв Мастейн": "Dave Mustaine",
    "Марти Фридман": "Marty Friedman",
    "Брюс Дикинсон": "Bruce Dickinson",
    "Стив Харрис": "Steve Harris",
    "Нико МакБрейн": "Nicko McBrain",
    "Роб Хэлфорд": "Rob Halford",
    "Том Арайя": "Tom Araya",
    "Джефф Ханнеман": "Jeff Hanneman",
    "Фил Ансельмо": "Phil Anselmo",
    "Джои Джордисон": "Joey Jordison",
    "Кори Тейлор": "Corey Taylor",
    "Серж Танкян": "Serj Tankian",
    "Джонатан Дэвис": "Jonathan Davis",
    "Мэрилин Мэнсон": "Marilyn Manson",
    "Тилль Линдеман": "Till Lindemann",
    "Лемми": "Lemmy",
    "Джо Сатриани": "Joe Satriani",
    "Стив Вай": "Steve Vai",
    "Майкл Джексон": "Michael Jackson",
    "Элтон Джон": "Elton John",
    "Джордж Майкл": "George Michael",
    "Стиви Уандер": "Stevie Wonder",
    "Фил Коллинз": "Phil Collins",
    "Стинг": "Sting",
    "Пол Маккартни": "Paul McCartney",
    "Джон Леннон": "John Lennon",
    "Джордж Харрисон": "George Harrison",
    "Ринго Старр": "Ringo Starr",
    "Боб Дилан": "Bob Dylan",
    "Билли Джоэл": "Billy Joel",
    "Дон Маклин": "Don McLean",
    "Кэрол Кинг": "Carole King",
    "Боно": "Bono",
    "Крис Мартин": "Chris Martin",
    "Том Йорк": "Thom Yorke",
    "Джонни Гринвуд": "Jonny Greenwood",
    "Энни Леннокс": "Annie Lennox",
    "Дэйв Гаан": "Dave Gahan",
    "Мартин Гор": "Martin Gore",
    "Нил Теннант": "Neil Tennant",
    "Роберт Смит": "Robert Smith",
    "Моррисси": "Morrissey",
    "Ян Кёртис": "Ian Curtis",
    "Сид Барретт": "Syd Barrett",
    "Брайан Уилсон": "Brian Wilson",
    "Рэй Дэвис": "Ray Davies",
    "Пит Таунсенд": "Pete Townshend",
    "Роджер Долтри": "Roger Daltrey",
    "Джимми Хендрикс": "Jimi Hendrix",
    "Карлос Сантана": "Carlos Santana",
    "Би Би Кинг": "B.B. King",
    "Мадди Уотерс": "Muddy Waters",
    "Хаулин Вулф": "Howlin' Wolf",
    "Рэй Чарльз": "Ray Charles",
    "Сэм Кук": "Sam Cooke",
    "Отис Реддинг": "Otis Redding",
    "Джеймс Браун": "James Brown",
    "Арета Франклин": "Aretha Franklin",
    "Марвин Гэй": "Marvin Gaye",
    "Смоки Робинсон": "Smokey Robinson",
    "Дайана Росс": "Diana Ross",
    "Джонни Кэш": "Johnny Cash",
    "Вилли Нельсон": "Willie Nelson",
    "Долли Партон": "Dolly Parton",
    "Уитни Хьюстон": "Whitney Houston",
    "Селин Дион": "Celine Dion",
    "Тина Тёрнер": "Tina Turner",
    "Шер": "Cher",
    "Фрэнк Синатра": "Frank Sinatra",
    "Дин Мартин": "Dean Martin",
    "Тони Беннетт": "Tony Bennett",
    "Джуди Гарленд": "Judy Garland",
    "Нат Кинг Коул": "Nat King Cole",
    "Луи Армстронг": "Louis Armstrong",
    "Чет Бейкер": "Chet Baker",
    "Оскар Питерсон": "Oscar Peterson",
    "Пол Дезмонд": "Paul Desmond",
    "Арт Татум": "Art Tatum",
    "Нильс Фрам": "Nils Frahm",
    "Жан-Мишель Жарр": "Jean-Michel Jarre",
    "Вангелис": "Vangelis",
    "Брайан Ино": "Brian Eno",
    "Рюити Сакамото": "Ryuichi Sakamoto",
    "Том Уэйтс": "Tom Waits",
    "Джони Митчелл": "Joni Mitchell",
    "Леонард Коэн": "Leonard Cohen",
    "Пол Саймон": "Paul Simon",
    "Джон Денвер": "John Denver",
    "Ван Моррисон": "Van Morrison",
    "Лестер Янг": "Lester Young",
    "Элла Фицджеральд": "Ella Fitzgerald",
    "Билли Холидей": "Billie Holiday",
    "Сара Воан": "Sarah Vaughan",
    "Чарли Паркер": "Charlie Parker",
    "Диззи Гиллеспи": "Dizzy Gillespie",
    "Майлз Дэвис": "Miles Davis",
    "Джон Колтрейн": "John Coltrane",
    "Телониус Монк": "Thelonious Monk",
    "Чарльз Мингус": "Charles Mingus",
    "Херби Хэнкок": "Herbie Hancock",
    "Чик Кориа": "Chick Corea",
    "Пако де Лусия": "Paco de Lucía",
    "Макс Роуч": "Max Roach",
    "Арт Блэйки": "Art Blakey",
    "Хорас Сильвер": "Horace Silver",
    "Стэн Гетц": "Stan Getz",
    "Дэйв Брубек": "Dave Brubeck",
    "Оскар Питерсон": "Oscar Peterson",
    "Билл Эванс": "Bill Evans",
    "Уинтон Марсалис": "Wynton Marsalis",
    "Пако де Лусия": "Paco de Lucía",
    "Джон Маклафлин": "John McLaughlin",
    "Джо Завинул": "Joe Zawinul",
    "Уэйн Шортер": "Wayne Shorter",
    "Луи Армстронг": "Louis Armstrong",
    "Коулмен Хокинс": "Coleman Hawkins",
    "Сонни Роллинз": "Sonny Rollins",
    "Каунт Бейси": "Count Basie",
    "Дюк Эллингтон": "Duke Ellington",
    "Гленн Миллер": "Glenn Miller",
    "Кенни Кларк": "Kenny Clarke",
    
    # Band/artist names
    "Пинк Флойд": "Pink Floyd",
    "Лед Зеппелин": "Led Zeppelin",
    "Дип Пёрпл": "Deep Purple",
    "Блэк Саббат": "Black Sabbath",
    "Куин": "Queen",
    "Аэросмит": "Aerosmith",
    "Бон Джови": "Bon Jovi",
    "Дайр Стрейтс": "Dire Straits",
    "Деф Леппард": "Def Leppard",
    "Мётли Крю": "Mötley Crüe",
    "Ганз энд Роузес": "Guns N' Roses",
    "Эй Си/Ди Си": "AC/DC",
    "Уайтснейк": "Whitesnake",
}

RU_TO_EN.update(NAMES)

# More phrase-level fixes
PHRASES = {
    "босса-нова": "bossa nova",
    "босса": "bossa",
    "нова": "nova",
    "кул-джаз": "cool jazz",
    "хард-боп": "hard bop",
    "бибоп": "bebop",
    "боп": "bop",
    "грув": "groove",
    "свинг": "swing",
    "фьюжн": "fusion",
    "эйсид-джаз": "acid jazz",
    "электро-свинг": "electro swing",
    "ну-джаз": "nu jazz",
    "смус-джаз": "smooth jazz",
    "модальный": "modal",
    "фри-джаз": "free jazz",
    "авангард-джаз": "avant-garde jazz",
    "пост-боп": "post-bop",
    "страйд": "stride",
    "рэгтайм": "ragtime",
    "диксиленд": "Dixieland",
    "буги-вуги": "boogie-woogie",
    
    # Common words
    "продюсер": "producer",
    "синтезатор": "synthesizer",
    "вертушки": "turntables",
    "Создатель": "the Creator",
    "основал": "founded",
    "написал": "wrote",
    "написана": "was written",
    "название": "name",
    "Название": "Name",
    "концерт": "concert",
    "альбом": "album",
    "песня": "song",
    "исполнитель": "artist",
    "группа": "band",
    "участник": "member",
    "солист": "lead singer",
    "гитарист": "guitarist",
    "басист": "bassist",
    "барабанщик": "drummer",
    "пианист": "pianist",
    "саксофонист": "saxophonist",
    "трубач": "trumpeter",
    "дирижёр": "conductor",
    "композитор": "composer",
    "текст": "lyrics",
    "мелодия": "melody",
    "ритм": "rhythm",
    "припев": "chorus",
    "аранжировка": "arrangement",
    "запись": "recording",
    "релиз": "release",
    "хит": "hit",
    "сингл": "single",
}

RU_TO_EN.update(PHRASES)

# Build regex
sorted_items = sorted(RU_TO_EN.items(), key=lambda x: -len(x[0]))
FIX_RE = re.compile('|'.join(re.escape(k) for k, _ in sorted_items))

def fix_cyr(text):
    return FIX_RE.sub(lambda m: RU_TO_EN[m.group(1)], text)

# Apply Cyrillic fixes
cyr_fixes = 0
for q in en_qs:
    for field in ('text', 'explanation'):
        old = q.get(field, '')
        new = fix_cyr(old)
        if old != new:
            q[field] = new
            cyr_fixes += 1
    for i, opt in enumerate(q.get('options', [])):
        new = fix_cyr(opt)
        if opt != new:
            q['options'][i] = new
            cyr_fixes += 1

print(f"Fixed {cyr_fixes} Cyrillic fields")

# Fix corrupted bytes (эле...тро-house → электро-house)
print("\nStep 3: Fix corrupted bytes")
with open(EN_PATH, 'rb') as f:
    data = f.read()

# Find and fix corrupted эле?тро-house patterns
import re as re_bin
import struct

# Search in raw bytes for corrupted sequences near 'эле' 
for pattern in [b'\\xd1\\x8d\\xd0\\xbb\\xd0\\xb5\\xef\\xbf\\xbd\\xef\\xbf\\xbd\\xd1\\x82\\xd1\\x80\\xd0\\xbe']:
    replacement = b'\\xd1\\x8d\\xd0\\xbb\\xd0\\xb5\\xd0\\xba\\xd1\\x82\\xd1\\x80\\xd0\\xbe'
    count = 0
    import struct as _s
    # Just search for the raw bytes
    target = bytes([0xd1, 0x8d, 0xd0, 0xbb, 0xd0, 0xb5])  # эле
    pos = 0
    while pos < len(data):
        pos = data.find(target, pos)
        if pos < 0:
            break
        # Check if next bytes are к (d0 ba)
        if pos + 6 < len(data) and data[pos+6] != 0xd0 and data[pos+7] != 0xba:
            # This one is corrupted - find ближайшее тро
            tro_target = bytes([0xd1, 0x82, 0xd1, 0x80, 0xd0, 0xbe])
            tro_pos = data.find(tro_target, pos)
            if tro_pos > 0 and tro_pos < pos + 50:
                # Replace everything from эле to тро+3 with электро
                new_segment = target + bytes([0xd0, 0xba, 0xd1, 0x82, 0xd1, 0x80, 0xd0, 0xbe])
                data = data[:pos] + new_segment + data[tro_pos + 6:]
                count += 1
                print(f"  Fixed corrupted bytes at pos {pos}")
        pos += 6

print(f"Fixed {count} corrupted byte sequences")

# Save the fixed file
with open(EN_PATH, 'wb') as f:
    f.write(data)

# Reload after byte fix
with open(EN_PATH, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)
en_qs = en_pack['questions']

# =======================================================
# STEP 2: Fix year questions (ONLY "When was X released?" etc.)
# =======================================================
print("\nStep 4: Fix year questions")

year_fixed = 0
year_when_phrases = ['when was', 'when did', 'in what year', 'what year was']

for q in en_qs:
    qid = q['id']
    ru_q = ru_lookup.get(qid)
    if not ru_q:
        continue
    
    text = q.get('text', '').lower()
    
    # Only fix questions that ask WHEN (not "Which album was released in YEAR")
    is_when_question = any(phrase in text for phrase in year_when_phrases)
    if not is_when_question:
        continue
    
    ru_ci = ru_q.get('correctIndex', -1)
    ru_opts = ru_q.get('options', [])
    if not (0 <= ru_ci < len(ru_opts)):
        continue
    
    correct_year = str(ru_opts[ru_ci])
    if not year_pat.match(correct_year):
        continue  # RU also thinks this is an album question -> skip
    
    en_opts = q.get('options', [])
    en_ci = q.get('correctIndex', -1)
    
    if not (0 <= en_ci < len(en_opts)):
        continue
    
    # Check if already correct
    if en_opts[en_ci] == correct_year:
        continue
    
    # Find the year in options and fix correctIndex
    if correct_year in en_opts:
        new_ci = en_opts.index(correct_year)
        q['correctIndex'] = new_ci
        year_fixed += 1
        print(f"  {qid}: fixed ci {en_ci} -> {new_ci} (year={correct_year})")
    else:
        # Year is not an option — replace the fake answer with the real year
        old_val = en_opts[en_ci]
        en_opts[en_ci] = correct_year
        year_fixed += 1
        print(f"  {qid}: replaced '{old_val}' with '{correct_year}' at idx={en_ci}")

print(f"\nFixed {year_fixed} year questions")

# =======================================================
# FINAL VERIFICATION
# =======================================================
print("\nStep 5: Verification")

# Check Cyrillic
cyr = re.compile(r'[а-яёА-ЯЁ]')
has_cyr = sum(1 for q in en_qs 
              if any(cyr.search(str(q.get(f,''))) or any(cyr.search(str(o)) for o in q.get('options',[])) 
                     for f in ('text','explanation')))
print(f"Questions with Cyrillic: {has_cyr}")

# Check year questions
still_broken = 0
for q in en_qs:
    text = q.get('text', '').lower()
    if not any(phrase in text for phrase in year_when_phrases):
        continue
    ci = q.get('correctIndex', -1)
    opts = q.get('options', [])
    if ci >= 0 and ci < len(opts):
        if not year_pat.match(str(opts[ci])):
            still_broken += 1
            if still_broken <= 5:
                print(f"  STILL BROKEN: {q['id']}: ci={ci} val={opts[ci]} opts={opts}")

print(f"Remaining broken year questions: {still_broken}")

# Check distribution
from collections import Counter
ci_dist = Counter(q['correctIndex'] for q in en_qs)
print(f"correctIndex distribution: {dict(sorted(ci_dist.items()))}")

# =======================================================
# SAVE
# =======================================================
print(f"\nStep 6: Save")
with open(EN_PATH, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(en_pack, f, ensure_ascii=False, indent=1)
    f.write('\n')
print(f"Saved to {EN_PATH}")