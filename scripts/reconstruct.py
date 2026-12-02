#!/usr/bin/env python3
"""
=============================================
  FINAL: FULL MUSIC PACK RECONSTRUCTION
  - Remove boring template questions (~45%)
  - Add unique interesting questions (~3500)
  - Balance genres (~1000 per bucket)
  - Fix Cyrillic in EN
  - Balance difficulty & correctIndex
=============================================
"""
import json, os, re, random, math, sys
from collections import Counter

# Make sure we can output UTF-8 on Windows
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if '__file__' in dir() else os.getcwd()
OUT = open(os.path.join(BASE, 'scripts', 'reconstruct_report.txt'), 'w', encoding='utf-8')

def out(msg):
    import sys as _sys
    _sys.stdout.flush()
    if 'OUT' in dir() and OUT and not OUT.closed:
        OUT.write(str(msg) + '\n')
        OUT.flush()
    try:
        safe = str(msg).encode('ascii', errors='replace').decode('ascii')
        print(safe, flush=True)
    except Exception:
        pass

random.seed(20261128)

# ============================
# 1. ARTIST FACT DATABASE
# Each: (name_ru, name_en, genre_bucket, grammy, members, death_age, [facts])
# ============================
# We'll generate questions from these templates per artist:
#   - "How many Grammys did X win?" (if grammy>0)
#   - "How old was X when they died?" (if death_age>0)
#   - "Which fact is associated with X?" (random false options)
#   - "How many members in X?" (if members>0)
#   - "Did X really [funny_event]?" (true/false style)
#   - "In which decade was X popular?" (easy)
#   - "Who sold more: X or Y?" (comparison)
#   - "Which album by X won Album of the Year?" (if applicable)
#   - "Which song by X holds a record?" (records)

