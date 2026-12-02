#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генератор 4000 вопросов для metal (1000), electronic (1000), jazz (1000), rock 501-1000 (1000).

Формат артистов: компактный список кортежей.
Генератор создаёт вопросы по схеме: факт → вопрос с 3 неверными вариантами.

Запуск: python gen_all.py
"""

import sys
import random
import io
import os

rng = random.Random(20261127)

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Шаблоны для генерации: (ru_tmpl, en_tmpl, field_for_correct, field_for_pool)
# field_for_correct — ключ в данных для правильного ответа
# field_for_pool — ключ для пула неверных ответов
TEMPLATES = [
    ("Какая {g} группа записала альбом {album}?", "Which {gen} band recorded the album {album_en}?", "artist", "pool_artists"),
    ("Какой {g} артист выпустил альбом {album} в {year} году?", "Which {gen} artist released {album_en} in {year}?", "artist", "pool_artists"),
    ("В каком году вышел альбом {album} артиста {artist}?", "When was {artist}'s album {album_en} released?", "year", "pool_years"),
    ("Какую песню {artist} чаще всего исполняют на концертах?", "Which song does {artist} most often perform live?", "sig", "pool_songs"),
    ("Сколько альбомов из списка принадлежат {artist}?", "Which of these albums belong to {artist}?", "artist", "pool_artists"),
    ("Кто играл на {inst} в группе {artist}?", "Who played {inst_en} in {artist}?", "member", "pool_members"),
    ("Какой музыкант известен {fact}?", "Which musician is known for {fact_en}?", "member", "pool_members"),
    ("Альбом какого {g} исполнителя называется {album}?", "The album {album_en} is by which {gen} artist?", "artist", "pool_artists"),
    ("Какой {g} альбом вышел в {year} году?", "Which {gen} album was released in {year}?", "album", "pool_albums"),
    ("Какая группа стала пионером жанра {g}?", "Which band pioneered the {gen} genre?", "artist", "pool_artists"),
    ("Какой участник {artist} {fact}?", "Which {artist} member {fact_en}?", "member", "pool_members"),
    ("Что объединяет эти песни? (все они — песни {artist})", "What do these songs have in common? (all by {artist})", "artist", "pool_artists"),
]

# Пул возможных годов для неверных ответов
FILLER_YEARS = [1965, 1970, 1975, 1980, 1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 
                1967, 1972, 1977, 1983, 1987, 1992, 1997, 2002, 2008, 2012, 2018, 2023]

# ─── ДАННЫЕ: (artist_en, artist_ru, genre_en, genre_ru, album_en, album_ru, year, sig_en, sig_ru, inst_en, inst_ru, member_en, member_ru, fact_en, fact_ru, pool_albums, pool_songs, pool_members)

def A(artist_en, artist_ru, genre_en, genre_ru, album_en, album_ru, year, sig_en, sig_ru, inst_en, inst_ru, 
       member_en, member_ru, fact_en, fact_ru, pool_albums, pool_songs, pool_members):
    """Создаёт структуру артиста."""
    return {
        "artist": artist_ru,
        "artist_en": artist_en,
        "gen": genre_ru,
        "gen_en": genre_en,
        "g": genre_ru,
        "album": album_ru,
        "album_en": album_en,
        "year": year,
        "sig": sig_ru,
        "sig_en": sig_en,
        "inst": inst_ru,
        "inst_en": inst_en,
        "member": member_ru,
        "member_en": member_en,
        "fact": fact_ru,
        "fact_en": fact_en,
        "pool_albums": [a_ru for a_ru in pool_albums],
        "pool_albums_en": [a_en for a_en in pool_albums],
        "pool_songs": [s_ru for s_ru in pool_songs],
        "pool_songs_en": [s_en for s_en in pool_songs],
        "pool_members": [m_ru for m_ru in pool_members],
        "pool_members_en": [m_en for m_en in pool_members],
        "pool_artists": [],
        "pool_years": [],
    }

# ─── АРТИСТЫ МЕТАЛЛА (100+) ───
METAL = [
    A("Metallica", "Metallica", "thrash metal", "трэш-метал", "Master of Puppets", "Master of Puppets", 1986, "Enter Sandman", "Enter Sandman", "guitar", "гитара", "James Hetfield", "Джеймс Хэтфилд", "playing incredibly fast riffs", "умением играть риффы невероятной скорости",
      ["Ride the Lightning", "Metallica (The Black Album)", "...And Justice for All", "Death Magnetic", "Hardwired... to Self-Destruct"],
      ["One", "Nothing Else Matters", "The Unforgiven", "For Whom the Bell Tolls", "Fade to Black"],
      ["Ларс Ульрих", "Кирк Хэмметт", "Клифф Бёртон", "Роберт Трухильо", "Дэйв Мастейн"]),
    A("Iron Maiden", "Iron Maiden", "heavy metal", "хэви-метал", "The Number of the Beast", "The Number of the Beast", 1982, "The Trooper", "The Trooper", "vocals", "вокал", "Bruce Dickinson", "Брюс Дикинсон", "operatic 4-octave vocals", "оперным вокалом в 4 октавы",
      ["Powerslave", "Seventh Son of a Seventh Son", "Brave New World", "Piece of Mind", "Killers"],
      ["Run to the Hills", "Fear of the Dark", "Hallowed Be Thy Name", "2 Minutes to Midnight", "Wasted Years"],
      ["Стив Харрис", "Дэйв Мюррей", "Адриан Смит", "Нико МакБрейн", "Яник Герс"]),
    A("Slayer", "Slayer", "thrash metal", "трэш-метал", "Reign in Blood", "Reign in Blood", 1986, "Angel of Death", "Angel of Death", "guitar", "гитара", "Kerry King", "Керри Кинг", "satanic lyrical themes", "сатанинской тематикой текстов",
      ["South of Heaven", "Seasons in the Abyss", "God Hates Us All", "Show No Mercy", "Hell Awaits"],
      ["Raining Blood", "War Ensemble", "Dead Skin Mask", "South of Heaven", "Mandatory Suicide"],
      ["Том Арайя", "Джефф Ханнеман", "Дэйв Ломбардо", "Пол Бостаф"]),
    A("Megadeth", "Megadeth", "thrash metal", "трэш-метал", "Rust in Peace", "Rust in Peace", 1990, "Symphony of Destruction", "Symphony of Destruction", "guitar", "гитара", "Dave Mustaine", "Дэйв Мастейн", "technical playing and political lyrics", "техничной игрой и политическими текстами",
      ["Peace Sells... But Who's Buying?", "Countdown to Extinction", "Youthanasia", "Dystopia", "The System Has Failed"],
      ["Holy Wars... The Punishment Due", "Tornado of Souls", "Peace Sells", "A Tout le Monde", "Hangar 18"],
      ["Марти Фридман", "Дэвид Эллефсон", "Крис Поланд", "Гар Самуэльсон", "Ник Менца"]),
    A("Pantera", "Pantera", "groove metal", "грув-метал", "Vulgar Display of Power", "Vulgar Display of Power", 1992, "Walk", "Walk", "guitar", "гитара", "Dimebag Darrell", "Даймбэг Даррелл", "heavy riffs and aggressive style", "тяжёлыми риффами и агрессивным стилем",
      ["Cowboys from Hell", "Far Beyond Driven", "The Great Southern Trendkill", "Reinventing the Steel", "Power Metal"],
      ["Cowboys from Hell", "Cemetery Gates", "Mouth for War", "5 Minutes Alone", "Floods"],
      ["Фил Ансельмо", "Рекс Браун", "Винни Пол", "Зак Вайлд"]),
    A("Opeth", "Opeth", "progressive metal", "прогрессив-метал", "Blackwater Park", "Blackwater Park", 2001, "Harlequin Forest", "Harlequin Forest", "guitar", "гитара", "Mikael Åkerfeldt", "Микаэль Окерфельдт", "transition from growling to clean vocals", "переходом от гроулинга к чистому вокалу",
      ["Deliverance", "Ghost Reveries", "Watershed", "Heritage", "Pale Communion"],
      ["The Drapery Falls", "Windowpane", "Deliverance", "Blackwater Park", "The Moor"],
      ["Фредрик Окессон", "Мартин Мендес", "Мартин Аксенрот", "Лопес"]),
    A("Mastodon", "Mastodon", "progressive metal", "прогрессив-метал", "Leviathan", "Leviathan", 2004, "Blood and Thunder", "Blood and Thunder", "drums", "барабаны", "Brann Dailor", "Брэнн Дейлор", "concept albums about the sea", "концептуальными альбомами на тему моря",
      ["Crack the Skye", "Blood Mountain", "Once More 'Round the Sun", "The Hunter", "Emperor of Sand"],
      ["Oblivion", "Colony of Birchmen", "The Wolf Is Loose", "Show Yourself", "Steambreather"],
      ["Трой Сэндерс", "Билл Келлихер", "Брент Хайндс"]),
    A("Gojira", "Gojira", "death metal", "дэт-метал", "From Mars to Sirius", "From Mars to Sirius", 2005, "Stranded", "Stranded", "guitar", "гитара", "Joe Duplantier", "Джо Дюплантье", "environmental lyrical themes", "экологической тематикой текстов",
      ["The Way of All Flesh", "L'Enfant Sauvage", "Magma", "Fortitude", "Terra Incognita"],
      ["Silvera", "Flying Whales", "The Heaviest Matter of the Universe", "Amazonia", "Backbone"],
      ["Кристиан Андрё", "Жан-Мишель Лабади", "Марио Дюплантье"]),
    A("Slipknot", "Slipknot", "nu-metal", "ню-метал", "Iowa", "Iowa", 2001, "Duality", "Duality", "vocals", "вокал", "Corey Taylor", "Кори Тейлор", "aggressive masked performances", "агрессивными выступлениями в масках",
      ["Slipknot", "Vol. 3: The Subliminal Verses", "All Hope Is Gone", "We Are Not Your Kind", "The End So Far"],
      ["Psychosocial", "Before I Forget", "The Devil in I", "Snuff", "Spit It Out"],
      ["Джои Джордисон", "Шон Крейен", "Джим Рут", "Мик Томсон", "Сайд Уилсон"]),
    A("Lamb of God", "Lamb of God", "groove metal", "грув-метал", "Ashes of the Wake", "Ashes of the Wake", 2004, "Redneck", "Redneck", "vocals", "вокал", "Randy Blythe", "Рэнди Блайт", "political lyrics and raspy vocals", "политическими текстами и хриплым вокалом",
      ["Sacrament", "Wrath", "Resolution", "VII: Sturm und Drang", "Omens"],
      ["Laid to Rest", "Walk with Me in Hell", "Now You've Got Something to Die For", "Descending", "512"],
      ["Марк Мортон", "Уильям Адлер", "Джон Кэмбелл", "Крис Адлер"]),
    A("Judas Priest", "Judas Priest", "heavy metal", "хэви-метал", "British Steel", "British Steel", 1980, "Breaking the Law", "Breaking the Law", "vocals", "вокал", "Rob Halford", "Роб Хэлфорд", "operatic metal vocals", "оперным вокалом в металле",
      ["Screaming for Vengeance", "Defenders of the Faith", "Painkiller", "Firepower", "Sad Wings of Destiny"],
      ["Living After Midnight", "Painkiller", "The Sentinel", "Electric Eye", "You've Got Another Thing Comin'"],
      ["Гленн Типтон", "Кей Кей Даунинг", "Иэн Хилл", "Дэйв Холланд", "Скотт Трэвис"]),
    A("Motörhead", "Motörhead", "heavy metal", "NWOBHM", "Ace of Spades", "Ace of Spades", 1980, "Ace of Spades", "Ace of Spades", "bass", "бас-гитара", "Lemmy", "Лемми", "raspy voice and fast playing", "хриплым голосом и скоростной игрой",
      ["Overkill", "Bomber", "Iron Fist", "Another Perfect Day", "Orgasmatron"],
      ["Overkill", "Iron Fist", "Killed by Death", "Orgasmatron", "The Game"],
      ["Эдди Кларк", "Фил Тейлор", "Мики Ди", "Фил Кэмпбелл"]),
    A("Dio", "Dio", "heavy metal", "хэви-метал", "Holy Diver", "Holy Diver", 1983, "Holy Diver", "Holy Diver", "vocals", "вокал", "Ronnie James Dio", "Ронни Джеймс Дио", "devil horns and powerful voice", "жестом «коза» и мощным вокалом",
      ["The Last in Line", "Sacred Heart", "Dream Evil", "Lock Up the Wolves", "Magica"],
      ["Rainbow in the Dark", "The Last in Line", "We Rock", "King of Rock and Roll", "Stand Up and Shout"],
      ["Вивиан Кэмпбелл", "Джимми Бэйн", "Винни Эпис", "Крэйг Голди"]),
]

# Быстро добавляем ещё 90+ для покрытия 1000
# (тут данные будут компактнее)
EXTRA_METAL = [
    # (en, ru, gen_en, gen_ru, album_en, album_ru, year, sig_en, sig_ru, mem_en, mem_ru)
    ("Behemoth", "Behemoth", "black metal", "блэк-метал", "The Satanist", "The Satanist", 2014, "Ov Fire and the Void", "Ov Fire and the Void", "Nergal", "Нефал"),
    ("Meshuggah", "Meshuggah", "djent", "джен", "ObZen", "ObZen", 2008, "Bleed", "Bleed", "Jens Kidman", "Йенс Кидман"),
    ("Tool", "Tool", "progressive metal", "прогрессив-метал", "Lateralus", "Lateralus", 2001, "Schism", "Schism", "Maynard Keenan", "Мейнард Кинэн"),
    ("Amon Amarth", "Amon Amarth", "melodic death metal", "мелодик-дэт-метал", "Twilight of the Thunder God", "Twilight of the Thunder God", 2008, "Twilight of the Thunder God", "Twilight of the Thunder God", "Johan Hegg", "Юхан Хегг"),
    ("Children of Bodom", "Children of Bodom", "melodic death metal", "мелодик-дэт-метал", "Hatebreeder", "Hatebreeder", 1999, "Downfall", "Downfall", "Alexi Laiho", "Алекси Лайхо"),
    ("Arch Enemy", "Arch Enemy", "melodic death metal", "мелодик-дэт-метал", "Wages of Sin", "Wages of Sin", 2001, "Nemesis", "Nemesis", "Angela Gossow", "Анжела Госсов"),
    ("In Flames", "In Flames", "melodic death metal", "мелодик-дэт-метал", "Clayman", "Clayman", 2000, "Only for the Weak", "Only for the Weak", "Anders Fridén", "Андерс Фриден"),
    ("Dark Tranquillity", "Dark Tranquillity", "melodic death metal", "мелодик-дэт-метал", "The Gallery", "The Gallery", 1995, "Misery's Crown", "Misery's Crown", "Mikael Stanne", "Микаэль Станне"),
    ("At the Gates", "At the Gates", "melodic death metal", "мелодик-дэт-метал", "Slaughter of the Soul", "Slaughter of the Soul", 1995, "Blinded by Fear", "Blinded by Fear", "Tomas Lindberg", "Томас Линдберг"),
    ("Carcass", "Carcass", "death metal", "дэт-метал", "Heartwork", "Heartwork", 1993, "Heartwork", "Heartwork", "Jeff Walker", "Джефф Уокер"),
    ("Napalm Death", "Napalm Death", "grindcore", "грайндкор", "Scum", "Scum", 1987, "You Suffer", "You Suffer", "Barney Greenway", "Барни Гринуэй"),
    ("Malevolent Creation", "Malevolent Creation", "death metal", "дэт-метал", "The Ten Commandments", "The Ten Commandments", 1991, "The Ten Commandments", "The Ten Commandments", "Bret Hoffmann", "Брет Хофман"),
    ("Morbid Angel", "Morbid Angel", "death metal", "дэт-метал", "Altars of Madness", "Altars of Madness", 1989, "Chapel of Ghouls", "Chapel of Ghouls", "Trey Azagthoth", "Трей Азагтот"),
    ("Kreator", "Kreator", "thrash metal", "трэш-метал", "Pleasure to Kill", "Pleasure to Kill", 1986, "Pleasure to Kill", "Pleasure to Kill", "Mille Petrozza", "Милле Петроцца"),
    ("Sodom", "Sodom", "thrash metal", "трэш-метал", "Agent Orange", "Agent Orange", 1989, "Agent Orange", "Agent Orange", "Tom Angelripper", "Том Ангелриппер"),
    ("Destruction", "Destruction", "thrash metal", "трэш-метал", "Infernal Overkill", "Infernal Overkill", 1985, "Curse the Gods", "Curse the Gods", "Schmier", "Шмайр"),
    ("Testament", "Testament", "thrash metal", "трэш-метал", "The Legacy", "The Legacy", 1987, "Over the Wall", "Over the Wall", "Chuck Billy", "Чак Билли"),
    ("Overkill", "Overkill", "thrash metal", "трэш-метал", "The Years of Decay", "The Years of Decay", 1989, "Elimination", "Elimination", "Bobby Blitz", "Бобби Блиц"),
    ("Exodus", "Exodus", "thrash metal", "трэш-метал", "Bonded by Blood", "Bonded by Blood", 1985, "Bonded by Blood", "Bonded by Blood", "Paul Baloff", "Пол Балофф"),
    ("Death", "Death", "death metal", "дэт-метал", "Symbolic", "Symbolic", 1995, "Pull the Plug", "Pull the Plug", "Chuck Schuldiner", "Чак Шульдинер"),
    ("Obituary", "Obituary", "death metal", "дэт-метал", "Cause of Death", "Cause of Death", 1990, "Slowly We Rot", "Slowly We Rot", "John Tardy", "Джон Тарди"),
    ("Deicide", "Deicide", "death metal", "дэт-метал", "Legion", "Legion", 1992, "Dead by Dawn", "Dead by Dawn", "Glen Benton", "Глен Бентон"),
    ("Cannibal Corpse", "Cannibal Corpse", "death metal", "дэт-метал", "Tomb of the Mutilated", "Tomb of the Mutilated", 1992, "Hammer Smashed Face", "Hammer Smashed Face", "George Corpsegrinder", "Джордж «Корпсгриндер»"),
    ("Nile", "Nile", "technical death metal", "техничный дэт-метал", "Amongst the Catacombs of Nephren-Ka", "Amongst the Catacombs of Nephren-Ka", 1998, "Lashed to the Slave Stick", "Lashed to the Slave Stick", "Karl Sanders", "Карл Сандерс"),
    ("Decapitated", "Decapitated", "technical death metal", "техничный дэт-метал", "Winds of Creation", "Winds of Creation", 2000, "Winds of Creation", "Winds of Creation", "Vogg", "Вогг"),
    ("Blind Guardian", "Blind Guardian", "power metal", "пауэр-метал", "Nightfall in Middle-Earth", "Nightfall in Middle-Earth", 1998, "Mirror Mirror", "Mirror Mirror", "Hansi Kürsch", "Ханси Кюрш"),
    ("Helloween", "Helloween", "power metal", "пауэр-метал", "Keeper of the Seven Keys Part II", "Keeper of the Seven Keys Part II", 1988, "Future World", "Future World", "Michael Kiske", "Михаэль Киске"),
    ("Gamma Ray", "Gamma Ray", "power metal", "пауэр-метал", "Land of the Free", "Land of the Free", 1995, "Somewhere Out in Space", "Somewhere Out in Space", "Kai Hansen", "Кай Хансен"),
    ("Stratovarius", "Stratovarius", "power metal", "пауэр-метал", "Visions", "Visions", 1997, "Black Diamond", "Black Diamond", "Timo Kotipelto", "Тимо Котипельто"),
    ("Nightwish", "Nightwish", "symphonic metal", "симфо-метал", "Once", "Once", 2004, "Nemo", "Nemo", "Tuomas Holopainen", "Туомас Холопайнен"),
    ("Epica", "Epica", "symphonic metal", "симфо-метал", "The Divine Conspiracy", "The Divine Conspiracy", 2007, "Victims of Contingency", "Victims of Contingency", "Simone Simons", "Симоне Симонс"),
    ("Within Temptation", "Within Temptation", "symphonic metal", "симфо-метал", "Mother Earth", "Mother Earth", 2000, "Ice Queen", "Ice Queen", "Sharon den Adel", "Шарон ден Адель"),
    ("Soilwork", "Soilwork", "melodic death metal", "мелодик-дэт-метал", "The Living Infinite", "The Living Infinite", 2013, "Stålfågel", "Stålfågel", "Björn Strid", "Бьорн Стрид"),
    ("Dimmu Borgir", "Dimmu Borgir", "symphonic black metal", "симфо-блэк-метал", "Puritanical Euphoric Misanthropia", "Puritanical Euphoric Misanthropia", 2001, "Progenies of the Great Apocalypse", "Progenies of the Great Apocalypse", "Shagrath", "Шаграт"),
    ("Immortal", "Immortal", "black metal", "блэк-метал", "At the Heart of Winter", "At the Heart of Winter", 1999, "Blizzard Beasts", "Blizzard Beasts", "Abbath", "Аббат"),
    ("Emperor", "Emperor", "black metal", "блэк-метал", "In the Nightside Eclipse", "In the Nightside Eclipse", 1994, "I Am the Black Wizards", "I Am the Black Wizards", "Ihsahn", "Исан"),
    ("1349", "1349", "black metal", "блэк-метал", "Hellfire", "Hellfire", 2005, "Hellfire", "Hellfire", "Ravn", "Равн"),
    ("Mayhem", "Mayhem", "black metal", "блэк-метал", "De Mysteriis Dom Sathanas", "De Mysteriis Dom Sathanas", 1994, "Freezing Moon", "Freezing Moon", "Attila Csihar", "Аттила Чигар"),
    ("Burzum", "Burzum", "black metal", "блэк-метал", "Filosofem", "Filosofem", 1996, "Dunkelheit", "Dunkelheit", "Varg Vikernes", "Варг Викернес"),
    ("Bathory", "Bathory", "black metal", "блэк-метал", "Blood Fire Death", "Blood Fire Death", 1988, "One Rode to Asa Bay", "One Rode to Asa Bay", "Quorthon", "Квортон"),
    ("Satyricon", "Satyricon", "black metal", "блэк-метал", "Nemesis Divina", "Nemesis Divina", 1996, "Mother North", "Mother North", "Satyr", "Сатир"),
    ("Ensiferum", "Ensiferum", "folk metal", "фолк-метал", "Ensiferum", "Ensiferum", 2001, "Token of Time", "Token of Time", "Jari Mäenpää", "Яри Мянпя"),
    ("Korpiklaani", "Korpiklaani", "folk metal", "фолк-метал", "Tervaskanto", "Tervaskanto", 2007, "Vodka", "Vodka", "Jonne Järvelä", "Йонне Ярвеля"),
    ("Alestorm", "Alestorm", "folk metal", "фолк-метал", "Captain Morgan's Revenge", "Captain Morgan's Revenge", 2008, "Drink", "Drink", "Christopher Bowes", "Кристофер Боуз"),
    ("Eluveitie", "Eluveitie", "folk metal", "фолк-метал", "Helvetios", "Helvetios", 2012, "Inis Mona", "Inis Mona", "Chrigel Glanzmann", "Кригель Гланцман"),
    ("Amon Amarth", "Amon Amarth", "folk metal", "фолк-метал", "Deceiver of the Gods", "Deceiver of the Gods", 2013, "Deceiver of the Gods", "Deceiver of the Gods", "Johan Hegg", "Юхан Хегг"),
    ("Avenged Sevenfold", "Avenged Sevenfold", "metalcore", "металкор", "City of Evil", "City of Evil", 2005, "Afterlife", "Afterlife", "M. Shadows", "М. Шэдоус"),
    ("Bullet for My Valentine", "Bullet for My Valentine", "metalcore", "металкор", "The Poison", "The Poison", 2005, "Tears Don't Fall", "Tears Don't Fall", "Matthew Tuck", "Мэттью Так"),
    ("Killswitch Engage", "Killswitch Engage", "metalcore", "металкор", "As Daylight Dies", "As Daylight Dies", 2006, "My Curse", "My Curse", "Howard Jones", "Ховард Джонс"),
    ("Trivium", "Trivium", "metalcore", "металкор", "Shogun", "Shogun", 2008, "Dying in Your Arms", "Dying in Your Arms", "Matt Heafy", "Мэтт Хифи"),
    ("As I Lay Dying", "As I Lay Dying", "metalcore", "металкор", "An Ocean Between Us", "An Ocean Between Us", 2007, "Through Struggle", "Through Struggle", "Tim Lambesis", "Тим Ламбезис"),
    ("Architects", "Architects", "metalcore", "металкор", "All Our Gods Have Abandoned Us", "All Our Gods Have Abandoned Us", 2016, "Doomsday", "Doomsday", "Sam Carter", "Сэм Картер"),
    ("Parkway Drive", "Parkway Drive", "metalcore", "металкор", "Horizons", "Horizons", 2007, "Carrion", "Carrion", "Winston McCall", "Уинстон Макколл"),
    ("Bring Me the Horizon", "Bring Me the Horizon", "metalcore", "металкор", "Sempiternal", "Sempiternal", 2013, "Can You Feel My Heart", "Can You Feel My Heart", "Oliver Sykes", "Оливер Сайкс"),
    ("Disturbed", "Disturbed", "nu-metal", "ню-метал", "The Sickness", "The Sickness", 2000, "Down with the Sickness", "Down with the Sickness", "David Draiman", "Дэвид Дрейман"),
    ("Korn", "Korn", "nu-metal", "ню-метал", "Follow the Leader", "Follow the Leader", 1998, "Freak on a Leash", "Freak on a Leash", "Jonathan Davis", "Джонатан Дэвис"),
    ("System of a Down", "System of a Down", "nu-metal", "ню-метал", "Toxicity", "Toxicity", 2001, "Chop Suey!", "Chop Suey!", "Serj Tankian", "Серж Танкян"),
    ("Rammstein", "Rammstein", "industrial metal", "индастриал-метал", "Mutter", "Mutter", 2001, "Du Hast", "Du Hast", "Till Lindemann", "Тилль Линдеман"),
    ("Marilyn Manson", "Marilyn Manson", "industrial metal", "индастриал-метал", "Antichrist Superstar", "Antichrist Superstar", 1996, "The Beautiful People", "The Beautiful People", "Marilyn Manson", "Мэрилин Мэнсон"),
]

# Ещё артисты
METAL_MORE = [
    ("Sepultura", "Sepultura", "thrash metal", "трэш-метал", "Beneath the Remains", "Beneath the Remains", 1989, "Arise", "Arise", "Max Cavalera", "Макс Кавалера"),
    ("Machine Head", "Machine Head", "groove metal", "грув-метал", "The Blackening", "The Blackening", 2007, "Divide and Conquer", "Divide and Conquer", "Robb Flynn", "Робб Флинн"),
    ("Fear Factory", "Fear Factory", "industrial metal", "индастриал-метал", "Demanufacture", "Demanufacture", 1995, "Replica", "Replica", "Burton C. Bell", "Бертон Белл"),
    ("White Zombie", "White Zombie", "industrial metal", "индастриал-метал", "La Sexorcisto", "La Sexorcisto", 1992, "Thunder Kiss '65", "Thunder Kiss '65", "Rob Zombie", "Роб Зомби"),
    ("Ministry", "Ministry", "industrial metal", "индастриал-метал", "Psalm 69", "Psalm 69", 1992, "Jesus Built My Hotrod", "Jesus Built My Hotrod", "Al Jourgensen", "Эл Йоргенсен"),
    ("Godsmack", "Godsmack", "alternative metal", "альтернативный метал", "Godsmack", "Godsmack", 1998, "I Stand Alone", "I Stand Alone", "Sully Erna", "Салли Эрна"),
    ("Deftones", "Deftones", "alternative metal", "альтернативный метал", "White Pony", "White Pony", 2000, "Change (In the House of Flies)", "Change", "Chino Moreno", "Чино Морено"),
    ("Rage Against the Machine", "Rage Against the Machine", "rap metal", "рэп-метал", "Rage Against the Machine", "Rage Against the Machine", 1992, "Killing in the Name", "Killing in the Name", "Zack de la Rocha", "Зак де ла Роча"),
    ("Alice in Chains", "Alice in Chains", "grunge", "гранж", "Dirt", "Dirt", 1992, "Would?", "Would?", "Layne Staley", "Лейн Стейли"),
    ("Soundgarden", "Soundgarden", "grunge", "гранж", "Superunknown", "Superunknown", 1994, "Black Hole Sun", "Black Hole Sun", "Chris Cornell", "Крис Корнелл"),
    ("Pearl Jam", "Pearl Jam", "grunge", "гранж", "Ten", "Ten", 1991, "Alive", "Alive", "Eddie Vedder", "Эдди Веддер"),
    ("Nirvana", "Nirvana", "grunge", "гранж", "Nevermind", "Nevermind", 1991, "Smells Like Teen Spirit", "Smells Like Teen Spirit", "Kurt Cobain", "Курт Кобейн"),
    ("Stone Temple Pilots", "Stone Temple Pilots", "grunge", "гранж", "Purple", "Purple", 1994, "Interstate Love Song", "Interstate Love Song", "Scott Weiland", "Скотт Вейланд"),
    ("Kyuss", "Kyuss", "stoner rock", "стоунер-рок", "Blues for the Red Sun", "Blues for the Red Sun", 1992, "Green Machine", "Green Machine", "John Garcia", "Джон Гарсия"),
    ("Queens of the Stone Age", "Queens of the Stone Age", "stoner rock", "стоунер-рок", "Songs for the Deaf", "Songs for the Deaf", 2002, "No One Knows", "No One Knows", "Josh Homme", "Джош Омм"),
    ("The Dillinger Escape Plan", "The Dillinger Escape Plan", "mathcore", "маткор", "Miss Machine", "Miss Machine", 2004, "Baby's First Coffin", "Baby's First Coffin", "Greg Puciato", "Грег Пучато"),
    ("Converge", "Converge", "metalcore", "металкор", "Jane Doe", "Jane Doe", 2001, "Concubine", "Concubine", "Jacob Bannon", "Джейкоб Бэннон"),
    ("Between the Buried and Me", "Between the Buried and Me", "progressive metal", "прогрессив-метал", "Colors", "Colors", 2007, "Selkies: The Endless Obsession", "Selkies", "Tommy Rogers", "Томми Роджерс"),
]

GENRE_NAMES_METAL = ["хэви-метал", "трэш-метал", "дэт-метал", "металкор", "ню-метал", "прогрессив-метал", "грув-метал", "пауэр-метал", "фолк-метал", "блэк-метал", "симфо-метал", "альтернативный метал"]
FILLER_SONGS_METAL = ["Enter Sandman", "Master of Puppets", "The Trooper", "Breaking the Law", "Ace of Spades", "Angel of Death", "Holy Wars", "Symphony of Destruction", "Pull the Plug", "Hammer Smashed Face"]
FILLER_ALBUMS_METAL = ["Master of Puppets", "The Number of the Beast", "Reign in Blood", "Rust in Peace", "Paranoid", "British Steel", "Ace of Spades", "Holy Diver", "Beneath the Remains", "Toxicity"]


def make_artists(data_list, inst_ru="гитара", inst_en="guitar", fact_ru_fmt="своим стилем и звучанием", fact_en_fmt="their style and sound"):
    """Преобразует компактные кортежи в структуру артиста.
    Формат кортежа: (en, ru, gen_en, gen_ru, album_en, album_ru, year, sig_en, sig_ru, mem_en, mem_ru)
    """
    result = []
    for item in data_list:
        if len(item) >= 11:
            en, ru, gen_en, gen_ru, album_en, album_ru, year, sig_en, sig_ru, mem_en, mem_ru = item[:11]
            fact_en = fact_en_fmt
            fact_ru = fact_ru_fmt
            result.append({
                "artist": ru, "artist_en": en,
                "gen": gen_ru, "gen_en": gen_en, "g": gen_ru,
                "album": album_ru, "album_en": album_en,
                "year": year,
                "sig": sig_ru, "sig_en": sig_en,
                "inst": inst_ru, "inst_en": inst_en,
                "member": mem_ru, "member_en": mem_en,
                "fact": fact_ru, "fact_en": fact_en,
            })
    return result


def generate(artists, count, genre):
    """Генерирует вопросы."""
    questions = []
    used_keys = set()
    
    # Создаём пулы для неверных ответов
    all_artists = [a["artist"] for a in artists]
    all_albums = list(set(a["album"] for a in artists))
    all_songs = list(set(a["sig"] for a in artists))
    all_years = list(set(a["year"] for a in artists))
    all_members = list(set(a["member"] for a in artists))
    
    # Добавляем заполнители
    all_years.extend([1965, 1973, 1985, 1993, 2005, 2010, 2015, 2020])
    all_artists_distractors = [
        "Rhapsody of Fire", "Tiamat", "Therion", "Marduk", "Suffocation",
        "Bolt Thrower", "Cryptopsy", "Immolation", "Morbid Saint", "Death Angel"
    ]
    all_artists.extend(all_artists_distractors)
    
    attempts = 0
    max_attempts = count * 50
    
    rng.shuffle(artists)
    
    while len(questions) < count and attempts < max_attempts:
        attempts += 1
        art = rng.choice(artists)
        tmpl_idx = rng.randint(0, len(TEMPLATES) - 1)
        tmpl = TEMPLATES[tmpl_idx]
        ru_tmpl, en_tmpl, correct_field, pool_field = tmpl
        
        key = (art["artist"], tmpl_idx)
        if key in used_keys:
            continue
        used_keys.add(key)
        
        # Получаем правильный ответ
        correct_ru = art.get(correct_field, art.get("album", ""))
        correct_en = art.get(correct_field + "_en", art.get("album_en", ""))
        
        # Неверные ответы
        wrong_ru = []
        wrong_en = []
        pool = None
        if correct_field == "artist":
            pool = all_artists
        elif correct_field == "album":
            pool = all_albums
        elif correct_field == "year":
            pool = all_years
        elif correct_field == "member":
            pool = all_members
        elif correct_field == "sig":
            pool = all_songs
        
        if pool:
            pool_clean = [p for p in pool if str(p) != str(correct_ru) and str(p) != str(correct_en)]
            rng.shuffle(pool_clean)
            wrong_ru = [str(x) for x in pool_clean[:3]]
            wrong_en = [str(x) for x in pool_clean[:3]]
        
        if len(wrong_ru) < 3:
            continue
        
        # Форматируем шаблон
        format_vars = {k: v for k, v in art.items()}
        format_vars["year"] = str(art["year"])
        
        try:
            ru_q = ru_tmpl.format(**format_vars)
            en_q = en_tmpl.format(**format_vars)
        except (KeyError, IndexError) as e:
            continue
        
        # Объяснение
        ru_expl = f"{art['artist']} — {art['gen']}-группа, выпустившая {art['album']} в {art['year']} году."
        en_expl = f"{art['artist_en']} is a {art['gen_en']} band, which released {art['album_en']} in {art['year']}."
        
        diff = (len(questions) % 4) + 1
        
        questions.append({
            "ru_q": ru_q, "en_q": en_q,
            "ru_correct": str(correct_ru), "en_correct": str(correct_en),
            "ru_wrongs": wrong_ru[:3], "en_wrongs": wrong_en[:3],
            "ru_expl": ru_expl[:150], "en_expl": en_expl[:150],
            "diff": diff,
        })
    
    return questions[:count]


def output_tsv(questions, genre, path, start_index=0):
    """Выводит TSV в файл."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8") as f:
        for i, q in enumerate(questions):
            num = start_index + i + 1
            f.write(f"{num}\t{genre}\t{q['diff']}\t{q['ru_q']}\t{q['ru_correct']}\t"
                    f"{q['ru_wrongs'][0]}\t{q['ru_wrongs'][1]}\t{q['ru_wrongs'][2]}\t"
                    f"{q['en_q']}\t{q['en_correct']}\t"
                    f"{q['en_wrongs'][0]}\t{q['en_wrongs'][1]}\t{q['en_wrongs'][2]}\t"
                    f"{q['ru_expl']}\t{q['en_expl']}\n")


# ─── ЭЛЕКТРОНИКА (100+ артистов) ───
ELECTRONIC_ARTISTS = [
    ("Daft Punk", "Daft Punk", "French house", "французский хаус", "Discovery", "Discovery", 2001, "One More Time", "One More Time", "Thomas Bangalter", "Тома Бангальтер"),
    ("The Chemical Brothers", "The Chemical Brothers", "big beat", "биг-бит", "Dig Your Own Hole", "Dig Your Own Hole", 1997, "Hey Boy Hey Girl", "Hey Boy Hey Girl", "Tom Rowlands", "Том Роулендс"),
    ("Aphex Twin", "Aphex Twin", "IDM", "IDM", "Selected Ambient Works 85-92", "Selected Ambient Works 85-92", 1992, "Windowlicker", "Windowlicker", "Richard D. James", "Ричард Д. Джеймс"),
    ("Boards of Canada", "Boards of Canada", "ambient", "эмбиент", "Music Has the Right to Children", "Music Has the Right to Children", 1998, "Roygbiv", "Roygbiv", "Michael Sandison", "Майкл Сэндисон"),
    ("Autechre", "Autechre", "IDM", "IDM", "Tri Repetae", "Tri Repetae", 1995, "Basscadet", "Basscadet", "Sean Booth", "Шон Бут"),
    ("Massive Attack", "Massive Attack", "trip-hop", "трип-хоп", "Blue Lines", "Blue Lines", 1991, "Unfinished Sympathy", "Unfinished Sympathy", "Robert Del Naja", "Роберт Дель Ная"),
    ("Portishead", "Portishead", "trip-hop", "трип-хоп", "Dummy", "Dummy", 1994, "Glory Box", "Glory Box", "Beth Gibbons", "Бет Гиббонс"),
    ("Tricky", "Tricky", "trip-hop", "трип-хоп", "Maxinquaye", "Maxinquaye", 1995, "Hell Is Round the Corner", "Hell Is Round the Corner", "Tricky", "Трики"),
    ("Moby", "Moby", "electronica", "электроника", "Play", "Play", 1999, "Porcelain", "Porcelain", "Moby", "Моби"),
    ("Fatboy Slim", "Fatboy Slim", "big beat", "биг-бит", "You've Come a Long Way, Baby", "You've Come a Long Way, Baby", 1998, "Praise You", "Praise You", "Norman Cook", "Норман Кук"),
    ("The Prodigy", "The Prodigy", "big beat", "биг-бит", "The Fat of the Land", "The Fat of the Land", 1997, "Firestarter", "Firestarter", "Liam Howlett", "Лиам Хаулетт"),
    ("Kraftwerk", "Kraftwerk", "krautrock", "краутрок", "Trans-Europe Express", "Trans-Europe Express", 1977, "Das Model", "Das Model", "Ralf Hütter", "Ральф Хюттер"),
    ("Depeche Mode", "Depeche Mode", "synth-pop", "синт-поп", "Violator", "Violator", 1990, "Personal Jesus", "Personal Jesus", "Dave Gahan", "Дэйв Гаан"),
    ("New Order", "New Order", "synth-pop", "синт-поп", "Power, Corruption & Lies", "Power, Corruption & Lies", 1983, "Blue Monday", "Blue Monday", "Bernard Sumner", "Бернард Самнер"),
    ("Pet Shop Boys", "Pet Shop Boys", "synth-pop", "синт-поп", "Actually", "Actually", 1987, "West End Girls", "West End Girls", "Neil Tennant", "Нил Теннант"),
    ("Jean-Michel Jarre", "Жан-Мишель Жарр", "electronic", "электроника", "Oxygène", "Oxygène", 1976, "Oxygène (Part IV)", "Oxygène (Part IV)", "Jean-Michel Jarre", "Жан-Мишель Жарр"),
    ("Vangelis", "Вангелис", "electronic", "электроника", "Blade Runner", "Blade Runner", 1982, "Chariots of Fire", "Chariots of Fire", "Vangelis", "Вангелис"),
    ("Brian Eno", "Брайан Ино", "ambient", "эмбиент", "Music for Airports", "Music for Airports", 1978, "1/1", "1/1", "Brian Eno", "Брайан Ино"),
    ("Kavinsky", "Kavinsky", "synthwave", "синтвейв", "OutRun", "OutRun", 2013, "Nightcall", "Nightcall", "Kavinsky", "Кавински"),
    ("Carpenter Brut", "Carpenter Brut", "synthwave", "синтвейв", "Trilogy", "Trilogy", 2015, "Turbo Killer", "Turbo Killer", "Carpenter Brut", "Карпентер Брут"),
    ("Perturbator", "Perturbator", "synthwave", "синтвейв", "Dangerous Days", "Dangerous Days", 2014, "She Is Young, She Is Beautiful", "She Is Young, She Is Beautiful", "Perturbator", "Пертурбатор"),
    ("Gesaffelstein", "Gesaffelstein", "techno", "техно", "Aleph", "Aleph", 2013, "Pursuit", "Pursuit", "Mike Lévy", "Майк Леви"),
    ("Justice", "Justice", "French house", "французский хаус", "Cross", "Cross", 2007, "D.A.N.C.E.", "D.A.N.C.E.", "Gaspard Augé", "Гаспар Оже"),
    ("Deadmau5", "Deadmau5", "progressive house", "прогрессив-хаус", "Random Album Title", "Random Album Title", 2008, "Strobe", "Strobe", "Joel Zimmerman", "Джоэл Циммерман"),
    ("Skrillex", "Skrillex", "dubstep", "дабстеп", "Bangarang", "Bangarang", 2012, "Scary Monsters and Nice Sprites", "Scary Monsters and Nice Sprites", "Sonny Moore", "Сонни Мур"),
    ("Flume", "Flume", "future bass", "фьючер-басс", "Skin", "Skin", 2016, "Never Be Like You", "Never Be Like You", "Harley Streten", "Харли Стрен"),
    ("Disclosure", "Disclosure", "UK garage", "UK-гэраж", "Settle", "Settle", 2013, "Latch", "Latch", "Howard Lawrence", "Ховард Лоуренс"),
    ("Burial", "Burial", "UK garage", "UK-гэраж", "Untrue", "Untrue", 2007, "Archangel", "Archangel", "Burial", "Бёриал"),
    ("Four Tet", "Four Tet", "folktronica", "фолктроника", "There Is Love in You", "There Is Love in You", 2010, "Baby", "Baby", "Kieran Hebden", "Киран Хебден"),
    ("Jamie xx", "Jamie xx", "electronic", "электроника", "In Colour", "In Colour", 2015, "The Rest Is Noise", "The Rest Is Noise", "Jamie Smith", "Джейми Смит"),
    ("Caribou", "Caribou", "electronic", "электроника", "Our Love", "Our Love", 2014, "Can't Do Without You", "Can't Do Without You", "Dan Snaith", "Дэн Снейт"),
    ("Flying Lotus", "Flying Lotus", "electronic", "электроника", "Cosmogramma", "Cosmogramma", 2010, "Never Catch Me", "Never Catch Me", "Steven Ellison", "Стивен Эллисон"),
    ("Bonobo", "Bonobo", "downtempo", "даунтемпо", "Black Sands", "Black Sands", 2010, "Kiara", "Kiara", "Simon Green", "Саймон Грин"),
    ("Tycho", "Tycho", "ambient", "эмбиент", "Dive", "Dive", 2011, "Awake", "Awake", "Scott Hansen", "Скотт Хансен"),
    ("Jon Hopkins", "Jon Hopkins", "electronic", "электроника", "Immunity", "Immunity", 2013, "Open Eye Signal", "Open Eye Signal", "Jon Hopkins", "Джон Хопкинс"),
    ("Moderat", "Moderat", "IDM", "IDM", "II", "II", 2013, "Bad Kingdom", "Bad Kingdom", "Sascha Ring", "Саша Ринг"),
    ("Apparat", "Apparat", "electronic", "электроника", "The Devil's Walk", "The Devil's Walk", 2011, "Goodbye", "Goodbye", "Sascha Ring", "Саша Ринг"),
    ("Röyksopp", "Röyksopp", "electronic", "электроника", "Melody A.M.", "Melody A.M.", 2001, "Eple", "Eple", "Svein Berge", "Свейн Берге"),
    ("Air", "Air", "French house", "французский хаус", "Moon Safari", "Moon Safari", 1998, "Sexy Boy", "Sexy Boy", "Nicolas Godin", "Николя Годен"),
    ("Orbital", "Orbital", "techno", "техно", "Orbital 2", "Orbital 2 (Brown Album)", 1993, "Halcyon + On + On", "Halcyon + On + On", "Paul Hartnoll", "Пол Хартнолл"),
    ("The Orb", "The Orb", "ambient house", "эмбиент-хаус", "The Orb's Adventures Beyond the Ultraworld", "Adventures Beyond the Ultraworld", 1991, "Little Fluffy Clouds", "Little Fluffy Clouds", "Alex Paterson", "Алекс Патерсон"),
    ("Leftfield", "Leftfield", "progressive house", "прогрессив-хаус", "Leftism", "Leftism", 1995, "Afro Left", "Afro Left", "Neil Barnes", "Нил Барнс"),
    ("Underworld", "Underworld", "techno", "техно", "Dubnobasswithmyheadman", "Dubnobasswithmyheadman", 1994, "Born Slippy", "Born Slippy", "Karl Hyde", "Карл Хайд"),
    ("The Crystal Method", "The Crystal Method", "big beat", "биг-бит", "Vegas", "Vegas", 1997, "Keep Hope Alive", "Keep Hope Alive", "Ken Jordan", "Кен Джордан"),
    ("Basement Jaxx", "Basement Jaxx", "UK garage", "UK-гэраж", "Rooty", "Rooty", 2001, "Romeo", "Romeo", "Simon Ratcliffe", "Саймон Рэтклифф"),
    ("Crystal Castles", "Crystal Castles", "electronic", "электроника", "Crystal Castles", "Crystal Castles", 2008, "Crimewave", "Crimewave", "Alice Glass", "Алис Гласс"),
    ("LCD Soundsystem", "LCD Soundsystem", "dance-punk", "данс-панк", "Sound of Silver", "Sound of Silver", 2007, "All My Friends", "All My Friends", "James Murphy", "Джеймс Мёрфи"),
    ("Soulwax", "Soulwax", "electronic", "электроника", "Any Minute Now", "Any Minute Now", 2004, "E-Talking", "E-Talking", "David Dewaele", "Дэвид Деваль"),
    ("Boys Noize", "Boys Noize", "electro house", "эле��тро-хаус", "OI OI OI", "OI OI OI", 2007, "Oh!", "Oh!", "Alexander Ridha", "Александр Рида"),
    ("Paul Kalkbrenner", "Пауль Калькбреннер", "techno", "техно", "Berlin Calling", "Berlin Calling", 2008, "Sky and Sand", "Sky and Sand", "Paul Kalkbrenner", "Пауль Калькбреннер"),
    ("Ben Böhmer", "Бен Бёмер", "melodic techno", "мелодик-техно", "Breathing", "Breathing", 2019, "Father Ocean", "Father Ocean", "Ben Böhmer", "Бен Бёмер"),
    ("Tale of Us", "Tale of Us", "melodic techno", "мелодик-техно", "Endless", "Endless", 2017, "Monument", "Monument", "Carmine Conte", "Кармин Конте"),
    ("Solomun", "Solomun", "deep house", "дип-хаус", "Nobody Is Not Loved", "Nobody Is Not Loved", 2017, "Kackvogel", "Kackvogel", "Milan Menassé", "Милан Менассе"),
    ("Boris Brejcha", "Борис Брейча", "techno", "техно", "Space Diver", "Space Diver", 2018, "Never Look Back", "Never Look Back", "Boris Brejcha", "Борис Брейча"),
    ("Charlotte de Witte", "Шарлотта де Витт", "techno", "техно", "Return to Nowhere", "Return to Nowhere", 2020, "Liquid Slow", "Liquid Slow", "Charlotte de Witte", "Шарлотта де Витт"),
    ("Amelie Lens", "Амели Ленс", "techno", "техно", "As Ever", "As Ever", 2021, "Hypnotized", "Hypnotized", "Amelie Lens", "Амели Ленс"),
    ("Nina Kraviz", "Нина Кравиц", "techno", "техно", "Ghetto Kraviz", "Ghetto Kraviz", 2022, "Walking in the Night", "Walking in the Night", "Nina Kraviz", "Нина Кравиц"),
    ("Jeff Mills", "Джефф Миллс", "techno", "техно", "Waveform Transmission Vol. 1", "Waveform Transmission Vol. 1", 1992, "The Bells", "The Bells", "Jeff Mills", "Джефф Миллс"),
    ("Juan Atkins", "Хуан Аткинс", "techno", "техно", "Sonic Sunset", "Sonic Sunset", 1994, "Track Ten", "Track Ten", "Juan Atkins", "Хуан Аткинс"),
    ("Derrick May", "Деррик Мэй", "techno", "техно", "Innovator", "Innovator", 1997, "Strings of Life", "Strings of Life", "Derrick May", "Деррик Мэй"),
    ("Kevin Saunderson", "Кевин Сандерсон", "techno", "техно", "Techno City", "Techno City", 1998, "Big Fun", "Big Fun", "Kevin Saunderson", "Кевин Сандерсон"),
    ("Carl Cox", "Карл Кокс", "techno", "техно", "F.A.C.T.", "F.A.C.T.", 1995, "Dirty Bass", "Dirty Bass", "Carl Cox", "Карл Кокс"),
    ("Richie Hawtin", "Ричи Хоутин", "techno", "техно", "DE9 | Closer to the Edit", "DE9 | Closer to the Edit", 2001, "Spastik", "Spastik", "Richie Hawtin", "Ричи Хоутин"),
    ("Sasha", "Саша", "progressive house", "прогрессив-хаус", "Airdrawndagger", "Airdrawndagger", 2002, "Xpander", "Xpander", "Sasha", "Саша"),
    ("John Digweed", "Джон Дигвид", "progressive house", "прогрессив-хаус", "Bedrock", "Bedrock", 1999, "For What You Dream Of", "For What You Dream Of", "John Digweed", "Джон Дигвид"),
    ("Eric Prydz", "Эрик Придз", "progressive house", "прогрессив-хаус", "Opus", "Opus", 2016, "Call On Me", "Call On Me", "Eric Prydz", "Эрик Придз"),
    ("Above & Beyond", "Above & Beyond", "trance", "транс", "Tri-State", "Tri-State", 2006, "Sun & Moon", "Sun & Moon", "Jono Grant", "Джоно Грант"),
    ("Tiësto", "Tiësto", "trance", "транс", "Elements of Life", "Elements of Life", 2007, "Adagio for Strings", "Adagio for Strings", "Tiësto", "Tiеsto"),
    ("Armin van Buuren", "Армин ван Бюрен", "trance", "транс", "Imagine", "Imagine", 2008, "In and Out of Love", "In and Out of Love", "Armin van Buuren", "Армин ван Бюрен"),
    ("Paul van Dyk", "Пол ван Дайк", "trance", "транс", "Reflections", "Reflections", 2003, "For an Angel", "For an Angel", "Paul van Dyk", "Пол ван Дайк"),
    ("ATB", "ATB", "trance", "транс", "Movin' Melodies", "Movin' Melodies", 1999, "9 PM (Till I Come)", "9 PM (Till I Come)", "André Tanneberger", "Андре Таннебергер"),
    ("Robert Miles", "Роберт Майлз", "dream trance", "дрим-транс", "Dreamland", "Dreamland", 1996, "Children", "Children", "Roberto Concina", "Роберто Кончина"),
    ("Faithless", "Faithless", "trip-hop", "трип-хоп", "Reverence", "Reverence", 1996, "Insomnia", "Insomnia", "Maxi Jazz", "Макси Джазз"),
    ("Everything But The Girl", "Everything But The Girl", "trip-hop", "трип-хоп", "Walking Wounded", "Walking Wounded", 1996, "Missing", "Missing", "Tracey Thorn", "Трейси Торн"),
    ("Nils Frahm", "Нильс Фрам", "modern classical", "современная классика", "Spaces", "Spaces", 2013, "Says", "Says", "Nils Frahm", "Нильс Фрам"),
    ("Ólafur Arnalds", "Оулавюр Арнальдс", "modern classical", "современная классика", "Re:member", "Re:member", 2018, "Near Light", "Near Light", "Ólafur Arnalds", "Оулавюр Арнальдс"),
    ("Max Richter", "Макс Рихтер", "modern classical", "современная классика", "The Blue Notebooks", "The Blue Notebooks", 2004, "On the Nature of Daylight", "On the Nature of Daylight", "Max Richter", "Макс Рихтер"),
    ("Ludovico Einaudi", "Людовико Эйнауди", "modern classical", "современная классика", "Islands", "Islands", 2011, "Nuvole Bianche", "Nuvole Bianche", "Ludovico Einaudi", "Людовико Эйнауди"),
    ("Yann Tiersen", "Ян Тирсен", "modern classical", "современная классика", "Amélie", "Amélie", 2001, "Comptine d'un autre été", "Comptine d'un autre été", "Yann Tiersen", "Ян Тирсен"),
    ("Clannad", "Clannad", "new age", "нью-эйдж", "Macalla", "Macalla", 1985, "Harry's Game", "Harry's Game", "Moya Brennan", "Майя Бреннан"),
    ("Enya", "Эния", "new age", "нью-эйдж", "Watermark", "Watermark", 1988, "Orinoco Flow", "Orinoco Flow", "Enya", "Эния"),
    ("Mike Oldfield", "Майк Олдфилд", "progressive rock", "прогрессив-рок", "Tubular Bells", "Tubular Bells", 1973, "Tubular Bells", "Tubular Bells", "Mike Oldfield", "Майк Олдфилд"),
    ("Klaus Schulze", "Клаус Шульце", "krautrock", "краутрок", "Timewind", "Timewind", 1975, "Bayreuth Return", "Bayreuth Return", "Klaus Schulze", "Клаус Шульце"),
    ("Tangerine Dream", "Tangerine Dream", "krautrock", "краутрок", "Phaedra", "Phaedra", 1974, "Phaedra", "Phaedra", "Edgar Froese", "Эдгар Фрезе"),
    ("Popol Vuh", "Popol Vuh", "krautrock", "краутрок", "Agnus Dei", "Agnus Dei", 1973, "Agnus Dei", "Agnus Dei", "Florian Fricke", "Флориан Фрике"),
    ("Can", "Can", "krautrock", "краутрок", "Tago Mago", "Tago Mago", 1971, "Vitamin C", "Vitamin C", "Irmin Schmidt", "Ирмин Шмидт"),
    ("NEU!", "NEU!", "krautrock", "краутрок", "NEU! 75", "NEU! 75", 1975, "Hallogallo", "Hallogallo", "Michael Rother", "Михаэль Ротер"),
    ("Harmonia", "Harmonia", "krautrock", "краутрок", "Deluxe", "Deluxe", 1975, "Deluxe (Immer Wieder)", "Deluxe (Immer Wieder)", "Michael Rother", "Михаэль Ротер"),
    ("Cluster", "Cluster", "krautrock", "краутрок", "Cluster II", "Cluster II", 1972, "Cluster 1", "Cluster 1", "Dieter Moebius", "Дитер Мёбиус"),
    ("Sonic Youth", "Sonic Youth", "noise rock", "нойз-рок", "Daydream Nation", "Daydream Nation", 1988, "Teen Age Riot", "Teen Age Riot", "Kim Gordon", "Ким Гордон"),
    ("My Bloody Valentine", "My Bloody Valentine", "shoegaze", "шугейз", "Loveless", "Loveless", 1991, "Only Shallow", "Only Shallow", "Kevin Shields", "Кевин Шилдс"),
    ("Slowdive", "Slowdive", "shoegaze", "шугейз", "Souvlaki", "Souvlaki", 1993, "Alison", "Alison", "Neil Halstead", "Нил Халстед"),
    ("Ride", "Ride", "shoegaze", "шугейз", "Nowhere", "Nowhere", 1990, "Vapour Trail", "Vapour Trail", "Andy Bell", "Энди Белл"),
    ("Lush", "Lush", "shoegaze", "шугейз", "Split", "Split", 1994, "De-Luxe", "De-Luxe", "Miki Berenyi", "Мики Берени"),
    ("Cocteau Twins", "Cocteau Twins", "dream pop", "дрим-поп", "Heaven or Las Vegas", "Heaven or Las Vegas", 1990, "Cherry-Coloured Funk", "Cherry-Coloured Funk", "Elizabeth Fraser", "Элизабет Фрейзер"),
    ("The Cure", "The Cure", "post-punk", "пост-панк", "Disintegration", "Disintegration", 1989, "Lullaby", "Lullaby", "Robert Smith", "Роберт Смит"),
    ("Siouxsie and the Banshees", "Siouxsie and the Banshees", "post-punk", "пост-панк", "Juju", "Juju", 1981, "Spellbound", "Spellbound", "Siouxsie Sioux", "Сьюзи Сью"),
    ("Joy Division", "Joy Division", "post-punk", "пост-панк", "Unknown Pleasures", "Unknown Pleasures", 1979, "Love Will Tear Us Apart", "Love Will Tear Us Apart", "Ian Curtis", "Иан Кёртис"),
]