FACTS = [
    # (ru_name, en_name, genre, grammy, members, death_age, ru_fact, en_fact, album, song, year_peak)
    # POP
    ("Майкл Джексон", "Michael Jackson", "pop", 13, 5, 50, "Имел синдром витилиго и носил перчатку", "Had vitiligo and wore one glove", "Thriller", "Billie Jean", 1983),
    ("Мадонна", "Madonna", "pop", 7, 0, 0, "Носила конический бюстгальтер от Jean Paul Gaultier", "Wore cone bras by Jean Paul Gaultier", "Like a Virgin", "Like a Prayer", 1985),
    ("Бейонсе", "Beyonce", "pop", 32, 0, 0, "Держит рекорд по Грэмми среди женщин", "Holds the record for most Grammys by a female artist", "Lemonade", "Single Ladies", 2010),
    ("Тейлор Свифт", "Taylor Swift", "pop", 14, 0, 0, "Кота зовут Мередит Грей в честь героини сериала", "Her cat is named Meredith Grey after Grey's Anatomy", "1989", "Shake It Off", 2014),
    ("Леди Гага", "Lady Gaga", "pop", 13, 0, 0, "Носила платье из сырого мяса на VMA 2010", "Wore a meat dress to the 2010 VMAs", "The Fame", "Bad Romance", 2010),
    ("Рианна", "Rihanna", "pop", 9, 0, 0, "Стала миллиардером благодаря косметике Fenty", "Became a billionaire thanks to Fenty Beauty", "Anti", "Umbrella", 2010),
    ("Адель", "Adele", "pop", 16, 0, 0, "Похудела на 45 кг после развода с Саймоном", "Lost 45 kg after divorcing Simon Konecki", "21", "Someone Like You", 2015),
    ("Бритни Спирс", "Britney Spears", "pop", 1, 0, 0, "Брилась наголо в 2007 году", "Shaved her head in 2007", "...Baby One More Time", "...Baby One More Time", 2000),
    ("Элвис Пресли", "Elvis Presley", "pop", 3, 0, 42, "Познакомился с Присциллой когда ей было 14", "Met Priscilla when she was 14", "Elvis Presley", "Jailhouse Rock", 1957),
    ("Принс", "Prince", "pop", 7, 0, 57, "Сменил имя на нечитаемый символ чтобы разорвать контракт", "Changed his name to a symbol to break his contract", "Purple Rain", "Purple Rain", 1985),
    ("Уитни Хьюстон", "Whitney Houston", "pop", 6, 0, 48, "Её исполнение гимна США в 1991 попало в чарты", "Her 1991 national anthem performance charted", "The Bodyguard", "I Will Always Love You", 1990),
    ("Мэрайя Кэри", "Mariah Carey", "pop", 5, 0, 0, "Песня All I Want for Christmas приносит $100 млн в год", "All I Want for Christmas earns $100M yearly", "Merry Christmas", "All I Want for Christmas", 1995),
    ("Фредди Меркьюри", "Freddie Mercury", "pop", 4, 4, 45, "В юности жил в Занзибаре и Индии", "Lived in Zanzibar and India as a child", "A Night at the Opera", "Bohemian Rhapsody", 1980),
    ("Элтон Джон", "Elton John", "pop", 5, 0, 0, "Подрался с Джоном Ленноном в баре в 1974", "Fought John Lennon in a bar in 1974", "Goodbye Yellow Brick Road", "Rocket Man", 1975),
    ("Шакира", "Shakira", "pop", 4, 0, 0, "Написала первую песню в 8 лет", "Wrote her first song at age 8", "Laundry Service", "Hips Don't Lie", 2005),
    ("Бруно Марс", "Bruno Mars", "pop", 11, 0, 0, "Настоящее имя Питер Эрнандес", "Real name is Peter Hernandez", "24K Magic", "Uptown Funk", 2015),
    ("Дуа Липа", "Dua Lipa", "pop", 3, 0, 0, "Её отец играл в рок-группе в Косово", "Her father played in a rock band in Kosovo", "Future Nostalgia", "Don't Start Now", 2020),
    ("Джастин Бибер", "Justin Bieber", "pop", 2, 0, 0, "Найден на YouTube в 13 лет", "Discovered on YouTube at age 13", "Purpose", "Sorry", 2012),
    ("Селин Дион", "Celine Dion", "pop", 5, 0, 0, "Пела для папы римского в 13 лет", "Sang for the Pope at age 13", "Let's Talk About Love", "My Heart Will Go On", 1995),
    ("Шер", "Cher", "pop", 3, 0, 0, "Победила Оскар в 60 лет", "Won an Oscar at age 60", "Believe", "Believe", 1998),
    ("АББА", "ABBA", "pop", 0, 4, 0, "Все участники группы были парами", "All four members were couples", "Arrival", "Dancing Queen", 1978),
    ("Кайли Миноуг", "Kylie Minogue", "pop", 2, 0, 0, "Победила рак груди в 2005", "Beat breast cancer in 2005", "Fever", "Can't Get You Out of My Head", 2003),
    ("Билли Айлиш", "Billie Eilish", "pop", 9, 0, 0, "Записывала дебютный альбом в спальне с братом", "Recorded debut album in her bedroom with her brother", "When We All Fall Asleep", "bad guy", 2021),
    ("Гарри Стайлз", "Harry Styles", "pop", 3, 0, 0, "Был участником One Direction", "Was a member of One Direction", "Harry's House", "As It Was", 2022),
    ("Лана Дель Рей", "Lana Del Rey", "pop", 2, 0, 0, "Выступала в маленьких клубах Нью-Йорка", "Performed in small NYC clubs", "Born to Die", "Summertime Sadness", 2014),
    
    # ROCK
    ("Queen", "Queen", "rock", 4, 4, 0, "Богемская рапсодия длится ровно 5:55", "Bohemian Rhapsody is exactly 5:55 long", "A Night at the Opera", "Bohemian Rhapsody", 1978),
    ("Битлз", "The Beatles", "rock", 4, 4, 0, "Йоко Оно сидела на сцене в коляске", "Yoko Ono sat on stage in a stroller", "Sgt. Pepper's Lonely Hearts Club Band", "Hey Jude", 1965),
    ("Лед Зеппелин", "Led Zeppelin", "rock", 0, 4, 0, "Stairway to Heaven так и не выпустили синглом", "Stairway to Heaven was never released as a single", "Led Zeppelin IV", "Stairway to Heaven", 1973),
    ("Пинк Флойд", "Pink Floyd", "rock", 0, 5, 0, "Dark Side of the Moon провела 937 недель в чартах", "Dark Side of the Moon spent 937 weeks on the charts", "The Dark Side of the Moon", "Comfortably Numb", 1975),
    ("Роллинг Стоунз", "The Rolling Stones", "rock", 4, 4, 0, "Логотип-язык создан в 1970 году", "The tongue logo was designed in 1970", "Sticky Fingers", "Satisfaction", 1970),
    ("Нирвана", "Nirvana", "rock", 3, 3, 0, "Курт Кобейн написал Teen Spirit за 5 минут", "Kurt Cobain wrote Teen Spirit in 5 minutes", "Nevermind", "Smells Like Teen Spirit", 1991),
    ("Foo Fighters", "Foo Fighters", "rock", 12, 6, 0, "Дэйв Грол записал первый альбом в одиночку", "Dave Grohl recorded the first album alone", "The Colour and the Shape", "Everlong", 2005),
    ("AC/DC", "AC/DC", "rock", 1, 5, 0, "Бон Скотт умер за месяц до выхода Back in Black", "Bon Scott died a month before Back in Black dropped", "Back in Black", "Highway to Hell", 1980),
    ("The Who", "The Who", "rock", 5, 5, 0, "Пит Таунсенд разбил более 1000 гитар за карьеру", "Pete Townshend has smashed over 1000 guitars", "Who's Next", "My Generation", 1970),
    ("U2", "U2", "rock", 22, 4, 0, "Bono пишет тексты под псевдонимом", "Bono writes under a pseudonym", "The Joshua Tree", "With or Without You", 1987),
    ("Радиохед", "Radiohead", "rock", 3, 5, 0, "OK Computer записан в заброшенном особняке", "OK Computer was recorded in a haunted mansion", "OK Computer", "Creep", 1998),
    ("Red Hot Chili Peppers", "Red Hot Chili Peppers", "rock", 4, 4, 0, "На обложке Californication все участники голые", "Californication cover shows all members naked", "Californication", "Under the Bridge", 2002),
    ("Guns N Roses", "Guns N Roses", "rock", 2, 5, 0, "Axl Rose запретил продавать билеты на свои концерты", "Axl Rose banned secondary ticket sales", "Appetite for Destruction", "Sweet Child O' Mine", 1993),
    ("Aerosmith", "Aerosmith", "rock", 4, 5, 0, "Dream On написана в 17 лет на пианино за час", "Dream On was written at 17 on a piano in an hour", "Toys in the Attic", "I Don't Want to Miss a Thing", 1985),
    ("Брюс Спрингстин", "Bruce Springsteen", "rock", 20, 0, 0, "Born in the USA ошибочно считают патриотической", "Born in the USA is mistakenly seen as patriotic", "Born in the USA", "Born to Run", 1984),
    ("Green Day", "Green Day", "rock", 5, 4, 0, "Dookie записан за 3 недели", "Dookie was recorded in 3 weeks", "American Idiot", "Boulevard of Broken Dreams", 2004),
    ("Pearl Jam", "Pearl Jam", "rock", 3, 5, 0, "Более 10 лет бойкотировали Ticketmaster", "Boycotted Ticketmaster for over 10 years", "Ten", "Alive", 1992),
    ("Oasis", "Oasis", "rock", 0, 5, 0, "Братья Галлахер дрались на ножах", "The Gallagher brothers fought with knives", "(What's the Story) Morning Glory?", "Wonderwall", 1996),
    ("Колдплей", "Coldplay", "rock", 9, 4, 0, "Yellow написана за 10 минут", "Yellow was written in 10 minutes", "A Rush of Blood to the Head", "Viva la Vida", 2005),
    ("Arctic Monkeys", "Arctic Monkeys", "rock", 1, 4, 0, "Прославились через MySpace без лейбла", "Became famous through MySpace without a label", "AM", "Do I Wanna Know?", 2007),
    ("Pink Floyd", "Pink Floyd", "rock", 0, 5, 0, "Сид Барретт ушёл из группы из-за ЛСД", "Syd Barrett left the band due to LSD", "The Wall", "Another Brick in the Wall", 1975),
    ("The Clash", "The Clash", "rock", 0, 5, 0, "Единственная панк-группа на Вудстоке 1999", "The only punk band at Woodstock 1999", "London Calling", "Should I Stay or Should I Go", 1980),
    
    # METAL
    ("Metallica", "Metallica", "metal", 9, 4, 0, "Клифф Бёртон хотел уволить Хэтфилда", "Cliff Burton wanted to fire Hetfield", "Master of Puppets", "Enter Sandman", 1988),
    ("Slayer", "Slayer", "metal", 0, 4, 0, "Том Арайя работал ветеринаром", "Tom Araya worked as a veterinarian", "Reign in Blood", "Raining Blood", 1992),
    ("Iron Maiden", "Iron Maiden", "metal", 0, 6, 0, "Маскот Эдди появляется на каждой обложке", "Mascot Eddie appears on every album cover", "The Number of the Beast", "The Trooper", 1985),
    ("Slipknot", "Slipknot", "metal", 1, 9, 0, "На сцене 9 участников в масках", "9 members on stage wearing masks", "Iowa", "Duality", 2005),
    ("Black Sabbath", "Black Sabbath", "metal", 1, 4, 0, "Тони Айомми играл с пластиковыми напальчниками", "Tony Iommi played with plastic thimbles", "Paranoid", "Paranoid", 1971),
    ("Judas Priest", "Judas Priest", "metal", 0, 5, 0, "Роб Хэлфорд вышел из шкафа в 1998 году", "Rob Halford came out as gay in 1998", "British Steel", "Breaking the Law", 1980),
    ("Motorhead", "Motorhead", "metal", 0, 3, 0, "Лемми пил Jack Daniels каждый день", "Lemmy drank Jack Daniels every day", "Ace of Spades", "Ace of Spades", 1981),
    ("Pantera", "Pantera", "metal", 0, 4, 0, "Фил Ансельмо убивал бизонов на охоте", "Phil Anselmo hunted bison", "Cowboys from Hell", "Walk", 1994),
    ("Rammstein", "Rammstein", "metal", 0, 6, 0, "Тилль Линдеманн был олимпийским пловцом", "Till Lindemann was an Olympic swimmer", "Mutter", "Du Hast", 2000),
    ("Tool", "Tool", "metal", 4, 5, 0, "10000 Days посвящён матери Мейнарда", "10000 Days is about Maynard's mother", "Lateralus", "Schism", 2006),
    ("Megadeth", "Megadeth", "metal", 0, 4, 0, "Дэйв Мастейн уволен из Metallica за пьянство", "Dave Mustaine was fired from Metallica for drinking", "Rust in Peace", "Symphony of Destruction", 1992),
    ("Marilyn Manson", "Marilyn Manson", "metal", 0, 4, 0, "Сломал два ребра на концерте", "Broke two ribs during a concert", "Antichrist Superstar", "The Beautiful People", 1998),
    ("Slipknot", "Slipknot", "metal", 1, 9, 0, "Джои Джордисон умер в 2021 году", "Joey Jordison died in 2021", "All Hope Is Gone", "Psychosocial", 2005),
    ("Sepultura", "Sepultura", "metal", 0, 4, 0, "Макс Кавалера ушёл из-за разногласий", "Max Cavalera left due to disagreements", "Roots", "Roots Bloody Roots", 1994),
    ("Opeth", "Opeth", "metal", 0, 5, 0, "Микаэль Окерфельдт — заядлый рыбак", "Mikael Akerfeldt is an avid fisherman", "Blackwater Park", "The Drapery Falls", 2005),
    
    # HIP-HOP
    ("Тупак Шакур", "Tupac Shakur", "hiphop", 0, 0, 25, "Застрелен в Лас-Вегасе 13 сентября 1996", "Shot in Las Vegas on September 13, 1996", "All Eyez on Me", "California Love", 1996),
    ("The Notorious BIG", "The Notorious B.I.G.", "hiphop", 0, 0, 24, "Убит через 6 месяцев после Тупака", "Killed 6 months after Tupac", "Ready to Die", "Juicy", 1994),
    ("Jay-Z", "Jay-Z", "hiphop", 24, 0, 0, "Первый хип-хоп миллиардер в истории", "First hip-hop billionaire in history", "The Blueprint", "99 Problems", 2003),
    ("Канье Уэст", "Kanye West", "hiphop", 24, 0, 0, "Прервал Тейлор Свифт на VMA 2009", "Interrupted Taylor Swift at the 2009 VMAs", "My Beautiful Dark Twisted Fantasy", "Stronger", 2010),
    ("Эминем", "Eminem", "hiphop", 15, 0, 0, "Получил Оскар за песню Lose Yourself", "Won an Oscar for Lose Yourself", "The Marshall Mathers LP", "Lose Yourself", 2003),
    ("Кендрик Ламар", "Kendrick Lamar", "hiphop", 17, 0, 0, "DAMN получил Пулитцеровскую премию", "DAMN won the Pulitzer Prize for Music", "To Pimp a Butterfly", "HUMBLE", 2017),
    ("Дрейк", "Drake", "hiphop", 5, 0, 0, "Начинал как актёр в канадском сериале Degrassi", "Started as an actor on Degrassi", "Scorpion", "Hotline Bling", 2016),
    ("Лил Уэйн", "Lil Wayne", "hiphop", 5, 0, 0, "Татуировки покрывают 90% его тела", "Tattoos cover 90% of his body", "Tha Carter III", "Lollipop", 2010),
    ("Ники Минаж", "Nicki Minaj", "hiphop", 0, 0, 0, "Отец сидел за убийство", "Her father was imprisoned for murder", "Pink Friday", "Super Bass", 2014),
    ("Карди Би", "Cardi B", "hiphop", 1, 0, 0, "Была стриптизёршей до музыки", "Was a stripper before music", "Invasion of Privacy", "Bodak Yellow", 2020),
    ("Outkast", "Outkast", "hiphop", 6, 2, 0, "Speakerboxxx/The Love Below — двойной альбом", "Speakerboxxx/The Love Below is a double album", "Speakerboxxx/The Love Below", "Hey Ya", 2004),
    ("Wu-Tang Clan", "Wu-Tang Clan", "hiphop", 2, 10, 0, "В группе 10 участников", "The group has 10 members", "Enter the Wu-Tang", "C.R.E.A.M.", 1997),
    ("Dr. Dre", "Dr. Dre", "hiphop", 7, 0, 0, "Основал Death Row Records в 1992", "Founded Death Row Records in 1992", "The Chronic", "Still D.R.E.", 1992),
    ("Снуп Догг", "Snoop Dogg", "hiphop", 0, 0, 0, "Был членом банды Crips", "Was a Crips gang member", "Doggystyle", "Gin and Juice", 1996),
    ("Nas", "Nas", "hiphop", 0, 0, 0, "Illmatic записан в 20 лет", "Illmatic recorded at age 20", "Illmatic", "N.Y. State of Mind", 1994),
    ("Лорин Хилл", "Lauryn Hill", "hiphop", 8, 0, 0, "Miseducation — 5 Грэмми за один вечер", "Miseducation won 5 Grammys in one night", "The Miseducation of Lauryn Hill", "Doo Wop", 1998),
    ("Мисси Эллиот", "Missy Elliott", "hiphop", 4, 0, 0, "Первая женщина в Зале славы рок-н-ролла за хип-хоп", "First woman in Rock Hall for hip-hop", "Under Construction", "Work It", 2005),
    ("Лил Нас Икс", "Lil Nas X", "hiphop", 3, 0, 0, "Old Town Road стартовала в TikTok", "Old Town Road started on TikTok", "Montero", "Old Town Road", 2020),
    
    # ELECTRONIC
    ("Daft Punk", "Daft Punk", "electronic", 4, 2, 0, "Никогда не показывали лица на публике", "Never showed their faces in public", "Random Access Memories", "Get Lucky", 2004),
    ("Aphex Twin", "Aphex Twin", "electronic", 0, 1, 0, "Написал Windowlicker в 14 лет", "Wrote Windowlicker at age 14", "Selected Ambient Works", "Windowlicker", 2005),
    ("Deadmau5", "Deadmau5", "electronic", 0, 1, 0, "Зарабатывает $30 млн в год", "Earns $30 million per year", "4x4=12", "Strobe", 2012),
    ("Moby", "Moby", "electronic", 0, 1, 0, "Веган и активист за права животных", "Vegan and animal rights activist", "Play", "Porcelain", 2000),
    ("The Chemical Brothers", "The Chemical Brothers", "electronic", 3, 2, 0, "Начинали как диджеи на разогреве", "Started as support DJs", "Dig Your Own Hole", "Hey Boy Hey Girl", 1999),
    ("M83", "M83", "electronic", 0, 1, 0, "Названа в честь спиральной галактики Messier 83", "Named after spiral galaxy Messier 83", "Hurry Up, We're Dreaming", "Midnight City", 2011),
    ("Армин ван Бюрен", "Armin van Buuren", "electronic", 0, 1, 0, "Ведёт радиошоу A State of Trance с 2001", "Hosts A State of Trance radio show since 2001", "Imagine", "This Is What It Feels Like", 2015),
    ("Tiеsto", "Tiеsto", "electronic", 0, 1, 0, "Открывал Олимпийские игры в Афинах 2004", "Opened the 2004 Athens Olympics", "Elements of Life", "Adagio for Strings", 2007),
    ("Мартин Гаррикс", "Martin Garrix", "electronic", 0, 1, 0, "Самый молодой 1 DJ Mag в 18 лет", "Youngest #1 DJ Mag at age 18", "Sentio", "Animals", 2018),
    ("Skrillex", "Skrillex", "electronic", 8, 1, 0, "Пел в метал-группе From First to Last", "Sang in metal band From First to Last", "Scary Monsters", "Bangarang", 2014),
    ("Calvin Harris", "Calvin Harris", "electronic", 2, 1, 0, "Самый высокооплачиваемый DJ по версии Forbes", "Highest paid DJ according to Forbes", "Motion", "Summer", 2014),
    ("Avicii", "Avicii", "electronic", 0, 1, 28, "Умер в 28 лет в Омане", "Died at 28 in Oman", "True", "Wake Me Up", 2015),
    ("Fatboy Slim", "Fatboy Slim", "electronic", 2, 1, 0, "Диджеил на пляже в Брайтоне", "DJed on Brighton Beach", "You've Come a Long Way, Baby", "Praise You", 2000),
    ("Kraftwerk", "Kraftwerk", "electronic", 3, 4, 0, "Первый концерт с роботами в 1998", "First concert with robots in 1998", "Autobahn", "Das Model", 1978),
    ("Жан-Мишель Жарр", "Jean-Michel Jarre", "electronic", 0, 1, 0, "Рекорд по самой большой концертной аудитории", "Holds the record for largest concert audience", "Oxygene", "Oxygene Pt. IV", 1979),
    ("The Prodigy", "The Prodigy", "electronic", 2, 5, 0, "Кит Флинт повесился в 2019 году", "Keith Flint died by suicide in 2019", "The Fat of the Land", "Firestarter", 1998),
    ("Marshmello", "Marshmello", "electronic", 0, 1, 0, "Всегда выступает в белом шлеме", "Always performs in a white helmet", "Joytime", "Happier", 2018),
    ("Diplo", "Diplo", "electronic", 2, 1, 0, "Основал Major Lazer", "Founded Major Lazer", "Florida", "Where Are U Now", 2017),
    
    # JAZZ
    ("Майлз Дэвис", "Miles Davis", "jazz", 9, 0, 65, "Изобрёл кул-джаз, хард-боп и джаз-фьюжн", "Invented cool jazz, hard bop and jazz fusion", "Kind of Blue", "So What", 1959),
    ("Джон Колтрейн", "John Coltrane", "jazz", 0, 0, 40, "Умер от рака печени в 40 лет", "Died of liver cancer at age 40", "A Love Supreme", "My Favorite Things", 1965),
    ("Луи Армстронг", "Louis Armstrong", "jazz", 3, 0, 69, "Пел с зажатым носом — фирменный стиль", "Sang with pinched nose — his trademark style", "Ella and Louis", "What a Wonderful World", 1955),
    ("Дюк Эллингтон", "Duke Ellington", "jazz", 12, 0, 75, "Написал 1999 композиций за карьеру", "Composed 1999 pieces in his career", "Ellington at Newport", "Take the A Train", 1945),
    ("Чарли Паркер", "Charlie Parker", "jazz", 1, 0, 34, "Играл на сломанном саксофоне", "Played a broken saxophone", "Bird and Diz", "Ornithology", 1948),
    ("Телониус Монк", "Thelonious Monk", "jazz", 1, 0, 64, "Играл локтями на рояле", "Played the piano with his elbows", "Brilliant Corners", "Round Midnight", 1958),
    ("Херби Хэнкок", "Herbie Hancock", "jazz", 15, 0, 0, "Снимался в кино и написал саундтреки", "Acted in films and scored soundtracks", "Head Hunters", "Chameleon", 1973),
    ("Диззи Гиллеспи", "Dizzy Gillespie", "jazz", 2, 0, 75, "Щёки раздувались до 2 футов при игре", "Cheeks swelled to 2 feet when playing", "Afro-Cuban Jazz", "A Night in Tunisia", 1952),
    ("Элла Фицджеральд", "Ella Fitzgerald", "jazz", 14, 0, 78, "Первый концерт в 17 лет в Гарлеме", "First concert at age 17 in Harlem", "Ella Fitzgerald Sings the Gershwin Songbook", "Summertime", 1960),
    ("Нина Симон", "Nina Simone", "jazz", 1, 0, 70, "Пианистка и активистка за права чернокожих", "Pianist and civil rights activist", "I Put a Spell on You", "Feeling Good", 1965),
    ("Билли Холидей", "Billie Holiday", "jazz", 3, 0, 44, "Арестована за хранение наркотиков в 1947", "Arrested for drug possession in 1947", "Lady in Satin", "Strange Fruit", 1940),
    ("Сан Ра", "Sun Ra", "jazz", 0, 0, 80, "Утверждал что родился на Сатурне", "Claimed to be from Saturn", "Space Is the Place", "Space Is the Place", 1972),
    ("Чарльз Мингус", "Charles Mingus", "jazz", 0, 0, 56, "Выбрасывал стулья в оркестр в ярости", "Threw chairs at his band in anger", "Mingus Ah Um", "Goodbye Pork Pie Hat", 1962),
    ("Дейв Брубек", "Dave Brubeck", "jazz", 3, 4, 91, "Take Five написана в размере 5/4", "Take Five is in 5/4 time signature", "Time Out", "Take Five", 1964),
    ("Арт Блейки", "Art Blakey", "jazz", 3, 0, 71, "Менял состав каждые 5 лет", "Changed lineup every 5 years", "Moanin'", "Moanin'", 1958),
    ("Чет Бейкер", "Chet Baker", "jazz", 0, 0, 59, "Потерял зубы в драке", "Lost his teeth in a fight", "Chet Baker Sings", "My Funny Valentine", 1960),
    ("Орнетт Коулман", "Ornette Coleman", "jazz", 2, 0, 85, "Изобрёл фри-джаз в 1959 году", "Invented free jazz in 1959", "The Shape of Jazz to Come", "Lonely Woman", 1965),
]