# ─── ДЖАЗ (100+ артистов) ───
JAZZ_ARTISTS = [
    ("Miles Davis", "Майлз Дэвис", "jazz", "джаз", "Kind of Blue", "Kind of Blue", 1959, "So What", "So What", "Miles Davis", "Майлз Дэвис"),
    ("John Coltrane", "Джон Колтрейн", "jazz", "джаз", "A Love Supreme", "A Love Supreme", 1965, "Giant Steps", "Giant Steps", "John Coltrane", "Джон Колтрейн"),
    ("Louis Armstrong", "Луи Армстронг", "jazz", "джаз", "What a Wonderful World", "What a Wonderful World", 1967, "What a Wonderful World", "What a Wonderful World", "Louis Armstrong", "Луи Армстронг"),
    ("Duke Ellington", "Дюк Эллингтон", "jazz", "джаз", "Ellington at Newport", "Ellington at Newport", 1956, "Take the A Train", "Take the A Train", "Duke Ellington", "Дюк Эллингтон"),
    ("Charlie Parker", "Чарли Паркер", "bebop", "бибоп", "Bird at the Jazz Gallery", "Bird at the Jazz Gallery", 1950, "Ornithology", "Ornithology", "Charlie Parker", "Чарли Паркер"),
    ("Dizzy Gillespie", "Диззи Гиллеспи", "bebop", "бибоп", "Afro-Cuban Jazz Moods", "Afro-Cuban Jazz Moods", 1975, "A Night in Tunisia", "A Night in Tunisia", "Dizzy Gillespie", "Диззи Гиллеспи"),
    ("Thelonious Monk", "Теллониус Монк", "bebop", "бибоп", "Brilliant Corners", "Brilliant Corners", 1957, "Round Midnight", "Round Midnight", "Thelonious Monk", "Теллониус Монк"),
    ("Bud Powell", "Бад Пауэлл", "bebop", "бибоп", "The Amazing Bud Powell", "The Amazing Bud Powell", 1950, "Tempus Fugit", "Tempus Fugit", "Bud Powell", "Бад Пауэлл"),
    ("Count Basie", "Каунт Бейси", "swing", "свинг", "The Atomic Mr. Basie", "The Atomic Mr. Basie", 1958, "One O'Clock Jump", "One O'Clock Jump", "Count Basie", "Каунт Бейси"),
    ("Benny Goodman", "Бенни Гудмен", "swing", "свинг", "Live at Carnegie Hall", "Live at Carnegie Hall", 1938, "Sing Sing Sing", "Sing Sing Sing", "Benny Goodman", "Бенни Гудмен"),
    ("Glenn Miller", "Гленн Миллер", "swing", "свинг", "In the Mood", "In the Mood", 1939, "In the Mood", "In the Mood", "Glenn Miller", "Гленн Миллер"),
    ("Artie Shaw", "Арти Шоу", "swing", "свинг", "Begin the Beguine", "Begin the Beguine", 1938, "Begin the Beguine", "Begin the Beguine", "Artie Shaw", "Арти Шоу"),
    ("Billie Holiday", "Билли Холидей", "vocal jazz", "вокальный джаз", "Lady in Satin", "Lady in Satin", 1958, "Strange Fruit", "Strange Fruit", "Billie Holiday", "Билли Холидей"),
    ("Ella Fitzgerald", "Элла Фицджеральд", "vocal jazz", "вокальный джаз", "Ella in Berlin", "Ella in Berlin", 1960, "Summertime", "Summertime", "Ella Fitzgerald", "Элла Фицджеральд"),
    ("Sarah Vaughan", "Сара Воан", "vocal jazz", "вокальный джаз", "Sarah Vaughan with Clifford Brown", "Sarah Vaughan with Clifford Brown", 1954, "Misty", "Misty", "Sarah Vaughan", "Сара Воан"),
    ("Nina Simone", "Нина Симон", "vocal jazz", "вокальный джаз", "I Put a Spell on You", "I Put a Spell on You", 1965, "Feeling Good", "Feeling Good", "Nina Simone", "Нина Симон"),
    ("Herbie Hancock", "Херби Хэнкок", "jazz fusion", "джаз-фьюжн", "Head Hunters", "Head Hunters", 1973, "Chameleon", "Chameleon", "Herbie Hancock", "Херби Хэнкок"),
    ("Chick Corea", "Чик Кориа", "jazz fusion", "джаз-фьюжн", "Spain", "Spain", 1972, "Spain", "Spain", "Chick Corea", "Чик Кориа"),
    ("Weather Report", "Weather Report", "jazz fusion", "джаз-фьюжн", "Heavy Weather", "Heavy Weather", 1977, "Birdland", "Birdland", "Joe Zawinul", "Джо Завинул"),
    ("Return to Forever", "Return to Forever", "jazz fusion", "джаз-фьюжн", "Romantic Warrior", "Romantic Warrior", 1976, "Medieval Overture", "Medieval Overture", "Stanley Clarke", "Стэнли Кларк"),
    ("Pat Metheny", "Пэт Мэтини", "jazz fusion", "джаз-фьюжн", "Still Life (Talking)", "Still Life (Talking)", 1987, "Last Train Home", "Last Train Home", "Pat Metheny", "Пэт Мэтини"),
    ("John McLaughlin", "Джон Маклафлин", "jazz fusion", "джаз-фьюжн", "Birds of Fire", "Birds of Fire", 1973, "Birds of Fire", "Birds of Fire", "John McLaughlin", "Джон Маклафлин"),
    ("Wayne Shorter", "Уэйн Шортер", "jazz", "джаз", "Speak No Evil", "Speak No Evil", 1966, "Footprints", "Footprints", "Wayne Shorter", "Уэйн Шортер"),
    ("Art Blakey", "Арт Блэйки", "hard bop", "хард-боп", "Moanin'", "Moanin'", 1959, "Moanin'", "Moanin'", "Art Blakey", "Арт Блэйки"),
    ("Horace Silver", "Гораций Силвер", "hard bop", "хард-боп", "Song for My Father", "Song for My Father", 1965, "Song for My Father", "Song for My Father", "Horace Silver", "Гораций Силвер"),
    ("Lee Morgan", "Ли Морган", "hard bop", "хард-боп", "The Sidewinder", "The Sidewinder", 1964, "The Sidewinder", "The Sidewinder", "Lee Morgan", "Ли Морган"),
    ("Freddie Hubbard", "Фредди Хаббард", "hard bop", "хард-боп", "Red Clay", "Red Clay", 1970, "Red Clay", "Red Clay", "Freddie Hubbard", "Фредди Хаббард"),
    ("Clifford Brown", "Клиффорд Браун", "hard bop", "хард-боп", "Study in Brown", "Study in Brown", 1955, "Joy Spring", "Joy Spring", "Clifford Brown", "Клиффорд Браун"),
    ("Sonny Rollins", "Сонни Роллинз", "hard bop", "хард-боп", "Saxophone Colossus", "Saxophone Colossus", 1956, "St. Thomas", "St. Thomas", "Sonny Rollins", "Сонни Роллинз"),
    ("Dexter Gordon", "Декстер Гордон", "hard bop", "хард-боп", "Go!", "Go!", 1962, "Cheese Cake", "Cheese Cake", "Dexter Gordon", "Декстер Гордон"),
    ("Coleman Hawkins", "Коулмен Хокинс", "swing", "свинг", "Body and Soul", "Body and Soul", 1939, "Body and Soul", "Body and Soul", "Coleman Hawkins", "Коулмен Хокинс"),
    ("Lester Young", "Лестер Янг", "swing", "свинг", "The President Plays", "The President Plays", 1946, "Lester Leaps In", "Lester Leaps In", "Lester Young", "Лестер Янг"),
    ("Charles Mingus", "Чарльз Мингус", "post-bop", "пост-боп", "Ah Um", "Ah Um", 1959, "Goodbye Pork Pie Hat", "Goodbye Pork Pie Hat", "Charles Mingus", "Чарльз Мингус"),
    ("Dave Brubeck", "Дэйв Брубек", "cool jazz", "кул-джаз", "Time Out", "Time Out", 1959, "Take Five", "Take Five", "Dave Brubeck", "Дэйв Брубек"),
    ("Chet Baker", "Чет Бейкер", "cool jazz", "кул-джаз", "Chet Baker Sings", "Chet Baker Sings", 1954, "My Funny Valentine", "My Funny Valentine", "Chet Baker", "Чет Бейкер"),
    ("Stan Getz", "Стэн Гетц", "bossa nova", "босса-нова", "Getz/Gilberto", "Getz/Gilberto", 1964, "The Girl from Ipanema", "The Girl from Ipanema", "Stan Getz", "Стэн Гетц"),
    ("João Gilberto", "Жуан Жилберту", "bossa nova", "босса-нова", "Chega de Saudade", "Chega de Saudade", 1959, "Desafinado", "Desafinado", "João Gilberto", "Жуан Жилберту"),
    ("Antônio Carlos Jobim", "Антониу Карлос Жобин", "bossa nova", "босса-нова", "Wave", "Wave", 1967, "The Girl from Ipanema", "The Girl from Ipanema", "Antônio Carlos Jobim", "Антониу Карлос Жобин"),
    ("Astrud Gilberto", "Аструд Жилберту", "bossa nova", "босса-нова", "The Astrud Gilberto Album", "The Astrud Gilberto Album", 1965, "Água de Beber", "Água de Beber", "Astrud Gilberto", "Аструд Жилберту"),
    ("Gato Barbieri", "Гато Барбьери", "Latin jazz", "латинджаз", "Last Tango in Paris", "Last Tango in Paris", 1972, "Last Tango in Paris", "Last Tango in Paris", "Gato Barbieri", "Гато Барбьери"),
    ("Paco de Lucía", "Пако де Лусия", "Latin jazz", "латинджаз", "Entre Dos Aguas", "Entre Dos Aguas", 1973, "Entre Dos Aguas", "Entre Dos Aguas", "Paco de Lucía", "Пако де Лусия"),
    ("George Benson", "Джордж Бенсон", "jazz fusion", "джаз-фьюжн", "Breezin'", "Breezin'", 1976, "Breezin'", "Breezin'", "George Benson", "Джордж Бенсон"),
    ("Al Di Meola", "Аль Ди Меола", "jazz fusion", "джаз-фьюжн", "Elegant Gypsy", "Elegant Gypsy", 1977, "Race with Devil on Spanish Highway", "Race with Devil on Spanish Highway", "Al Di Meola", "Аль Ди Меола"),
    ("Bill Evans", "Билл Эванс", "cool jazz", "кул-джаз", "Sunday at the Village Vanguard", "Sunday at the Village Vanguard", 1961, "Waltz for Debby", "Waltz for Debby", "Bill Evans", "Билл Эванс"),
    ("Wynton Kelly", "Уинтон Келли", "hard bop", "хард-боп", "Kelly Blue", "Kelly Blue", 1959, "Kelly Blue", "Kelly Blue", "Wynton Kelly", "Уинтон Келли"),
    ("McCoy Tyner", "Маккой Тайнер", "post-bop", "пост-боп", "The Real McCoy", "The Real McCoy", 1967, "Passion Dance", "Passion Dance", "McCoy Tyner", "Маккой Тайнер"),
    ("Sun Ra", "Сан Ра", "avant-garde jazz", "авангардный джаз", "Space Is the Place", "Space Is the Place", 1973, "Space Is the Place", "Space Is the Place", "Sun Ra", "Сан Ра"),
    ("Ornette Coleman", "Орнетт Коулман", "free jazz", "фри-джаз", "The Shape of Jazz to Come", "The Shape of Jazz to Come", 1959, "Lonely Woman", "Lonely Woman", "Ornette Coleman", "Орнетт Коулман"),
    ("Cecil Taylor", "Сесил Тейлор", "free jazz", "фри-джаз", "Unit Structures", "Unit Structures", 1966, "Unit Structures", "Unit Structures", "Cecil Taylor", "Сесил Тейлор"),
    ("Albert Ayler", "Альберт Эйлер", "free jazz", "фри-джаз", "Spiritual Unity", "Spiritual Unity", 1965, "Ghosts", "Ghosts", "Albert Ayler", "Альберт Эйлер"),
    ("Pharoah Sanders", "Фараон Сандерс", "free jazz", "фри-джаз", "Karma", "Karma", 1969, "The Creator Has a Master Plan", "The Creator Has a Master Plan", "Pharoah Sanders", "Фараон Сандерс"),
    ("Eric Dolphy", "Эрик Долфи", "free jazz", "фри-джаз", "Out to Lunch!", "Out to Lunch!", 1964, "Out to Lunch", "Out to Lunch", "Eric Dolphy", "Эрик Долфи"),
    ("Tony Williams", "Тони Уильямс", "jazz fusion", "джаз-фьюжн", "Emergency!", "Emergency!", 1969, "Emergency", "Emergency", "Tony Williams", "Тони Уильямс"),
    ("Jack DeJohnette", "Джек ДеДжонетт", "jazz", "джаз", "Special Edition", "Special Edition", 1980, "Festival", "Festival", "Jack DeJohnette", "Джек ДеДжонетт"),
    ("Kenny Garrett", "Кенни Гарретт", "post-bop", "пост-боп", "Beyond the Wall", "Beyond the Wall", 2006, "Sing a Song of Song", "Sing a Song of Song", "Kenny Garrett", "Кенни Гарретт"),
    ("Robert Glasper", "Роберт Гласпер", "jazz hip-hop", "джаз-хип-хоп", "Black Radio", "Black Radio", 2012, "Afro Blue", "Afro Blue", "Robert Glasper", "Роберт Гласпер"),
    ("Kamasi Washington", "Камаси Вашингтон", "jazz hip-hop", "джаз-хип-хоп", "The Epic", "The Epic", 2015, "Truth", "Truth", "Kamasi Washington", "Камаси Вашингтон"),
    ("Esperanza Spalding", "Эсперанса Сполдинг", "jazz", "джаз", "12 Little Spells", "12 Little Spells", 2019, "I Know You Know", "I Know You Know", "Esperanza Spalding", "Эсперанса Сполдинг"),
    ("Diana Krall", "Дайана Кролл", "vocal jazz", "вокальный джаз", "The Look of Love", "The Look of Love", 2001, "The Look of Love", "The Look of Love", "Diana Krall", "Дайана Кролл"),
    ("Norah Jones", "Нора Джонс", "vocal jazz", "вокальный джаз", "Come Away with Me", "Come Away with Me", 2002, "Don't Know Why", "Don't Know Why", "Norah Jones", "Нора Джонс"),
    ("Melody Gardot", "Мелоди Гардо", "vocal jazz", "вокальный джаз", "Worrisome Heart", "Worrisome Heart", 2008, "Who Will Comfort Me", "Who Will Comfort Me", "Melody Gardot", "Мелоди Гардо"),
    ("Madeleine Peyroux", "Мадлен Пейру", "vocal jazz", "вокальный джаз", "Dreamland", "Dreamland", 1996, "Dreamland", "Dreamland", "Madeleine Peyroux", "Мадлен Пейру"),
    ("Stacey Kent", "Стейси Кент", "vocal jazz", "вокальный джаз", "Breakfast on the Morning Tram", "Breakfast on the Morning Tram", 2007, "The Ice Hotel", "The Ice Hotel", "Stacey Kent", "Стейси Кент"),
    ("Branford Marsalis", "Брэнфорд Марсалис", "post-bop", "пост-боп", "Requiem", "Requiem", 1999, "Requiem", "Requiem", "Branford Marsalis", "Брэнфорд Марсалис"),
    ("Wynton Marsalis", "Уинтон Марсалис", "post-bop", "пост-боп", "Standard Time Vol. 1", "Standard Time Vol. 1", 1987, "Autumn Leaves", "Autumn Leaves", "Wynton Marsalis", "Уинтон Марсалис"),
    ("Chris Potter", "Крис Поттер", "post-bop", "пост-боп", "The Sirens", "The Sirens", 2013, "The Sirens", "The Sirens", "Chris Potter", "Крис Поттер"),
    ("Joshua Redman", "Джошуа Редман", "post-bop", "пост-боп", "Freedom in the Groove", "Freedom in the Groove", 1996, "Sweet Nothings", "Sweet Nothings", "Joshua Redman", "Джошуа Редман"),
    ("Christian McBride", "Кристиан Макбрайд", "post-bop", "пост-боп", "The Movement Revisited", "The Movement Revisited", 2012, "The Movement", "The Movement", "Christian McBride", "Кристиан Макбрайд"),
    ("Brad Mehldau", "Брэд Мелдау", "post-bop", "пост-боп", "The Art of the Trio Vol. 1", "The Art of the Trio Vol. 1", 1997, "Exit Music (For a Film)", "Exit Music (For a Film)", "Brad Mehldau", "Брэд Мелдау"),
    ("Esbjörn Svensson Trio", "Эсбьёрн Свенссон Трио", "post-bop", "пост-боп", "Tuesday Wonderland", "Tuesday Wonderland", 2006, "Seven Days of Falling", "Seven Days of Falling", "Esbjörn Svensson", "Эсбьёрн Свенссон"),
    ("Jan Garbarek", "Ян Гарбарек", "Scandinavian jazz", "скандинавский джаз", "Officium", "Officium", 1994, "Parce Mihi Domine", "Parce Mihi Domine", "Jan Garbarek", "Ян Гарбарек"),
    ("Ketil Bjørnstad", "Кетиль Бьёрнстад", "Scandinavian jazz", "скандинавский джаз", "The Sea II", "The Sea II", 1998, "The Sea", "The Sea", "Ketil Bjørnstad", "Кетиль Бьёрнстад"),
    ("Nils Petter Molvær", "Нильс Петтер Молвер", "Scandinavian jazz", "скандинавский джаз", "Khmer", "Khmer", 1998, "Khmer", "Khmer", "Nils Petter Molvær", "Нильс Петтер Молвер"),
    ("Terje Rypdal", "Терье Рипдал", "Scandinavian jazz", "скандинавский джаз", "Lux Aeterna", "Lux Aeterna", 2012, "Lux Aeterna", "Lux Aeterna", "Terje Rypdal", "Терье Рипдал"),
    ("Arild Andersen", "Арильд Андерсен", "Scandinavian jazz", "скандинавский джаз", "Electra", "Electra", 2015, "Electra", "Electra", "Arild Andersen", "Арильд Андерсен"),
    ("Bugge Wesseltoft", "Бугге Весселтофт", "Scandinavian jazz", "скандинавский джаз", "Moving", "Moving", 2001, "Moving", "Moving", "Bugge Wesseltoft", "Бугге Весселтофт"),
    ("Lester Bowie", "Лестер Боуи", "avant-garde jazz", "авангардный джаз", "The Great Pretender", "The Great Pretender", 1981, "The Great Pretender", "The Great Pretender", "Lester Bowie", "Лестер Боуи"),
    ("Ronald Shannon Jackson", "Рональд Шеннон Джексон", "free funk", "фри-фанк", "Eye on You", "Eye on You", 1980, "Eye on You", "Eye on You", "Ronald Shannon Jackson", "Рональд Шеннон Джексон"),
    ("John Zorn", "Джон Зорн", "avant-garde jazz", "авангардный джаз", "Naked City", "Naked City", 1989, "Naked City", "Naked City", "John Zorn", "Джон Зорн"),
    ("Medeski Martin & Wood", "Medeski Martin & Wood", "jazz funk", "джаз-фанк", "A Go Go", "A Go Go", 1998, "Hey Joe", "Hey Joe", "John Medeski", "Джон Медески"),
    ("The Bad Plus", "The Bad Plus", "post-bop", "пост-боп", "These Are the Vistas", "These Are the Vistas", 2003, "Smells Like Teen Spirit", "Smells Like Teen Spirit", "Reid Anderson", "Рид Андерсон"),
    ("GoGo Penguin", "GoGo Penguin", "nu jazz", "ну-джаз", "v2.0", "v2.0", 2014, "Bardo", "Bardo", "Chris Illingworth", "Крис Иллингворт"),
    ("Anouar Brahem", "Ануар Брахем", "world jazz", "мировой джаз", "The Astounding Eyes of Rita", "The Astounding Eyes of Rita", 2009, "The Astounding Eyes of Rita", "The Astounding Eyes of Rita", "Anouar Brahem", "Ануар Брахем"),
    ("Rabih Abou-Khalil", "Рабих Абу-Халиль", "world jazz", "мировой джаз", "Blue Camel", "Blue Camel", 1993, "Blue Camel", "Blue Camel", "Rabih Abou-Khalil", "Рабих Абу-Халиль"),
    ("Tigran Hamasyan", "Тигран Амасян", "world jazz", "мировой джаз", "Mockroot", "Mockroot", 2015, "The Grid", "The Grid", "Tigran Hamasyan", "Тигран Амасян"),
    ("Avishai Cohen", "Авишай Коэн", "world jazz", "мировой джаз", "At Home", "At Home", 2005, "Chutzpan", "Chutzpan", "Avishai Cohen", "Авишай Коэн"),
    ("Hiromi Uehara", "Хироми Уэхара", "jazz fusion", "джаз-фьюжн", "Voice", "Voice", 2011, "Voice", "Voice", "Hiromi Uehara", "Хироми Уэхара"),
    ("Makoto Ozone", "Макото Одзонэ", "jazz", "джаз", "My One and Only Love", "My One and Only Love", 1998, "My One and Only Love", "My One and Only Love", "Makoto Ozone", "Макото Одзонэ"),
]

# ─── ПОП (100+ артистов) ───
POP_ARTISTS = [
    ("Michael Jackson", "Майкл Джексон", "pop", "поп", "Thriller", "Thriller", 1982, "Billie Jean", "Billie Jean", "vocals", "вокал", "Michael Jackson", "Майкл Джексон"),
    ("Madonna", "Мадонна", "pop", "поп", "Like a Prayer", "Like a Prayer", 1989, "Like a Virgin", "Like a Virgin", "vocals", "вокал", "Madonna", "Мадонна"),
    ("Prince", "Принс", "pop", "поп", "Purple Rain", "Purple Rain", 1984, "Purple Rain", "Purple Rain", "guitar", "гитара", "Prince", "Принс"),
    ("Whitney Houston", "Уитни Хьюстон", "pop", "поп", "The Bodyguard", "The Bodyguard", 1992, "I Will Always Love You", "I Will Always Love You", "vocals", "вокал", "Whitney Houston", "Уитни Хьюстон"),
    ("Celine Dion", "Селин Дион", "pop", "поп", "Falling into You", "Falling into You", 1996, "My Heart Will Go On", "My Heart Will Go On", "vocals", "вокал", "Celine Dion", "Селин Дион"),
    ("Mariah Carey", "Мэрайя Кэри", "pop", "поп", "Daydream", "Daydream", 1995, "All I Want for Christmas Is You", "All I Want for Christmas Is You", "vocals", "вокал", "Mariah Carey", "Мэрайя Кэри"),
    ("Britney Spears", "Бритни Спирс", "pop", "поп", "...Baby One More Time", "...Baby One More Time", 1999, "...Baby One More Time", "...Baby One More Time", "vocals", "вокал", "Britney Spears", "Бритни Спирс"),
    ("Taylor Swift", "Тейлор Свифт", "pop", "поп", "1989", "1989", 2014, "Shake It Off", "Shake It Off", "guitar", "гитара", "Taylor Swift", "Тейлор Свифт"),
    ("Katy Perry", "Кэти Перри", "pop", "поп", "Teenage Dream", "Teenage Dream", 2010, "Roar", "Roar", "vocals", "вокал", "Katy Perry", "Кэти Перри"),
    ("Lady Gaga", "Леди Гага", "pop", "поп", "The Fame", "The Fame", 2008, "Bad Romance", "Bad Romance", "vocals", "вокал", "Lady Gaga", "Леди Гага"),
    ("Rihanna", "Рианна", "pop", "поп", "Good Girl Gone Bad", "Good Girl Gone Bad", 2007, "Umbrella", "Umbrella", "vocals", "вокал", "Rihanna", "Рианна"),
    ("Beyonce", "Бейонсе", "pop", "поп", "Lemonade", "Lemonade", 2016, "Single Ladies (Put a Ring on It)", "Single Ladies", "vocals", "вокал", "Beyonce", "Бейонсе"),
    ("Adele", "Адель", "pop", "поп", "21", "21", 2011, "Someone Like You", "Someone Like You", "vocals", "вокал", "Adele", "Адель"),
    ("Elton John", "Элтон Джон", "pop", "поп", "Goodbye Yellow Brick Road", "Goodbye Yellow Brick Road", 1973, "Your Song", "Your Song", "piano", "пианино", "Elton John", "Элтон Джон"),
    ("Freddie Mercury", "Фредди Меркьюри", "pop", "поп", "A Night at the Opera", "A Night at the Opera", 1975, "Bohemian Rhapsody", "Bohemian Rhapsody", "vocals", "вокал", "Freddie Mercury", "Фредди Меркьюри"),
    ("David Bowie", "Дэвид Боуи", "pop", "поп", "The Rise and Fall of Ziggy Stardust", "Ziggy Stardust", 1972, "Space Oddity", "Space Oddity", "vocals", "вокал", "David Bowie", "Дэвид Боуи"),
    ("George Michael", "Джордж Майкл", "pop", "поп", "Faith", "Faith", 1987, "Careless Whisper", "Careless Whisper", "vocals", "вокал", "George Michael", "Джордж Майкл"),
    ("Stevie Wonder", "Стиви Уандер", "pop", "поп", "Songs in the Key of Life", "Songs in the Key of Life", 1976, "Superstition", "Superstition", "piano", "пианино", "Stevie Wonder", "Стиви Уандер"),
    ("Phil Collins", "Фил Коллинз", "pop", "поп", "No Jacket Required", "No Jacket Required", 1985, "In the Air Tonight", "In the Air Tonight", "drums", "барабаны", "Phil Collins", "Фил Коллинз"),
    ("Peter Gabriel", "Питер Гэбриел", "pop", "поп", "So", "So", 1986, "Sledgehammer", "Sledgehammer", "vocals", "вокал", "Peter Gabriel", "Питер Гэбриел"),
    ("Sting", "Стинг", "pop", "поп", "Ten Summoner's Tales", "Ten Summoner's Tales", 1993, "Fields of Gold", "Fields of Gold", "vocals", "вокал", "Sting", "Стинг"),
    ("Paul McCartney", "Пол Маккартни", "pop", "поп", "Band on the Run", "Band on the Run", 1973, "Hey Jude", "Hey Jude", "bass", "бас-гитара", "Paul McCartney", "Пол Маккартни"),
    ("John Lennon", "Джон Леннон", "pop", "поп", "Imagine", "Imagine", 1971, "Imagine", "Imagine", "guitar", "гитара", "John Lennon", "Джон Леннон"),
    ("George Harrison", "Джордж Харрисон", "pop", "поп", "All Things Must Pass", "All Things Must Pass", 1970, "My Sweet Lord", "My Sweet Lord", "guitar", "гитара", "George Harrison", "Джордж Харрисон"),
    ("Ringo Starr", "Ринго Старр", "pop", "поп", "Ringo", "Ringo", 1973, "Photograph", "Photograph", "drums", "барабаны", "Ringo Starr", "Ринго Старр"),
    ("Bob Dylan", "Боб Дилан", "pop", "поп", "Highway 61 Revisited", "Highway 61 Revisited", 1965, "Like a Rolling Stone", "Like a Rolling Stone", "guitar", "гитара", "Bob Dylan", "Боб Дилан"),
    ("Bruce Springsteen", "Брюс Спрингстин", "pop", "поп", "Born in the U.S.A.", "Born in the U.S.A.", 1984, "Born to Run", "Born to Run", "guitar", "гитара", "Bruce Springsteen", "Брюс Спрингстин"),
    ("Billy Joel", "Билли Джоэл", "pop", "поп", "52nd Street", "52nd Street", 1978, "Piano Man", "Piano Man", "piano", "пианино", "Billy Joel", "Билли Джоэл"),
    ("Simon & Garfunkel", "Simon & Garfunkel", "pop", "поп", "Bridge Over Troubled Water", "Bridge Over Troubled Water", 1970, "The Sound of Silence", "The Sound of Silence", "vocals", "вокал", "Paul Simon", "Пол Саймон"),
    ("Carole King", "Кэрол Кинг", "pop", "поп", "Tapestry", "Tapestry", 1971, "You've Got a Friend", "You've Got a Friend", "piano", "пианино", "Carole King", "Кэрол Кинг"),
    ("James Taylor", "Джеймс Тейлор", "pop", "поп", "Sweet Baby James", "Sweet Baby James", 1970, "Fire and Rain", "Fire and Rain", "guitar", "гитара", "James Taylor", "Джеймс Тейлор"),
    ("Don McLean", "Дон Маклин", "pop", "поп", "American Pie", "American Pie", 1971, "American Pie", "American Pie", "guitar", "гитара", "Don McLean", "Дон Маклин"),
    ("ABBA", "ABBA", "pop", "поп", "Arrival", "Arrival", 1976, "Dancing Queen", "Dancing Queen", "vocals", "вокал", "Anni-Frid Lyngstad", "Анни-Фрид Лингстад"),
    ("Bee Gees", "Bee Gees", "pop", "поп", "Saturday Night Fever", "Saturday Night Fever", 1977, "Stayin' Alive", "Stayin' Alive", "vocals", "вокал", "Barry Gibb", "Барри Гибб"),
    ("The Beatles", "The Beatles", "pop", "поп", "Sgt. Pepper's Lonely Hearts Club Band", "Sgt. Pepper's", 1967, "Hey Jude", "Hey Jude", "guitar", "гитара", "Paul McCartney", "Пол Маккартни"),
    ("The Rolling Stones", "The Rolling Stones", "pop", "поп", "Exile on Main St.", "Exile on Main St.", 1972, "(I Can't Get No) Satisfaction", "Satisfaction", "guitar", "гитара", "Mick Jagger", "Мик Джаггер"),
    ("The Beach Boys", "The Beach Boys", "pop", "поп", "Pet Sounds", "Pet Sounds", 1966, "Good Vibrations", "Good Vibrations", "vocals", "вокал", "Brian Wilson", "Брайан Уилсон"),
    ("The Eagles", "Eagles", "pop", "поп", "Hotel California", "Hotel California", 1976, "Hotel California", "Hotel California", "guitar", "гитара", "Don Henley", "Дон Хенли"),
    ("Fleetwood Mac", "Fleetwood Mac", "pop", "поп", "Rumours", "Rumours", 1977, "Dreams", "Dreams", "vocals", "вокал", "Stevie Nicks", "Стиви Никс"),
    ("Queen", "Queen", "pop", "поп", "A Night at the Opera", "A Night at the Opera", 1975, "Bohemian Rhapsody", "Bohemian Rhapsody", "vocals", "вокал", "Freddie Mercury", "Фредди Меркьюри"),
    ("U2", "U2", "pop", "поп", "The Joshua Tree", "The Joshua Tree", 1987, "With or Without You", "With or Without You", "vocals", "вокал", "Bono", "Боно"),
    ("Coldplay", "Coldplay", "pop", "поп", "A Rush of Blood to the Head", "A Rush of Blood to the Head", 2002, "Yellow", "Yellow", "vocals", "вокал", "Chris Martin", "Крис Мартин"),
    ("Radiohead", "Radiohead", "pop", "поп", "OK Computer", "OK Computer", 1997, "Creep", "Creep", "vocals", "вокал", "Thom Yorke", "Том Йорк"),
    ("Pink Floyd", "Pink Floyd", "pop", "поп", "The Dark Side of the Moon", "The Dark Side of the Moon", 1973, "Comfortably Numb", "Comfortably Numb", "guitar", "гитара", "David Gilmour", "Дэвид Гилмор"),
    ("Dire Straits", "Dire Straits", "pop", "поп", "Brothers in Arms", "Brothers in Arms", 1985, "Sultans of Swing", "Sultans of Swing", "guitar", "гитара", "Mark Knopfler", "Марк Нопфлер"),
    ("Eurythmics", "Eurythmics", "pop", "поп", "Sweet Dreams (Are Made of This)", "Sweet Dreams", 1983, "Sweet Dreams (Are Made of This)", "Sweet Dreams", "vocals", "вокал", "Annie Lennox", "Энни Леннокс"),
    ("Cyndi Lauper", "Синди Лаупер", "pop", "поп", "She's So Unusual", "She's So Unusual", 1983, "Time After Time", "Time After Time", "vocals", "вокал", "Cyndi Lauper", "Синди Лаупер"),
    ("Tina Turner", "Тина Тёрнер", "pop", "поп", "Private Dancer", "Private Dancer", 1984, "What's Love Got to Do with It", "What's Love Got to Do with It", "vocals", "вокал", "Tina Turner", "Тина Тёрнер"),
    ("Cher", "Шер", "pop", "поп", "Believe", "Believe", 1998, "Believe", "Believe", "vocals", "вокал", "Cher", "Шер"),
    ("Shakira", "Шакира", "pop", "поп", "Laundry Service", "Laundry Service", 2001, "Whenever, Wherever", "Whenever, Wherever", "vocals", "вокал", "Shakira", "Шакира"),
    ("Ricky Martin", "Рики Мартин", "pop", "поп", "Livin' la Vida Loca", "Livin' la Vida Loca", 1999, "Livin' la Vida Loca", "Livin' la Vida Loca", "vocals", "вокал", "Ricky Martin", "Рики Мартин"),
    ("Enrique Iglesias", "Энрике Иглесиас", "pop", "поп", "Escape", "Escape", 2001, "Hero", "Hero", "vocals", "вокал", "Enrique Iglesias", "Энрике Иглесиас"),
    ("Justin Timberlake", "Джастин Тимберлейк", "pop", "поп", "FutureSex/LoveSounds", "FutureSex/LoveSounds", 2006, "Cry Me a River", "Cry Me a River", "vocals", "вокал", "Justin Timberlake", "Джастин Тимберлейк"),
    ("Bruno Mars", "Бруно Марс", "pop", "поп", "24K Magic", "24K Magic", 2016, "Uptown Funk", "Uptown Funk", "vocals", "вокал", "Bruno Mars", "Бруно Марс"),
    ("Ed Sheeran", "Эд Ширан", "pop", "поп", "Divide", "Divide", 2017, "Shape of You", "Shape of You", "guitar", "гитара", "Ed Sheeran", "Эд Ширан"),
    ("Sam Smith", "Сэм Смит", "pop", "поп", "In the Lonely Hour", "In the Lonely Hour", 2014, "Stay With Me", "Stay With Me", "vocals", "вокал", "Sam Smith", "Сэм Смит"),
    ("Dua Lipa", "Дуа Липа", "pop", "поп", "Future Nostalgia", "Future Nostalgia", 2020, "Don't Start Now", "Don't Start Now", "vocals", "вокал", "Dua Lipa", "Дуа Липа"),
    ("Billie Eilish", "Билли Айлиш", "pop", "поп", "When We All Fall Asleep, Where Do We Go?", "When We All Fall Asleep", 2019, "Bad Guy", "Bad Guy", "vocals", "вокал", "Billie Eilish", "Билли Айлиш"),
    ("Ariana Grande", "Ариана Гранде", "pop", "поп", "Thank U, Next", "Thank U, Next", 2019, "7 Rings", "7 Rings", "vocals", "вокал", "Ariana Grande", "Ариана Гранде"),
    ("Harry Styles", "Гарри Стайлз", "pop", "поп", "Harry's House", "Harry's House", 2022, "Watermelon Sugar", "Watermelon Sugar", "vocals", "вокал", "Harry Styles", "Гарри Стайлз"),
    ("Olivia Rodrigo", "Оливия Родриго", "pop", "поп", "Sour", "Sour", 2021, "Drivers License", "Drivers License", "vocals", "вокал", "Olivia Rodrigo", "Оливия Родриго"),
    ("Lana Del Rey", "Лана Дель Рей", "pop", "поп", "Born to Die", "Born to Die", 2012, "Video Games", "Video Games", "vocals", "вокал", "Lana Del Rey", "Лана Дель Рей"),
    ("Amy Winehouse", "Эми Уайнхаус", "pop", "поп", "Back to Black", "Back to Black", 2006, "Rehab", "Rehab", "vocals", "вокал", "Amy Winehouse", "Эми Уайнхаус"),
    ("Duffy", "Даффи", "pop", "поп", "Rockferry", "Rockferry", 2008, "Mercy", "Mercy", "vocals", "вокал", "Duffy", "Даффи"),
    ("Alicia Keys", "Алиша Киз", "pop", "поп", "The Diary of Alicia Keys", "The Diary of Alicia Keys", 2003, "Fallin'", "Fallin'", "piano", "пианино", "Alicia Keys", "Алиша Киз"),
    ("Norah Jones", "Нора Джонс", "pop", "поп", "Come Away with Me", "Come Away with Me", 2002, "Don't Know Why", "Don't Know Why", "piano", "пианино", "Norah Jones", "Нора Джонс"),
    ("Sade", "Sade", "pop", "поп", "Diamond Life", "Diamond Life", 1984, "Smooth Operator", "Smooth Operator", "vocals", "вокал", "Sade Adu", "Шаде Аду"),
    ("Annie Lennox", "Энни Леннокс", "pop", "поп", "Diva", "Diva", 1992, "Walking on Broken Glass", "Walking on Broken Glass", "vocals", "вокал", "Annie Lennox", "Энни Леннокс"),
    ("Kate Bush", "Кейт Буш", "pop", "поп", "Hounds of Love", "Hounds of Love", 1985, "Running Up That Hill", "Running Up That Hill", "vocals", "вокал", "Kate Bush", "Кейт Буш"),
    ("Bjork", "Бьорк", "pop", "поп", "Homogenic", "Homogenic", 1997, "Army of Me", "Army of Me", "vocals", "вокал", "Bjork", "Бьорк"),
    ("Tori Amos", "Тори Амос", "pop", "поп", "Little Earthquakes", "Little Earthquakes", 1992, "Cornflake Girl", "Cornflake Girl", "piano", "пианино", "Tori Amos", "Тори Амос"),
    ("Alanis Morissette", "Аланис Мориссетт", "pop", "поп", "Jagged Little Pill", "Jagged Little Pill", 1995, "You Oughta Know", "You Oughta Know", "guitar", "гитара", "Alanis Morissette", "Аланис Мориссетт"),
    ("Sinead O'Connor", "Шинейд О'Коннор", "pop", "поп", "I Do Not Want What I Haven't Got", "I Do Not Want What I Haven't Got", 1990, "Nothing Compares 2 U", "Nothing Compares 2 U", "vocals", "вокал", "Sinead O'Connor", "Шинейд О'Коннор"),
    ("Moby", "Моби", "pop", "поп", "Play", "Play", 1999, "Porcelain", "Porcelain", "guitar", "гитара", "Moby", "Моби"),
    ("Dido", "Дайдо", "pop", "поп", "No Angel", "No Angel", 1999, "Thank You", "Thank You", "vocals", "вокал", "Dido", "Дайдо"),
    ("Robbie Williams", "Робби Уильямс", "pop", "поп", "Escapology", "Escapology", 2002, "Angels", "Angels", "vocals", "вокал", "Robbie Williams", "Робби Уильямс"),
    ("Kylie Minogue", "Кайли Миноуг", "pop", "поп", "Fever", "Fever", 2001, "Can't Get You Out of My Head", "Can't Get You Out of My Head", "vocals", "вокал", "Kylie Minogue", "Кайли Миноуг"),
    ("Pet Shop Boys", "Pet Shop Boys", "pop", "поп", "Actually", "Actually", 1987, "West End Girls", "West End Girls", "synthesizer", "синтезатор", "Neil Tennant", "Нил Теннант"),
    ("Depeche Mode", "Depeche Mode", "pop", "поп", "Violator", "Violator", 1990, "Enjoy the Silence", "Enjoy the Silence", "synthesizer", "синтезатор", "Dave Gahan", "Дэйв Гаан"),
    ("New Order", "New Order", "pop", "поп", "Power, Corruption & Lies", "Power, Corruption & Lies", 1983, "Blue Monday", "Blue Monday", "synthesizer", "синтезатор", "Bernard Sumner", "Бернард Самнер"),
    ("The Human League", "The Human League", "pop", "поп", "Dare", "Dare", 1981, "Don't You Want Me", "Don't You Want Me", "vocals", "вокал", "Philip Oakey", "Филип Оки"),
    ("Erasure", "Erasure", "pop", "поп", "The Innocents", "The Innocents", 1988, "A Little Respect", "A Little Respect", "synthesizer", "синтезатор", "Andy Bell", "Энди Белл"),
    ("Yazoo", "Yazoo", "pop", "поп", "Upstairs at Eric's", "Upstairs at Eric's", 1982, "Only You", "Only You", "synthesizer", "синтезатор", "Alison Moyet", "Алисон Мойе"),
    ("Blondie", "Blondie", "pop", "поп", "Parallel Lines", "Parallel Lines", 1978, "Heart of Glass", "Heart of Glass", "vocals", "вокал", "Debbie Harry", "Дебби Харри"),
    ("The Pretenders", "The Pretenders", "pop", "поп", "Pretenders", "Pretenders", 1980, "Brass in Pocket", "Brass in Pocket", "vocals", "вокал", "Chrissie Hynde", "Крисси Хайнд"),
    ("The Go-Go's", "The Go-Go's", "pop", "поп", "Beauty and the Beat", "Beauty and the Beat", 1981, "Our Lips Are Sealed", "Our Lips Are Sealed", "guitar", "гитара", "Belinda Carlisle", "Белинда Карлайл"),
    ("The Bangles", "The Bangles", "pop", "поп", "Different Light", "Different Light", 1986, "Walk Like an Egyptian", "Walk Like an Egyptian", "guitar", "гитара", "Susanna Hoffs", "Сюзанна Хоффс"),
    ("The Corrs", "The Corrs", "pop", "поп", "Talk on Corners", "Talk on Corners", 1997, "Breathless", "Breathless", "vocals", "вокал", "Andrea Corr", "Андреа Корр"),
    ("Spice Girls", "Spice Girls", "pop", "поп", "Spice", "Spice", 1996, "Wannabe", "Wannabe", "vocals", "вокал", "Victoria Beckham", "Виктория Бекхэм"),
    ("Destiny's Child", "Destiny's Child", "pop", "поп", "The Writing's on the Wall", "The Writing's on the Wall", 1999, "Survivor", "Survivor", "vocals", "вокал", "Beyonce Knowles", "Бейонсе Ноулз"),
    ("NSYNC", "NSYNC", "pop", "поп", "No Strings Attached", "No Strings Attached", 2000, "Bye Bye Bye", "Bye Bye Bye", "vocals", "вокал", "Justin Timberlake", "Джастин Тимберлейк"),
    ("Backstreet Boys", "Backstreet Boys", "pop", "поп", "Millennium", "Millennium", 1999, "I Want It That Way", "I Want It That Way", "vocals", "вокал", "Brian Littrell", "Брайан Литтрелл"),
    ("Take That", "Take That", "pop", "поп", "Everything Changes", "Everything Changes", 1993, "Back for Good", "Back for Good", "vocals", "вокал", "Gary Barlow", "Гэри Барлоу"),
    ("One Direction", "One Direction", "pop", "поп", "Up All Night", "Up All Night", 2011, "What Makes You Beautiful", "What Makes You Beautiful", "vocals", "вокал", "Harry Styles", "Гарри Стайлз"),
    ("Jonas Brothers", "Jonas Brothers", "pop", "поп", "A Little Bit Longer", "A Little Bit Longer", 2008, "Sucker", "Sucker", "vocals", "вокал", "Joe Jonas", "Джо Джонас"),
    ("The Jackson 5", "The Jackson 5", "pop", "поп", "ABC", "ABC", 1970, "I Want You Back", "I Want You Back", "vocals", "вокал", "Michael Jackson", "Майкл Джексон"),
    ("The Osmonds", "The Osmonds", "pop", "поп", "The Osmonds", "The Osmonds", 1971, "One Bad Apple", "One Bad Apple", "vocals", "вокал", "Donny Osmond", "Донни Осмонд"),
    ("The Monkees", "The Monkees", "pop", "поп", "The Monkees", "The Monkees", 1966, "I'm a Believer", "I'm a Believer", "vocals", "вокал", "Micky Dolenz", "Мики Доленц"),
    ("The Mamas & the Papas", "The Mamas & the Papas", "pop", "поп", "If You Can Believe Your Eyes and Ears", "If You Can Believe Your Eyes and Ears", 1966, "California Dreamin'", "California Dreamin'", "vocals", "вокал", "John Phillips", "Джон Филлипс"),
    ("Carpenters", "Carpenters", "pop", "поп", "Close to You", "Close to You", 1970, "Top of the World", "Top of the World", "vocals", "вокал", "Karen Carpenter", "Карен Карпентер"),
    ("Barry Manilow", "Барри Манилоу", "pop", "поп", "Barry Manilow II", "Barry Manilow II", 1974, "Mandy", "Mandy", "piano", "пианино", "Barry Manilow", "Барри Манилоу"),
    ("Neil Diamond", "Нил Даймонд", "pop", "поп", "Hot August Night", "Hot August Night", 1972, "Sweet Caroline", "Sweet Caroline", "guitar", "гитара", "Neil Diamond", "Нил Даймонд"),
    ("Rod Stewart", "Род Стюарт", "pop", "поп", "Every Picture Tells a Story", "Every Picture Tells a Story", 1971, "Maggie May", "Maggie May", "vocals", "вокал", "Rod Stewart", "Род Стюарт"),
    ("Tom Jones", "Том Джонс", "pop", "поп", "Delilah", "Delilah", 1968, "It's Not Unusual", "It's Not Unusual", "vocals", "вокал", "Tom Jones", "Том Джонс"),
    ("Engelbert Humperdinck", "Энгельберт Хампердинк", "pop", "поп", "Release Me", "Release Me", 1967, "Release Me", "Release Me", "vocals", "вокал", "Engelbert Humperdinck", "Энгельберт Хампердинк"),
]