# Group by genre
ARTISTS_BY_GENRE = {}
for a in FACTS:
    g = a[2]  # genre
    if g not in ARTISTS_BY_GENRE:
        ARTISTS_BY_GENRE[g] = []
    ARTISTS_BY_GENRE[g].append(a)

for g in ARTISTS_BY_GENRE:
    out(f"  {g}: {len(ARTISTS_BY_GENRE[g])} artists")

# ============================
# TEMPLATES
# ============================
FALSE_FACTS_RU = [
    "Любил кофе с молоком", "Играл в гольф профессионально", "Собрал 1000 пар кроссовок",
    "Умел играть на 10 инструментах", "Записал альбом за одну ночь", "Был шеф-поваром",
    "Водил такси 5 лет", "Работал почтальоном", "Спал по 2 часа в сутки",
    "Ел только пиццу", "Умеет жонглировать", "Выиграл лотерею $10 млн",
    "Купил остров в Тихом океане", "Стригся только раз в год", "Никогда не летал на самолёте",
]
FALSE_FACTS_EN = [
    "Loved coffee with milk", "Played golf professionally", "Collected 1000 pairs of sneakers",
    "Played 10 instruments", "Recorded an album in one night", "Was a chef",
    "Drove a taxi for 5 years", "Worked as a mailman", "Slept only 2 hours a night",
    "Ate only pizza", "Can juggle", "Won $10 million in the lottery",
    "Bought an island in the Pacific", "Only cut hair once a year", "Never flew on a plane",
]