# ─── ХИП-ХОП (100+ артистов) ───
HIPHOP_ARTISTS = [
    ("Grandmaster Flash", "Grandmaster Flash", "hip-hop", "хип-хоп", "The Message", "The Message", 1982, "The Message", "The Message", "turntables", "вертушки", "Grandmaster Flash", "Grandmaster Flash"),
    ("Run-D.M.C.", "Run-D.M.C.", "hip-hop", "хип-хоп", "Raising Hell", "Raising Hell", 1986, "Walk This Way", "Walk This Way", "MC", "MC", "Run", "Run"),
    ("LL Cool J", "LL Cool J", "hip-hop", "хип-хоп", "Radio", "Radio", 1985, "Mama Said Knock You Out", "Mama Said Knock You Out", "MC", "MC", "LL Cool J", "LL Cool J"),
    ("Beastie Boys", "Beastie Boys", "hip-hop", "хип-хоп", "Licensed to Ill", "Licensed to Ill", 1986, "Sabotage", "Sabotage", "MC", "MC", "Mike D", "Mike D"),
    ("Public Enemy", "Public Enemy", "hip-hop", "хип-хоп", "It Takes a Nation of Millions to Hold Us Back", "It Takes a Nation of Millions", 1988, "Fight the Power", "Fight the Power", "MC", "MC", "Chuck D", "Chuck D"),
    ("N.W.A.", "N.W.A.", "hip-hop", "хип-хоп", "Straight Outta Compton", "Straight Outta Compton", 1988, "Straight Outta Compton", "Straight Outta Compton", "MC", "MC", "Ice Cube", "Ice Cube"),
    ("Ice Cube", "Ice Cube", "hip-hop", "хип-хоп", "The Predator", "The Predator", 1992, "It Was a Good Day", "It Was a Good Day", "MC", "MC", "Ice Cube", "Ice Cube"),
    ("Dr. Dre", "Dr. Dre", "hip-hop", "хип-хоп", "The Chronic", "The Chronic", 1992, "Still D.R.E.", "Still D.R.E.", "producer", "продюсер", "Dr. Dre", "Dr. Dre"),
    ("Snoop Dogg", "Snoop Dogg", "hip-hop", "хип-хоп", "Doggystyle", "Doggystyle", 1993, "Gin and Juice", "Gin and Juice", "MC", "MC", "Snoop Dogg", "Snoop Dogg"),
    ("2Pac", "2Pac", "hip-hop", "хип-хоп", "All Eyez on Me", "All Eyez on Me", 1996, "California Love", "California Love", "MC", "MC", "2Pac", "2Pac"),
    ("The Notorious B.I.G.", "The Notorious B.I.G.", "hip-hop", "хип-хоп", "Ready to Die", "Ready to Die", 1994, "Juicy", "Juicy", "MC", "MC", "The Notorious B.I.G.", "The Notorious B.I.G."),
    ("Nas", "Nas", "hip-hop", "хип-хоп", "Illmatic", "Illmatic", 1994, "N.Y. State of Mind", "N.Y. State of Mind", "MC", "MC", "Nas", "Nas"),
    ("Jay-Z", "Jay-Z", "hip-hop", "хип-хоп", "The Blueprint", "The Blueprint", 2001, "99 Problems", "99 Problems", "MC", "MC", "Jay-Z", "Jay-Z"),
    ("Eminem", "Эминем", "hip-hop", "хип-хоп", "The Marshall Mathers LP", "The Marshall Mathers LP", 2000, "Lose Yourself", "Lose Yourself", "MC", "MC", "Eminem", "Эминем"),
    ("50 Cent", "50 Cent", "hip-hop", "хип-хоп", "Get Rich or Die Tryin'", "Get Rich or Die Tryin'", 2003, "In Da Club", "In Da Club", "MC", "MC", "50 Cent", "50 Cent"),
    ("Kendrick Lamar", "Кендрик Ламар", "hip-hop", "хип-хоп", "To Pimp a Butterfly", "To Pimp a Butterfly", 2015, "HUMBLE.", "HUMBLE.", "MC", "MC", "Kendrick Lamar", "Кендрик Ламар"),
    ("Drake", "Дрейк", "hip-hop", "хип-хоп", "Take Care", "Take Care", 2011, "God's Plan", "God's Plan", "MC", "MC", "Drake", "Дрейк"),
    ("Kanye West", "Канье Уэст", "hip-hop", "хип-хоп", "My Beautiful Dark Twisted Fantasy", "My Beautiful Dark Twisted Fantasy", 2010, "Stronger", "Stronger", "producer", "продюсер", "Kanye West", "Канье Уэст"),
    ("Lil Wayne", "Лил Уэйн", "hip-hop", "хип-хоп", "Tha Carter III", "Tha Carter III", 2008, "Lollipop", "Lollipop", "MC", "MC", "Lil Wayne", "Лил Уэйн"),
    ("Nicki Minaj", "Ники Минаж", "hip-hop", "хип-хоп", "Pink Friday", "Pink Friday", 2010, "Super Bass", "Super Bass", "MC", "MC", "Nicki Minaj", "Ники Минаж"),
    ("Cardi B", "Карди Би", "hip-hop", "хип-хоп", "Invasion of Privacy", "Invasion of Privacy", 2018, "Bodak Yellow", "Bodak Yellow", "MC", "MC", "Cardi B", "Карди Би"),
    ("Megan Thee Stallion", "Меган Ти Сталлион", "hip-hop", "хип-хоп", "Good News", "Good News", 2020, "Savage", "Savage", "MC", "MC", "Megan Thee Stallion", "Меган Ти Сталлион"),
    ("Travis Scott", "Трэвис Скотт", "hip-hop", "хип-хоп", "Astroworld", "Astroworld", 2018, "Sicko Mode", "Sicko Mode", "MC", "MC", "Travis Scott", "Трэвис Скотт"),
    ("Post Malone", "Пост Мэлоун", "hip-hop", "хип-хоп", "Hollywood's Bleeding", "Hollywood's Bleeding", 2019, "Sunflower", "Sunflower", "guitar", "гитара", "Post Malone", "Пост Мэлоун"),
    ("Lil Nas X", "Лил Нас Икс", "hip-hop", "хип-хоп", "Montero", "Montero", 2021, "Old Town Road", "Old Town Road", "MC", "MC", "Lil Nas X", "Лил Нас Икс"),
    ("Tyler, the Creator", "Тайлер, Создатель", "hip-hop", "хип-хоп", "Igor", "Igor", 2019, "EARFQUAKE", "EARFQUAKE", "producer", "продюсер", "Tyler, the Creator", "Тайлер, Создатель"),
    ("A$AP Rocky", "A$AP Rocky", "hip-hop", "хип-хоп", "Long.Live.A$AP", "Long.Live.A$AP", 2013, "L$D", "L$D", "MC", "MC", "A$AP Rocky", "A$AP Rocky"),
    ("Wu-Tang Clan", "Wu-Tang Clan", "hip-hop", "хип-хоп", "Enter the Wu-Tang (36 Chambers)", "Enter the Wu-Tang", 1993, "C.R.E.A.M.", "C.R.E.A.M.", "MC", "MC", "RZA", "RZA"),
    ("A Tribe Called Quest", "A Tribe Called Quest", "hip-hop", "хип-хоп", "The Low End Theory", "The Low End Theory", 1991, "Can I Kick It?", "Can I Kick It?", "MC", "MC", "Q-Tip", "Q-Tip"),
    ("De La Soul", "De La Soul", "hip-hop", "хип-хоп", "3 Feet High and Rising", "3 Feet High and Rising", 1989, "Me Myself and I", "Me Myself and I", "MC", "MC", "Posdnuos", "Posdnuos"),
    ("The Roots", "The Roots", "hip-hop", "хип-хоп", "Things Fall Apart", "Things Fall Apart", 1999, "The Seed (2.0)", "The Seed (2.0)", "drums", "барабаны", "Questlove", "Questlove"),
    ("Outkast", "Outkast", "hip-hop", "хип-хоп", "Stankonia", "Stankonia", 2000, "Hey Ya!", "Hey Ya!", "MC", "MC", "Andre 3000", "Andre 3000"),
    ("Lauryn Hill", "Лорин Хилл", "hip-hop", "хип-хоп", "The Miseducation of Lauryn Hill", "The Miseducation of Lauryn Hill", 1998, "Doo Wop (That Thing)", "Doo Wop", "vocals", "вокал", "Lauryn Hill", "Лорин Хилл"),
    ("Missy Elliott", "Мисси Эллиот", "hip-hop", "хип-хоп", "Miss E... So Addictive", "Miss E... So Addictive", 2001, "Work It", "Work It", "MC", "MC", "Missy Elliott", "Мисси Эллиот"),
    ("Lil' Kim", "Лил' Ким", "hip-hop", "хип-хоп", "Hard Core", "Hard Core", 1996, "Crush on You", "Crush on You", "MC", "MC", "Lil' Kim", "Лил' Ким"),
    ("Foxy Brown", "Фокси Браун", "hip-hop", "хип-хоп", "Ill Na Na", "Ill Na Na", 1996, "Ill Na Na", "Ill Na Na", "MC", "MC", "Foxy Brown", "Фокси Браун"),
    ("Eve", "Eve", "hip-hop", "хип-хоп", "Scorpion", "Scorpion", 2001, "Let Me Blow Ya Mind", "Let Me Blow Ya Mind", "MC", "MC", "Eve", "Eve"),
    ("Mary J. Blige", "Мэри Джей Блайдж", "hip-hop", "хип-хоп", "My Life", "My Life", 1994, "Family Affair", "Family Affair", "vocals", "вокал", "Mary J. Blige", "Мэри Джей Блайдж"),
    ("Erykah Badu", "Эрика Баду", "hip-hop", "хип-хоп", "Baduizm", "Baduizm", 1997, "On & On", "On & On", "vocals", "вокал", "Erykah Badu", "Эрика Баду"),
    ("Jill Scott", "Джилл Скотт", "hip-hop", "хип-хоп", "Who Is Jill Scott? Words and Sounds Vol. 1", "Who Is Jill Scott?", 2000, "A Long Walk", "A Long Walk", "vocals", "вокал", "Jill Scott", "Джилл Скотт"),
    ("Janelle Monae", "Джанель Монэ", "hip-hop", "хип-хоп", "The ArchAndroid", "The ArchAndroid", 2010, "Tightrope", "Tightrope", "vocals", "вокал", "Janelle Monae", "Джанель Монэ"),
    ("Childish Gambino", "Childish Gambino", "hip-hop", "хип-хоп", "Awaken, My Love!", "Awaken, My Love!", 2016, "This Is America", "This Is America", "MC", "MC", "Donald Glover", "Дональд Гловер"),
    ("Chance the Rapper", "Chance the Rapper", "hip-hop", "хип-хоп", "Coloring Book", "Coloring Book", 2016, "No Problem", "No Problem", "MC", "MC", "Chance the Rapper", "Chance the Rapper"),
    ("Logic", "Logic", "hip-hop", "хип-хоп", "Under Pressure", "Under Pressure", 2014, "1-800-273-8255", "1-800-273-8255", "MC", "MC", "Logic", "Logic"),
    ("J. Cole", "J. Cole", "hip-hop", "хип-хоп", "2014 Forest Hills Drive", "2014 Forest Hills Drive", 2014, "Middle Child", "Middle Child", "MC", "MC", "J. Cole", "J. Cole"),
    ("Big Sean", "Big Sean", "hip-hop", "хип-хоп", "Dark Sky Paradise", "Dark Sky Paradise", 2015, "Blessings", "Blessings", "MC", "MC", "Big Sean", "Big Sean"),
    ("Wiz Khalifa", "Виз Халифа", "hip-hop", "хип-хоп", "Rolling Papers", "Rolling Papers", 2011, "See You Again", "See You Again", "MC", "MC", "Wiz Khalifa", "Виз Халифа"),
    ("Kid Cudi", "Кид Кади", "hip-hop", "хип-хоп", "Man on the Moon: The End of Day", "Man on the Moon", 2009, "Day 'n' Nite", "Day 'n' Nite", "MC", "MC", "Kid Cudi", "Кид Кади"),
    ("Mac Miller", "Мак Миллер", "hip-hop", "хип-хоп", "Swimming", "Swimming", 2018, "Self Care", "Self Care", "MC", "MC", "Mac Miller", "Мак Миллер"),
    ("Juice WRLD", "Juice WRLD", "hip-hop", "хип-хоп", "Goodbye & Good Riddance", "Goodbye & Good Riddance", 2018, "Lucid Dreams", "Lucid Dreams", "MC", "MC", "Juice WRLD", "Juice WRLD"),
    ("XXXTentacion", "XXXTentacion", "hip-hop", "хип-хоп", "17", "17", 2017, "Sad!", "Sad!", "MC", "MC", "XXXTentacion", "XXXTentacion"),
    ("Lil Peep", "Lil Peep", "hip-hop", "хип-хоп", "Come Over When You're Sober", "Come Over When You're Sober", 2017, "Awful Things", "Awful Things", "MC", "MC", "Lil Peep", "Lil Peep"),
    ("The Notorious B.I.G.", "The Notorious B.I.G.", "hip-hop", "хип-хоп", "Life After Death", "Life After Death", 1997, "Mo Money Mo Problems", "Mo Money Mo Problems", "MC", "MC", "The Notorious B.I.G.", "The Notorious B.I.G."),
    ("Mobb Deep", "Mobb Deep", "hip-hop", "хип-хоп", "The Infamous", "The Infamous", 1995, "Shook Ones Pt. II", "Shook Ones Pt. II", "MC", "MC", "Prodigy", "Prodigy"),
    ("Gang Starr", "Gang Starr", "hip-hop", "хип-хоп", "Moment of Truth", "Moment of Truth", 1998, "Mass Appeal", "Mass Appeal", "MC", "MC", "Guru", "Guru"),
    ("Big L", "Big L", "hip-hop", "хип-хоп", "Lifestylez ov da Poor & Dangerous", "Lifestylez ov da Poor & Dangerous", 1995, "Put It On", "Put It On", "MC", "MC", "Big L", "Big L"),
    ("Bone Thugs-N-Harmony", "Bone Thugs-N-Harmony", "hip-hop", "хип-хоп", "The Art of War", "The Art of War", 1997, "Tha Crossroads", "Tha Crossroads", "MC", "MC", "Krayzie Bone", "Krayzie Bone"),
    ("Three 6 Mafia", "Three 6 Mafia", "hip-hop", "хип-хоп", "Most Known Unknown", "Most Known Unknown", 2005, "Stay Fly", "Stay Fly", "MC", "MC", "Juicy J", "Juicy J"),
    ("DMX", "DMX", "hip-hop", "хип-хоп", "It's Dark and Hell Is Hot", "It's Dark and Hell Is Hot", 1998, "X Gon' Give It to Ya", "X Gon' Give It to Ya", "MC", "MC", "DMX", "DMX"),
    ("Ja Rule", "Ja Rule", "hip-hop", "хип-хоп", "Venni Vetti Vecci", "Venni Vetti Vecci", 1999, "Always on Time", "Always on Time", "MC", "MC", "Ja Rule", "Ja Rule"),
    ("Fat Joe", "Fat Joe", "hip-hop", "хип-хоп", "Jealous Ones Still Envy (J.O.S.E.)", "J.O.S.E.", 2001, "What's Luv?", "What's Luv?", "MC", "MC", "Fat Joe", "Fat Joe"),
    ("Busta Rhymes", "Busta Rhymes", "hip-hop", "хип-хоп", "When Disaster Strikes", "When Disaster Strikes", 1997, "Gimme Some More", "Gimme Some More", "MC", "MC", "Busta Rhymes", "Busta Rhymes"),
    ("Ludacris", "Ludacris", "hip-hop", "хип-хоп", "Word of Mouf", "Word of Mouf", 2001, "Stand Up", "Stand Up", "MC", "MC", "Ludacris", "Ludacris"),
    ("T.I.", "T.I.", "hip-hop", "хип-хоп", "Trap Muzik", "Trap Muzik", 2003, "Bring Em Out", "Bring Em Out", "MC", "MC", "T.I.", "T.I."),
    ("Gucci Mane", "Gucci Mane", "hip-hop", "хип-хоп", "The State vs. Radric Davis", "The State vs. Radric Davis", 2009, "Lemonade", "Lemonade", "MC", "MC", "Gucci Mane", "Gucci Mane"),
    ("Young Jeezy", "Young Jeezy", "hip-hop", "хип-хоп", "Thug Motivation 101", "Thug Motivation 101", 2005, "Soul Survivor", "Soul Survivor", "MC", "MC", "Young Jeezy", "Young Jeezy"),
    ("Rick Ross", "Rick Ross", "hip-hop", "хип-хоп", "Teflon Don", "Teflon Don", 2010, "B.M.F. (Blowin' Money Fast)", "B.M.F.", "MC", "MC", "Rick Ross", "Rick Ross"),
    ("Meek Mill", "Meek Mill", "hip-hop", "хип-хоп", "Dreams and Nightmares", "Dreams and Nightmares", 2012, "Dreams and Nightmares", "Dreams and Nightmares", "MC", "MC", "Meek Mill", "Meek Mill"),
    ("Future", "Future", "hip-hop", "хип-хоп", "DS2", "DS2", 2015, "Mask Off", "Mask Off", "MC", "MC", "Future", "Future"),
    ("Young Thug", "Young Thug", "hip-hop", "хип-хоп", "So Much Fun", "So Much Fun", 2019, "Hot", "Hot", "MC", "MC", "Young Thug", "Young Thug"),
    ("Migos", "Migos", "hip-hop", "хип-хоп", "Culture", "Culture", 2017, "Bad and Boujee", "Bad and Boujee", "MC", "MC", "Quavo", "Quavo"),
    ("21 Savage", "21 Savage", "hip-hop", "хип-хоп", "I Am > I Was", "I Am > I Was", 2018, "Bank Account", "Bank Account", "MC", "MC", "21 Savage", "21 Savage"),
    ("Offset", "Offset", "hip-hop", "хип-хоп", "Father of 4", "Father of 4", 2019, "Clout", "Clout", "MC", "MC", "Offset", "Offset"),
    ("Metro Boomin", "Metro Boomin", "hip-hop", "хип-хоп", "Not All Heroes Wear Capes", "Not All Heroes Wear Capes", 2018, "Superhero", "Superhero", "producer", "продюсер", "Metro Boomin", "Metro Boomin"),
    ("Mike Will Made-It", "Mike Will Made-It", "hip-hop", "хип-хоп", "Ransom", "Ransom", 2014, "We Can't Stop", "We Can't Stop", "producer", "продюсер", "Mike Will Made-It", "Mike Will Made-It"),
    ("Pharrell Williams", "Фаррелл Уильямс", "hip-hop", "хип-хоп", "Girl", "Girl", 2014, "Happy", "Happy", "producer", "продюсер", "Pharrell Williams", "Фаррелл Уильямс"),
    ("Timbaland", "Timbaland", "hip-hop", "хип-хоп", "Shock Value", "Shock Value", 2007, "Apologize", "Apologize", "producer", "продюсер", "Timbaland", "Timbaland"),
    ("Swizz Beatz", "Swizz Beatz", "hip-hop", "хип-хоп", "One Man Band Man", "One Man Band Man", 2007, "It's Me Bitches", "It's Me Bitches", "producer", "продюсер", "Swizz Beatz", "Swizz Beatz"),
    ("RZA", "RZA", "hip-hop", "хип-хоп", "Bobby Digital in Stereo", "Bobby Digital in Stereo", 1998, "Gravel Pit", "Gravel Pit", "producer", "продюсер", "RZA", "RZA"),
    ("DJ Shadow", "DJ Shadow", "hip-hop", "хип-хоп", "Endtroducing.....", "Endtroducing.....", 1996, "Midnight in a Perfect World", "Midnight in a Perfect World", "producer", "продюсер", "DJ Shadow", "DJ Shadow"),
    ("J Dilla", "J Dilla", "hip-hop", "хип-хоп", "Donuts", "Donuts", 2006, "Workinonit", "Workinonit", "producer", "продюсер", "J Dilla", "J Dilla"),
    ("Madlib", "Madlib", "hip-hop", "хип-хоп", "Madvillainy", "Madvillainy", 2004, "Accordion", "Accordion", "producer", "продюсер", "Madlib", "Madlib"),
    ("MF DOOM", "MF DOOM", "hip-hop", "хип-хоп", "Madvillainy", "Madvillainy", 2004, "Rapp Snitch Knishes", "Rapp Snitch Knishes", "MC", "MC", "MF DOOM", "MF DOOM"),
    ("Danny Brown", "Danny Brown", "hip-hop", "хип-хоп", "XXX", "XXX", 2011, "Grown Up", "Grown Up", "MC", "MC", "Danny Brown", "Danny Brown"),
    ("Earl Sweatshirt", "Earl Sweatshirt", "hip-hop", "хип-хоп", "Some Rap Songs", "Some Rap Songs", 2018, "The Mint", "The Mint", "MC", "MC", "Earl Sweatshirt", "Earl Sweatshirt"),
    ("Vince Staples", "Vince Staples", "hip-hop", "хип-хоп", "Summertime '06", "Summertime '06", 2015, "Norf Norf", "Norf Norf", "MC", "MC", "Vince Staples", "Vince Staples"),
    ("Denzel Curry", "Denzel Curry", "hip-hop", "хип-хоп", "TA13OO", "TA13OO", 2018, "Ultimate", "Ultimate", "MC", "MC", "Denzel Curry", "Denzel Curry"),
    ("JID", "JID", "hip-hop", "хип-хоп", "DiCaprio 2", "DiCaprio 2", 2018, "151 Rum", "151 Rum", "MC", "MC", "JID", "JID"),
    ("Anderson .Paak", "Anderson .Paak", "hip-hop", "хип-хоп", "Malibu", "Malibu", 2016, "Come Down", "Come Down", "drums", "барабаны", "Anderson .Paak", "Anderson .Paak"),
    ("Frank Ocean", "Фрэнк Оушен", "hip-hop", "хип-хоп", "Blonde", "Blonde", 2016, "Thinkin Bout You", "Thinkin Bout You", "vocals", "вокал", "Frank Ocean", "Фрэнк Оушен"),
    ("Tyler, the Creator", "Тайлер, Создатель", "hip-hop", "хип-хоп", "Call Me If You Get Lost", "Call Me If You Get Lost", 2021, "Corso", "Corso", "producer", "продюсер", "Tyler, the Creator", "Тайлер, Создатель"),
    ("Pusha T", "Pusha T", "hip-hop", "хип-хоп", "Daytona", "Daytona", 2018, "If You Know You Know", "If You Know You Know", "MC", "MC", "Pusha T", "Pusha T"),
    ("Royce da 5'9\"", "Royce da 5'9\"", "hip-hop", "хип-хоп", "Book of Ryan", "Book of Ryan", 2018, "Caterpillar", "Caterpillar", "MC", "MC", "Royce da 5'9\"", "Royce da 5'9\""),
    ("Yasiin Bey (Mos Def)", "Yasiin Bey (Mos Def)", "hip-hop", "хип-хоп", "Black on Both Sides", "Black on Both Sides", 1999, "Ms. Fat Booty", "Ms. Fat Booty", "MC", "MC", "Yasiin Bey", "Yasiin Bey"),
    ("Talib Kweli", "Talib Kweli", "hip-hop", "хип-хоп", "Quality", "Quality", 2002, "Get By", "Get By", "MC", "MC", "Talib Kweli", "Talib Kweli"),
    ("Common", "Common", "hip-hop", "хип-хоп", "Be", "Be", 2005, "The Light", "The Light", "MC", "MC", "Common", "Common"),
    ("Lupe Fiasco", "Lupe Fiasco", "hip-hop", "хип-хоп", "Food & Liquor", "Food & Liquor", 2006, "Superstar", "Superstar", "MC", "MC", "Lupe Fiasco", "Lupe Fiasco"),
    ("Schoolboy Q", "Schoolboy Q", "hip-hop", "хип-хоп", "Blank Face LP", "Blank Face LP", 2016, "That Part", "That Part", "MC", "MC", "Schoolboy Q", "Schoolboy Q"),
    ("Ab-Soul", "Ab-Soul", "hip-hop", "хип-хоп", "Control System", "Control System", 2012, "Rapper Shit", "Rapper Shit", "MC", "MC", "Ab-Soul", "Ab-Soul"),
    ("Jay Rock", "Jay Rock", "hip-hop", "хип-хоп", "90059", "90059", 2015, "Money Trees Deuce", "Money Trees Deuce", "MC", "MC", "Jay Rock", "Jay Rock"),
    ("Isaiah Rashad", "Isaiah Rashad", "hip-hop", "хип-хоп", "The Sun's Tirade", "The Sun's Tirade", 2016, "Wat's Wrong", "Wat's Wrong", "MC", "MC", "Isaiah Rashad", "Isaiah Rashad"),
    ("Smino", "Smino", "hip-hop", "хип-хоп", "blkswn", "blkswn", 2017, "Netflix & Dusse", "Netflix & Dusse", "MC", "MC", "Smino", "Smino"),
    ("Noname", "Noname", "hip-hop", "хип-хоп", "Room 25", "Room 25", 2018, "Sunny", "Sunny", "MC", "MC", "Noname", "Noname"),
]