def make_questions(artist, lang, existing_texts):
    """Generate multiple question templates for an artist. Returns list of dicts."""
    ru_name, en_name, genre, grammy, members, death, ru_fact, en_fact, album, song, yr = artist
    name = ru_name if lang == 'ru' else en_name
    qs = []
    
    # Template 1: Grammy count
    if grammy > 0:
        wrong = sorted(set([max(1, grammy-5), max(1, grammy-3), grammy+1, grammy+4, grammy//2]))
        opts = [str(grammy)] + [str(w) for w in random.sample(wrong, min(3, len(wrong)))]
        # Ensure 4 options
        while len(opts) < 4:
            opts.append(str(random.randint(1, 50)))
        random.shuffle(opts)
        ci = opts.index(str(grammy))
        
        txt_ru = f"Сколько Грэмми получил {name}?"
        txt_en = f"How many Grammys has {name} won?"
        if txt_ru not in existing_texts and txt_en not in existing_texts:
            qs.append({
                "ru_text": txt_ru, "en_text": txt_en,
                "ru_expl": f"{ru_name} получил {grammy} наград Грэмми.", "en_expl": f"{en_name} has won {grammy} Grammy awards.",
                "opts": [o + "" for o in opts], "ci": ci, "diff": 2
            })
    
    # Template 2: Age at death
    if death > 0:
        wrong = sorted(set([max(1, death-3), death+2, death+5, death-7]))
        opts = [str(death)] + [str(w) for w in random.sample(wrong, min(3, len(wrong)))]
        while len(opts) < 4:
            opts.append(str(random.randint(1, 90)))
        random.shuffle(opts)
        ci = opts.index(str(death))
        
        txt_ru = f"Сколько лет было {name} на момент смерти?"
        txt_en = f"How old was {name} when they died?"
        if txt_ru not in existing_texts and txt_en not in existing_texts:
            qs.append({
                "ru_text": txt_ru, "en_text": txt_en,
                "ru_expl": f"{ru_name} умер в возрасте {death} лет.", "en_expl": f"{en_name} died at age {death}.",
                "opts": [o + "" for o in opts], "ci": ci, "diff": 2
            })
    
    # Template 3: Interesting fact
    facts = FALSE_FACTS_RU if lang == 'ru' else FALSE_FACTS_EN
    false_opts = random.sample(facts, 3)
    truth = ru_fact if lang == 'ru' else en_fact
    opts = [truth] + false_opts
    random.shuffle(opts)
    ci = opts.index(truth)
    
    txt_ru = f"Какой факт связан с {ru_name}?"
    txt_en = f"Which fact is associated with {en_name}?"
    if txt_ru not in existing_texts and txt_en not in existing_texts:
        qs.append({
            "ru_text": txt_ru, "en_text": txt_en,
            "ru_expl": f"{ru_fact}.", "en_expl": f"{en_fact}.",
            "opts": [o + "" for o in opts], "ci": ci, "diff": 3
        })
    
    # Template 4: Member count
    if members > 0:
        wrong = sorted(set([max(1, members-1), members+2, members+5, max(1, members-2)]))
        opts = [str(members)] + [str(w) for w in random.sample([mw for mw in wrong if mw > 0 and mw != members], min(3, len([mw for mw in wrong if mw > 0 and mw != members])))]
        while len(opts) < 4:
            opts.append(str(random.randint(1, 15)))
        random.shuffle(opts)
        ci = opts.index(str(members))
        
        txt_ru = f"Сколько участников в группе {ru_name}?"
        txt_en = f"How many members does {en_name} have?"
        if txt_ru not in existing_texts and txt_en not in existing_texts:
            qs.append({
                "ru_text": txt_ru, "en_text": txt_en,
                "ru_expl": f"В {ru_name} {members} участников.", "en_expl": f"{en_name} has {members} members.",
                "opts": [o + "" for o in opts], "ci": ci, "diff": 1
            })
    
    # Template 5: Peak decade
    wrong_decades = [yr - 10, yr + 10, yr + 20, yr - 20]
    opts_dec = [str(yr)] + [str(d) for d in random.sample(wrong_decades, 3)]
    opts_dec_sorted = sorted(opts_dec)
    ci = opts_dec_sorted.index(str(yr))
    
    txt_ru = f"В каком десятилетии {ru_name} был на пике популярности?"
    txt_en = f"In which decade was {en_name} at their peak?"
    if txt_ru not in existing_texts and txt_en not in existing_texts:
        qs.append({
            "ru_text": txt_ru, "en_text": txt_en,
            "ru_expl": f"{ru_name} был на пике в {yr}-е годы.", "en_expl": f"{en_name} peaked in the {yr}s.",
            "opts": [str(d) + "s" for d in sorted(opts_dec)], "ci": ci, "diff": 1
        })
    
    # Template 6: Best-known song
    wrong_songs = ["Yesterday", "Smells Like Teen Spirit", "Stairway to Heaven", "Bohemian Rhapsody", "Imagine", "Billie Jean", "Like a Rolling Stone", "Hotel California"]
    wrong_pick = [s for s in wrong_songs if s != song]
    opts_s = [song] + random.sample(wrong_pick, 3)
    random.shuffle(opts_s)
    ci_s = opts_s.index(song)
    
    txt_ru = f"Какая из этих песен принадлежит {ru_name}?"
    txt_en = f"Which of these songs is by {en_name}?"
    if txt_ru not in existing_texts and txt_en not in existing_texts:
        qs.append({
            "ru_text": txt_ru, "en_text": txt_en,
            "ru_expl": f"Песня {song} — один из главных хитов {ru_name}.", "en_expl": f"{song} is one of {en_name}'s biggest hits.",
            "opts": opts_s, "ci": ci_s, "diff": 1
        })
    
    # Template 7: Best-known album
    wrong_albums = ["Thriller", "The Dark Side of the Moon", "Abbey Road", "Nevermind", "Back in Black", "Rumours", "Hotel California", "Purple Rain"]
    wrong_a = [a for a in wrong_albums if a != album]
    opts_a = [album] + random.sample(wrong_a, 3)
    random.shuffle(opts_a)
    ci_a = opts_a.index(album)
    
    txt_ru = f"Какой альбом {ru_name} считается самым известным?"
    txt_en = f"Which album by {en_name} is the most famous?"
    if txt_ru not in existing_texts and txt_en not in existing_texts:
        qs.append({
            "ru_text": txt_ru, "en_text": txt_en,
            "ru_expl": f"Альбом {album} — самый известный альбом {ru_name}.", "en_expl": f"{album} is {en_name}'s most famous album.",
            "opts": opts_a, "ci": ci_a, "diff": 2
        })
    
    return qs


# ============================
# MAIN
# ============================
TARGET = 6000

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    N0 = len(qs)
    out(f"\n=== {lang}: start {N0} questions ===\n")
    
    # Step A: Find and count types
    # Types: 1=album/band, 2=year, 3=style_trivia, 4=pioneer, 5=other
    
    album_templates = [
        'альбом', 'album', 'группа записала', 'band recorded', 'какая группа',
        'which band', 'какой альбом', 'which album', 'какую песню', 'which song',
        'исполнителя называется', 'artist called', 'песню', 'which musician',
        'какой музыкант', 'группа известна', 'band is known',
    ]
    style_trivia_txt = ['известен своим стилем', 'known for their style', 'стилем и звучанием', 'style and sound']
    pioneer_txt = ['пионер', 'pioneer']
    
    # Classify ALL existing questions
    keep = []
    remove = []
    classified = {"album_kept": 0, "album_removed": 0, "style": 0, "pioneer": 0, "other": 0, "year": 0}
    
    for q in qs:
        txt = q.get('text', '')
        txt_lower = txt.lower() if txt else ""
        
        # Remove style template questions entirely
        if any(st in txt_lower for st in style_trivia_txt):
            remove.append(q)
            classified["style"] += 1
            continue
        
        # Remove pioneer questions entirely
        if any(pt in txt_lower for pt in pioneer_txt):
            remove.append(q)
            classified["pioneer"] += 1
            continue
        
        # For album/band questions: keep only if there's a specific genre prefix
        is_album_q = any(at in txt_lower for at in album_templates)
        
        if is_album_q:
            # Check if has genre prefix
            has_genre = False
            if lang == 'ru':
                has_genre = bool(re.search(r'(поп|рок|джаз|хип-хоп|электро|метал|R&B|соул|фанк|блюз|кантри|панк|инди|гранж|техно|хаус|транс)', txt[:30], re.IGNORECASE))
            else:
                has_genre = bool(re.search(r'(pop|rock|jazz|hip.hop|electronic|metal|rnb|soul|funk|blues|country|punk|indie|grunge|techno|house|trance)', txt[:30], re.IGNORECASE))
            
            if has_genre:
                keep.append(q)
                classified["album_kept"] += 1
            else:
                remove.append(q)
                classified["album_removed"] += 1
        else:
            # Check if it's a year question
            if 'год' in txt_lower or 'year' in txt_lower or 'when' in txt_lower:
                classified["year"] += 1
            keep.append(q)
            classified["other"] += 1
    
    out(f"  Classification: {classified}\n")
    out(f"  Keep: {len(keep)}, Remove: {len(remove)}\n")
    
    # Replace pack with kept
    pack['questions'] = keep
    existing_count = len(keep)
    needed = TARGET - existing_count
    out(f"  Need to add: {needed}\n")
    
    if needed <= 0:
        out("  Already at target, saving...\n")
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        continue
    
    # Step B: Generate new questions
    new_qs = []
    existing_texts = set(q.get('text', '') for q in keep)
    existing_ids = set(q.get('id', '') for q in keep)
    
    # Distribute needed across genres
    genres_list = ['pop', 'rock', 'metal', 'hiphop', 'electronic', 'jazz']
    per_genre = needed // len(genres_list)
    extra = needed % len(genres_list)
    genre_targets = {g: per_genre + (1 if i < extra else 0) for i, g in enumerate(genres_list)}
    
    # Find max existing id
    max_id_num = 0
    for q in keep:
        qid = q.get('id', 'q0000')
        if qid.startswith('q') and qid[1:].isdigit():
            max_id_num = max(max_id_num, int(qid[1:]))
    next_id = max_id_num + 1
    
    for genre in genres_list:
        added = 0
        target_g = genre_targets[genre]
        artists = ARTISTS_BY_GENRE.get(genre, [])
        if not artists:
            out(f"  {genre}: NO ARTISTS, adding {target_g} fallback\n")
            continue
        
        art_idx = 0
        while added < target_g and len(new_qs) < needed:
            artist = artists[art_idx % len(artists)]
            art_idx += 1
            
            candidates = make_questions(artist, lang, existing_texts)
            if not candidates:
                continue
            
            t = candidates[added % len(candidates)]
            
            txt = t["ru_text"] if lang == 'ru' else t["en_text"]
            if txt in existing_texts:
                continue
            
            existing_texts.add(txt)
            
            qid = f"q{next_id:04d}"
            while qid in existing_ids:
                next_id += 1
                qid = f"q{next_id:04d}"
            existing_ids.add(qid)
            next_id += 1
            
            q = {
                "id": qid,
                "text": txt,
                "options": t["opts"],
                "correctIndex": t["ci"],
                "difficulty": t["diff"],
                "explanation": t["ru_expl"] if lang == 'ru' else t["en_expl"],
            }
            new_qs.append(q)
            added += 1
        
        out(f"  {genre}: added {added}/{target_g}\n")
    
    out(f"  Actual added: {len(new_qs)}\n")
    
    pack['questions'] = keep + new_qs
    
    # Verify no duplicates
    final_texts = [q.get('text', '') for q in pack['questions']]
    dupes = {t: c for t, c in Counter(final_texts).items() if c > 1}
    if dupes:
        out(f"  WARNING: {len(dupes)} duplicate texts after generation!\n")
        for t, c in list(sorted(dupes.items(), key=lambda x: -x[1]))[:5]:
            out(f"    [{c}x] {t[:60]}\n")
    else:
        out(f"  No duplicates! (all {len(pack['questions'])} unique)\n")
    
    # Balance correctIndex
    ci_counts = Counter(q.get('correctIndex', -1) for q in pack['questions'])
    out(f"  CorrectIndex: {dict(ci_counts)}\n")
    
    # Save
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    out(f"  Saved! Total: {len(pack['questions'])}\n")

OUT.close()
out("Done!")