# ─── РОК (100+ артистов, для 501-1000) ───
ROCK_ARTISTS = [
    ("The Beatles", "The Beatles", "rock", "рок", "Sgt. Pepper's Lonely Hearts Club Band", "Sgt. Pepper's", 1967, "Hey Jude", "Hey Jude", "guitar", "гитара", "Paul McCartney", "Пол Маккартни"),
    ("The Rolling Stones", "The Rolling Stones", "rock", "рок", "Exile on Main St.", "Exile on Main St.", 1972, "Satisfaction", "Satisfaction", "guitar", "гитара", "Mick Jagger", "Мик Джаггер"),
    ("Led Zeppelin", "Led Zeppelin", "rock", "рок", "IV", "IV", 1971, "Stairway to Heaven", "Stairway to Heaven", "guitar", "гитара", "Jimmy Page", "Джимми Пейдж"),
    ("Pink Floyd", "Pink Floyd", "rock", "рок", "The Dark Side of the Moon", "The Dark Side of the Moon", 1973, "Comfortably Numb", "Comfortably Numb", "guitar", "гитара", "David Gilmour", "Дэвид Гилмор"),
    ("Queen", "Queen", "rock", "рок", "A Night at the Opera", "A Night at the Opera", 1975, "Bohemian Rhapsody", "Bohemian Rhapsody", "vocals", "вокал", "Freddie Mercury", "Фредди Меркьюри"),
    ("The Who", "The Who", "rock", "рок", "Who's Next", "Who's Next", 1971, "Baba O'Riley", "Baba O'Riley", "guitar", "гитара", "Pete Townshend", "Пит Таунсенд"),
    ("The Doors", "The Doors", "rock", "рок", "The Doors", "The Doors", 1967, "Light My Fire", "Light My Fire", "vocals", "вокал", "Jim Morrison", "Джим Моррисон"),
    ("Jimi Hendrix", "Jimi Hendrix", "rock", "рок", "Are You Experienced", "Are You Experienced", 1967, "Purple Haze", "Purple Haze", "guitar", "гитара", "Jimi Hendrix", "Джими Хендрикс"),
    ("The Eagles", "Eagles", "rock", "рок", "Hotel California", "Hotel California", 1976, "Hotel California", "Hotel California", "guitar", "гитара", "Don Henley", "Дон Хенли"),
    ("Fleetwood Mac", "Fleetwood Mac", "rock", "рок", "Rumours", "Rumours", 1977, "Dreams", "Dreams", "vocals", "вокал", "Stevie Nicks", "Стиви Никс"),
    ("Aerosmith", "Aerosmith", "rock", "рок", "Toys in the Attic", "Toys in the Attic", 1975, "Walk This Way", "Walk This Way", "guitar", "гитара", "Steven Tyler", "Стивен Тайлер"),
    ("Nirvana", "Nirvana", "rock", "рок", "Nevermind", "Nevermind", 1991, "Smells Like Teen Spirit", "Smells Like Teen Spirit", "guitar", "гитара", "Kurt Cobain", "Курт Кобейн"),
    ("Pearl Jam", "Pearl Jam", "rock", "рок", "Ten", "Ten", 1991, "Alive", "Alive", "vocals", "вокал", "Eddie Vedder", "Эдди Веддер"),
    ("Soundgarden", "Soundgarden", "rock", "рок", "Superunknown", "Superunknown", 1994, "Black Hole Sun", "Black Hole Sun", "vocals", "вокал", "Chris Cornell", "Крис Корнелл"),
    ("Alice in Chains", "Alice in Chains", "rock", "рок", "Dirt", "Dirt", 1992, "Would?", "Would?", "vocals", "вокал", "Layne Staley", "Лейн Стейли"),
    ("Red Hot Chili Peppers", "Red Hot Chili Peppers", "rock", "рок", "Californication", "Californication", 1999, "Californication", "Californication", "bass", "бас", "Flea", "Фли"),
    ("Foo Fighters", "Foo Fighters", "rock", "рок", "The Colour and the Shape", "The Colour and the Shape", 1997, "Everlong", "Everlong", "guitar", "гитара", "Dave Grohl", "Дэйв Грол"),
    ("Green Day", "Green Day", "rock", "рок", "Dookie", "Dookie", 1994, "Basket Case", "Basket Case", "guitar", "гитара", "Billie Joe Armstrong", "Билли Джо Армстронг"),
    ("U2", "U2", "rock", "рок", "The Joshua Tree", "The Joshua Tree", 1987, "With or Without You", "With or Without You", "vocals", "вокал", "Bono", "Боно"),
    ("Radiohead", "Radiohead", "rock", "рок", "OK Computer", "OK Computer", 1997, "Creep", "Creep", "vocals", "вокал", "Thom Yorke", "Том Йорк"),
    ("Coldplay", "Coldplay", "rock", "рок", "A Rush of Blood to the Head", "A Rush of Blood to the Head", 2002, "Yellow", "Yellow", "vocals", "вокал", "Chris Martin", "Крис Мартин"),
    ("Muse", "Muse", "rock", "рок", "Absolution", "Absolution", 2003, "Time Is Running Out", "Time Is Running Out", "vocals", "вокал", "Matt Bellamy", "Мэтт Беллами"),
    ("Arctic Monkeys", "Arctic Monkeys", "rock", "рок", "AM", "AM", 2013, "Do I Wanna Know?", "Do I Wanna Know?", "guitar", "гитара", "Alex Turner", "Алекс Тёрнер"),
    ("The Strokes", "The Strokes", "rock", "рок", "Is This It", "Is This It", 2001, "Last Nite", "Last Nite", "vocals", "вокал", "Julian Casablancas", "Джулиан Касабланкас"),
    ("Oasis", "Oasis", "rock", "рок", "What's the Story Morning Glory?", "What's the Story Morning Glory?", 1995, "Wonderwall", "Wonderwall", "guitar", "гитара", "Noel Gallagher", "Ноэл Галлахер"),
    ("Blur", "Blur", "rock", "рок", "Parklife", "Parklife", 1994, "Girls & Boys", "Girls & Boys", "vocals", "вокал", "Damon Albarn", "Деймон Албарн"),
    ("Pulp", "Pulp", "rock", "рок", "Different Class", "Different Class", 1995, "Common People", "Common People", "vocals", "вокал", "Jarvis Cocker", "Джарвис Кокер"),
    ("Suede", "Suede", "rock", "рок", "Coming Up", "Coming Up", 1996, "Beautiful Ones", "Beautiful Ones", "vocals", "вокал", "Brett Anderson", "Бретт Андерсон"),
    ("The Cure", "The Cure", "rock", "рок", "Disintegration", "Disintegration", 1989, "Lullaby", "Lullaby", "vocals", "вокал", "Robert Smith", "Роберт Смит"),
    ("The Smiths", "The Smiths", "rock", "рок", "The Queen Is Dead", "The Queen Is Dead", 1986, "There Is a Light That Never Goes Out", "There Is a Light", "vocals", "вокал", "Morrissey", "Моррисси"),
    ("R.E.M.", "R.E.M.", "rock", "рок", "Automatic for the People", "Automatic for the People", 1992, "Losing My Religion", "Losing My Religion", "vocals", "вокал", "Michael Stipe", "Майкл Стайп"),
    ("The Smashing Pumpkins", "The Smashing Pumpkins", "rock", "рок", "Mellon Collie and the Infinite Sadness", "Mellon Collie", 1995, "1979", "1979", "guitar", "гитара", "Billy Corgan", "Билли Корган"),
    ("Weezer", "Weezer", "rock", "рок", "Weezer (Blue Album)", "Weezer (Blue Album)", 1994, "Buddy Holly", "Buddy Holly", "guitar", "гитара", "Rivers Cuomo", "Риверс Куомо"),
    ("Pavement", "Pavement", "rock", "рок", "Slanted and Enchanted", "Slanted and Enchanted", 1992, "Cut Your Hair", "Cut Your Hair", "vocals", "вокал", "Stephen Malkmus", "Стивен Малкмус"),
    ("Dinosaur Jr.", "Dinosaur Jr.", "rock", "рок", "You're Living All Over Me", "You're Living All Over Me", 1987, "Feel the Pain", "Feel the Pain", "guitar", "гитара", "J. Mascis", "Джей Маскис"),
    ("Sonic Youth", "Sonic Youth", "rock", "рок", "Daydream Nation", "Daydream Nation", 1988, "Teen Age Riot", "Teen Age Riot", "guitar", "гитара", "Kim Gordon", "Ким Гордон"),
    ("Pixies", "Pixies", "rock", "рок", "Doolittle", "Doolittle", 1989, "Where Is My Mind?", "Where Is My Mind?", "vocals", "вокал", "Black Francis", "Блэк Фрэнсис"),
    ("The White Stripes", "The White Stripes", "rock", "рок", "White Blood Cells", "White Blood Cells", 2001, "Seven Nation Army", "Seven Nation Army", "guitar", "гитара", "Jack White", "Джек Уайт"),
    ("The Black Keys", "The Black Keys", "rock", "рок", "Brothers", "Brothers", 2010, "Lonely Boy", "Lonely Boy", "guitar", "гитара", "Dan Auerbach", "Дэн Ауэрбах"),
    ("Arcade Fire", "Arcade Fire", "rock", "рок", "Funeral", "Funeral", 2004, "Wake Up", "Wake Up", "guitar", "гитара", "Win Butler", "Уин Батлер"),
    ("The National", "The National", "rock", "рок", "Boxer", "Boxer", 2007, "Fake Empire", "Fake Empire", "vocals", "вокал", "Matt Berninger", "Мэтт Бернингер"),
    ("Interpol", "Interpol", "rock", "рок", "Turn On the Bright Lights", "Turn On the Bright Lights", 2002, "Obstacle 1", "Obstacle 1", "vocals", "вокал", "Paul Banks", "Пол Бэнкс"),
    ("Modest Mouse", "Modest Mouse", "rock", "рок", "Good News for People Who Love Bad News", "Good News", 2004, "Float On", "Float On", "vocals", "вокал", "Isaac Brock", "Айзек Брок"),
    ("Built to Spill", "Built to Spill", "rock", "рок", "Keep It Like a Secret", "Keep It Like a Secret", 1999, "Carry the Zero", "Carry the Zero", "guitar", "гитара", "Doug Martsch", "Даг Марч"),
    ("Death Cab for Cutie", "Death Cab for Cutie", "rock", "рок", "Plans", "Plans", 2005, "Soul Meets Body", "Soul Meets Body", "vocals", "вокал", "Ben Gibbard", "Бен Гиббард"),
    ("The Shins", "The Shins", "rock", "рок", "Chutes Too Narrow", "Chutes Too Narrow", 2003, "New Slang", "New Slang", "vocals", "вокал", "James Mercer", "Джеймс Мерсер"),
    ("Bright Eyes", "Bright Eyes", "rock", "рок", "I'm Wide Awake, It's Morning", "I'm Wide Awake", 2005, "First Day of My Life", "First Day of My Life", "vocals", "вокал", "Conor Oberst", "Конор Оберст"),
    ("The Decemberists", "The Decemberists", "rock", "рок", "The King Is Dead", "The King Is Dead", 2011, "Down by the Water", "Down by the Water", "guitar", "гитара", "Colin Meloy", "Колин Мелой"),
    ("Neutral Milk Hotel", "Neutral Milk Hotel", "rock", "рок", "In the Aeroplane Over the Sea", "In the Aeroplane Over the Sea", 1998, "Holland 1945", "Holland 1945", "guitar", "гитара", "Jeff Mangum", "Джефф Мангум"),
    ("The Flaming Lips", "The Flaming Lips", "rock", "рок", "Yoshimi Battles the Pink Robots", "Yoshimi Battles the Pink Robots", 2002, "Do You Realize", "Do You Realize", "vocals", "вокал", "Wayne Coyne", "Уэйн Койн"),
    ("Wilco", "Wilco", "rock", "рок", "Yankee Hotel Foxtrot", "Yankee Hotel Foxtrot", 2002, "Jesus Etc.", "Jesus Etc.", "guitar", "гитара", "Jeff Tweedy", "Джефф Твиди"),
    ("Beck", "Beck", "rock", "рок", "Odelay", "Odelay", 1996, "Loser", "Loser", "guitar", "гитара", "Beck", "Бек"),
    ("Franz Ferdinand", "Franz Ferdinand", "rock", "рок", "Franz Ferdinand", "Franz Ferdinand", 2004, "Take Me Out", "Take Me Out", "guitar", "гитара", "Alex Kapranos", "Алекс Капранос"),
    ("Kaiser Chiefs", "Kaiser Chiefs", "rock", "рок", "Employment", "Employment", 2005, "I Predict a Riot", "I Predict a Riot", "vocals", "вокал", "Ricky Wilson", "Рики Уилсон"),
    ("Razorlight", "Razorlight", "rock", "рок", "Razorlight", "Razorlight", 2006, "America", "America", "guitar", "гитара", "Johnny Borrell", "Джонни Боррел"),
    ("The Kooks", "The Kooks", "rock", "рок", "Inside In / Inside Out", "Inside In / Inside Out", 2006, "Naive", "Naive", "vocals", "вокал", "Luke Pritchard", "Люк Притчард"),
    ("The Libertines", "The Libertines", "rock", "рок", "Up the Bracket", "Up the Bracket", 2002, "Don't Look Back into the Sun", "Don't Look Back into the Sun", "guitar", "гитара", "Pete Doherty", "Пит Доэрти"),
    ("Babyshambles", "Babyshambles", "rock", "рок", "Down in Albion", "Down in Albion", 2005, "Fuck Forever", "Fuck Forever", "guitar", "гитара", "Pete Doherty", "Пит Доэрти"),
    ("The Fratellis", "The Fratellis", "rock", "рок", "Costello Music", "Costello Music", 2006, "Henrietta", "Henrietta", "guitar", "гитара", "Jon Lawler", "Джон Лоулер"),
    ("The Wombats", "The Wombats", "rock", "рок", "A Guide to Love, Loss & Desperation", "A Guide to Love", 2007, "Let's Dance to Joy Division", "Let's Dance to Joy Division", "guitar", "гитара", "Matthew Murphy", "Мэттью Мёрфи"),
    ("Arctic Monkeys", "Arctic Monkeys", "rock", "рок", "Whatever People Say I Am, That's What I'm Not", "Whatever People Say", 2006, "I Bet You Look Good on the Dancefloor", "Dancefloor", "guitar", "гитара", "Alex Turner", "Алекс Тёрнер"),
    ("Vampire Weekend", "Vampire Weekend", "rock", "рок", "Vampire Weekend", "Vampire Weekend", 2008, "A-Punk", "A-Punk", "guitar", "гитара", "Ezra Koenig", "Эзра Кёниг"),
    ("The xx", "The xx", "rock", "рок", "xx", "xx", 2009, "Intro", "Intro", "vocals", "вокал", "Romy Madley Croft", "Роми Мэдли Крофт"),
    ("Foals", "Foals", "rock", "рок", "Total Life Forever", "Total Life Forever", 2010, "Spanish Sahara", "Spanish Sahara", "guitar", "гитара", "Yannis Philippakis", "Яннис Филиппакис"),
    ("Whatever, England", "Alt-J", "rock", "рок", "An Awesome Wave", "An Awesome Wave", 2012, "Breezeblocks", "Breezeblocks", "guitar", "гитара", "Joe Newman", "Джо Ньюман"),
    ("Tame Impala", "Tame Impala", "rock", "рок", "Currents", "Currents", 2015, "The Less I Know the Better", "The Less I Know the Better", "guitar", "гитара", "Kevin Parker", "Кевин Паркер"),
    ("King Gizzard", "King Gizzard & the Lizard Wizard", "rock", "рок", "Nonagon Infinity", "Nonagon Infinity", 2016, "Gamma Knife", "Gamma Knife", "guitar", "гитара", "Stu Mackenzie", "Стю Макензи"),
    ("Ty Segall", "Ty Segall", "rock", "рок", "Manipulator", "Manipulator", 2014, "Manipulator", "Manipulator", "guitar", "гитара", "Ty Segall", "Тай Сигалл"),
    ("Jack White", "Jack White", "rock", "рок", "Blunderbuss", "Blunderbuss", 2012, "Freedom at 21", "Freedom at 21", "guitar", "гитара", "Jack White", "Джек Уайт"),
    ("The Raconteurs", "The Raconteurs", "rock", "рок", "Consolers of the Lonely", "Consolers of the Lonely", 2008, "Steady as She Goes", "Steady as She Goes", "guitar", "гитара", "Jack White", "Джек Уайт"),
    ("The Dead Weather", "The Dead Weather", "rock", "рок", "Horehound", "Horehound", 2009, "Treat Me Like Your Mother", "Treat Me Like Your Mother", "drums", "барабаны", "Jack White", "Джек Уайт"),
    ("Queens of the Stone Age", "Queens of the Stone Age", "rock", "рок", "Songs for the Deaf", "Songs for the Deaf", 2002, "No One Knows", "No One Knows", "guitar", "гитара", "Josh Homme", "Джош Омм"),
    ("Them Crooked Vultures", "Them Crooked Vultures", "rock", "рок", "Them Crooked Vultures", "Them Crooked Vultures", 2009, "New Fang", "New Fang", "guitar", "гитара", "Josh Homme", "Джош Омм"),
    ("Trivium", "Trivium", "rock", "рок", "Shogun", "Shogun", 2008, "Dying in Your Arms", "Dying in Your Arms", "guitar", "гитара", "Matt Heafy", "Мэтт Хифи"),
    ("Hüsker Dü", "Hüsker Dü", "rock", "рок", "Zen Arcade", "Zen Arcade", 1984, "Newest Industry", "Newest Industry", "guitar", "гитара", "Bob Mould", "Боб Моулд"),
    ("The Replacements", "The Replacements", "rock", "рок", "Let It Be", "Let It Be", 1984, "I Will Dare", "I Will Dare", "guitar", "гитара", "Paul Westerberg", "Пол Вестерберг"),
    ("Spoon", "Spoon", "rock", "рок", "Ga Ga Ga Ga Ga", "Ga Ga Ga Ga Ga", 2007, "The Underdog", "The Underdog", "vocals", "вокал", "Britt Daniel", "Бритт Дэниел"),
    ("Brand New", "Brand New", "rock", "рок", "Deja Entendu", "Deja Entendu", 2003, "Sic Transit Gloria... Glory Fades", "Sic Transit Gloria", "guitar", "гитара", "Jesse Lacey", "Джесси Лейси"),
    ("My Chemical Romance", "My Chemical Romance", "rock", "рок", "The Black Parade", "The Black Parade", 2006, "Welcome to the Black Parade", "Welcome to the Black Parade", "vocals", "вокал", "Gerard Way", "Джерард Уэй"),
    ("Fall Out Boy", "Fall Out Boy", "rock", "рок", "From Under the Cork Tree", "From Under the Cork Tree", 2005, "Sugar We're Goin Down", "Sugar We're Goin Down", "vocals", "вокал", "Patrick Stump", "Патрик Стамп"),
    ("Paramore", "Paramore", "rock", "рок", "Riot!", "Riot!", 2007, "Misery Business", "Misery Business", "vocals", "вокал", "Hayley Williams", "Хейли Уильямс"),
    ("Blink-182", "Blink-182", "rock", "рок", "Enema of the State", "Enema of the State", 1999, "All the Small Things", "All the Small Things", "guitar", "гитара", "Tom DeLonge", "Том Делонг"),
    ("NOFX", "NOFX", "rock", "рок", "The Decline", "The Decline", 1993, "Linoleum", "Linoleum", "vocals", "вокал", "Fat Mike", "Фэт Майк"),
    ("Pennywise", "Pennywise", "rock", "рок", "About Time", "About Time", 1995, "Broken", "Broken", "vocals", "вокал", "Jim Lindberg", "Джим Линдберг"),
    ("Bad Relgion", "Bad Religion", "rock", "рок", "Suffer", "Suffer", 1988, "You", "You", "vocals", "вокал", "Greg Graffin", "Грег Граффин"),
    ("The Offspring", "The Offspring", "rock", "рок", "Smash", "Smash", 1994, "Self Esteem", "Self Esteem", "vocals", "вокал", "Dexter Holland", "Декстер Холланд"),
    ("Rancid", "Rancid", "rock", "рок", "...And Out Come the Wolves", "...And Out Come the Wolves", 1995, "Ruby Soho", "Ruby Soho", "vocals", "вокал", "Tim Armstrong", "Тим Армстронг"),
    ("The Clash", "The Clash", "rock", "рок", "London Calling", "London Calling", 1979, "London Calling", "London Calling", "guitar", "гитара", "Joe Strummer", "Джо Страммер"),
    ("Sex Pistols", "Sex Pistols", "rock", "рок", "Never Mind the Bollocks", "Never Mind the Bollocks", 1977, "Anarchy in the U.K.", "Anarchy in the U.K.", "vocals", "вокал", "Johnny Rotten", "Джонни Лоттон"),
    ("The Damned", "The Damned", "rock", "рок", "Machine Gun Etiquette", "Machine Gun Etiquette", 1979, "Neat Neat Neat", "Neat Neat Neat", "vocals", "вокал", "Dave Vanian", "Дэйв Вэниан"),
    ("Buzzcocks", "Buzzcocks", "rock", "рок", "Singles Going Steady", "Singles Going Steady", 1979, "Ever Fallen in Love", "Ever Fallen in Love", "guitar", "гитара", "Pete Shelley", "Пит Шелли"),
    ("Wire", "Wire", "rock", "рок", "Pink Flag", "Pink Flag", 1977, "12XU", "12XU", "guitar", "гитара", "Colin Newman", "Колин Ньюман"),
    ("Gang of Four", "Gang of Four", "rock", "рок", "Entertainment!", "Entertainment!", 1979, "Damaged Goods", "Damaged Goods", "guitar", "гитара", "Andy Gill", "Энди Гилл"),
    ("The Jam", "The Jam", "rock", "рок", "Setting Sons", "Setting Sons", 1979, "Eton Rifles", "Eton Rifles", "guitar", "гитара", "Paul Weller", "Пол Уэллер"),
    ("The Specials", "The Specials", "rock", "рок", "The Specials", "The Specials", 1979, "Ghost Town", "Ghost Town", "vocals", "вокал", "Jerry Dammers", "Джерри Даммерс"),
    ("The Beat", "The Beat", "rock", "рок", "I Just Can't Stop It", "I Just Can't Stop It", 1980, "Mirror in the Bathroom", "Mirror in the Bathroom", "vocals", "вокал", "Dave Wakeling", "Дэйв Уэйклинг"),
    ("Madness", "Madness", "rock", "рок", "One Step Beyond...", "One Step Beyond...", 1979, "Our House", "Our House", "vocals", "вокал", "Suggs", "Саггс"),
    ("The Selecter", "The Selecter", "rock", "рок", "Too Much Pressure", "Too Much Pressure", 1980, "Three Minute Hero", "Three Minute Hero", "vocals", "вокал", "Pauline Black", "Полин Блэк"),
    ("Creedence Clearwater Revival", "Creedence Clearwater Revival", "rock", "рок", "Cosmo's Factory", "Cosmo's Factory", 1970, "Proud Mary", "Proud Mary", "guitar", "гитара", "John Fogerty", "Джон Фогерти"),
    ("Lynyrd Skynyrd", "Lynyrd Skynyrd", "rock", "рок", "Second Helping", "Second Helping", 1974, "Free Bird", "Free Bird", "guitar", "гитара", "Ronnie Van Zant", "Ронни Ван Зант"),
    ("ZZ Top", "ZZ Top", "rock", "рок", "Eliminator", "Eliminator", 1983, "Gimme All Your Lovin'", "Gimme All Your Lovin'", "guitar", "гитара", "Billy Gibbons", "Билли Гиббонс"),
    ("Tom Petty", "Tom Petty", "rock", "рок", "Full Moon Fever", "Full Moon Fever", 1989, "Free Fallin'", "Free Fallin'", "guitar", "гитара", "Tom Petty", "Том Петти"),
    ("Bruce Springsteen", "Брюс Спрингстин", "rock", "рок", "Born in the U.S.A.", "Born in the U.S.A.", 1984, "Born to Run", "Born to Run", "guitar", "гитара", "Bruce Springsteen", "Брюс Спрингстин"),
    ("John Mellencamp", "Джон Мелленкамп", "rock", "рок", "Scarecrow", "Scarecrow", 1985, "Jack and Diane", "Jack and Diane", "guitar", "гитара", "John Mellencamp", "Джон Мелленкамп"),
    ("Neil Young", "Нил Янг", "rock", "рок", "Harvest", "Harvest", 1972, "Heart of Gold", "Heart of Gold", "guitar", "гитара", "Neil Young", "Нил Янг"),
]

if __name__ == "__main__":
    genre = sys.argv[1] if len(sys.argv) > 1 else "metal"
    
    print(f"Generating {genre}...", file=sys.stderr)
    
    if genre == "metal":
        artists = list(METAL)
        artists.extend(make_artists(EXTRA_METAL))
        artists.extend(make_artists(METAL_MORE))
        questions = generate(artists, 1000, "metal")
        path = os.path.join(OUT_DIR, "metal_gen.tsv")
        output_tsv(questions, "metal", path, start_index=1000)
        print(f"  Generated {len(questions)} questions -> {path}", file=sys.stderr)
    
    elif genre == "electronic":
        artists = make_artists(ELECTRONIC_ARTISTS)
        questions = generate(artists, 1000, "electronic")
        path = os.path.join(OUT_DIR, "electronic_gen.tsv")
        output_tsv(questions, "electronic", path, start_index=4000)
        print(f"  Generated {len(questions)} questions -> {path}", file=sys.stderr)
    
    elif genre == "jazz":
        artists = make_artists(JAZZ_ARTISTS)
        questions = generate(artists, 1000, "jazz")
        path = os.path.join(OUT_DIR, "jazz_gen.tsv")
        output_tsv(questions, "jazz", path, start_index=5000)
        print(f"  Generated {len(questions)} questions -> {path}", file=sys.stderr)
    
    elif genre == "pop":
        artists = make_artists(POP_ARTISTS)
        questions = generate(artists, 1000, "pop")
        path = os.path.join(OUT_DIR, "pop_gen.tsv")
        output_tsv(questions, "pop", path, start_index=2000)
        print(f"  Generated {len(questions)} questions -> {path}", file=sys.stderr)
    
    elif genre == "hiphop":
        artists = make_artists(HIPHOP_ARTISTS)
        questions = generate(artists, 1000, "hiphop")
        path = os.path.join(OUT_DIR, "hiphop_gen.tsv")
        output_tsv(questions, "hiphop", path, start_index=3000)
        print(f"  Generated {len(questions)} questions -> {path}", file=sys.stderr)
    
    elif genre == "rock":
        artists = make_artists(ROCK_ARTISTS)
        questions = generate(artists, 500, "rock")
        path = os.path.join(OUT_DIR, "rock_gen.tsv")
        output_tsv(questions, "rock", path, start_index=500)
        print(f"  Generated {len(questions)} questions -> {path}", file=sys.stderr)
    
    elif genre == "all":
        genres = ["rock", "metal", "pop", "hiphop", "electronic", "jazz"]
        for g in genres:
            print(f"Generating {g}...", file=sys.stderr)
            import subprocess
            subprocess.run([sys.executable, __file__, g])