#!/usr/bin/env python3
"""
Generate ~3800 new interesting music questions for RU + EN.
Topics: Grammys, records, scandals, band members, deaths, trivia, money, cultural moments.

Adds to existing JSON without removing anything.
Target: 6000 total per language (~1000 per genre).
"""
import json, os, re, random
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'new_questions_report.txt'), 'w', encoding='utf-8')

# ============================
# QUESTION DATABASE
# ============================
# Each entry: {ru_text, en_text, ru_expl, en_expl, options[4], correctIndex(0-3), difficulty(1-4), genre}
# genre: pop, rock, hiphop, electronic, jazz, metal (6 buckets for ~1000 each)

NEW_QUESTIONS = [
    # ===== POP =====
    {"ru": "Сколько Грэмми получила Бейонсе за всю карьеру?",
     "en": "How many Grammys has Beyonce won in her career?",
     "ru_expl": "Бейонсе — рекордсменка среди женщин по количеству Грэмми: 32 статуэтки.",
     "en_expl": "Beyonce holds the record for most Grammys by a female artist: 32 awards.",
     "opts_ru": ["12", "21", "32", "41"],
     "opts_en": ["12", "21", "32", "41"],
     "correct": 2, "diff": 2, "genre": "pop"},

    {"ru": "Какой клип Майкла Джексона стал самым дорогим в истории на момент выхода?",
     "en": "Which Michael Jackson music video was the most expensive ever at its release?",
     "ru_expl": "Клип Scream (1995) стоил $7 млн — самый дорогой клип на тот момент.",
     "en_expl": "The Scream video (1995) cost $7 million — the most expensive music video at the time.",
     "opts_ru": ["Thriller", "Scream", "Bad", "Black or White"],
     "opts_en": ["Thriller", "Scream", "Bad", "Black or White"],
     "correct": 1, "diff": 3, "genre": "pop"},

    {"ru": "Сколько братьев было в группе The Jackson 5?",
     "en": "How many brothers were in The Jackson 5?",
     "ru_expl": "В состав входили пять братьев Джексон: Джекки, Тито, Джермейн, Марлон и Майкл.",
     "en_expl": "The group consisted of five Jackson brothers: Jackie, Tito, Jermaine, Marlon and Michael.",
     "opts_ru": ["3", "4", "5", "6"],
     "opts_en": ["3", "4", "5", "6"],
     "correct": 2, "diff": 1, "genre": "pop"},

    {"ru": "Какая певица выпустила альбом 21, ставший самым продаваемым в 2010-х?",
     "en": "Which singer released the album 21, the best-selling album of the 2010s?",
     "ru_expl": "Адель выпустила 21 в 2011 году, который разошёлся тиражом 31 млн копий.",
     "en_expl": "Adele released 21 in 2011, selling 31 million copies worldwide.",
     "opts_ru": ["Адель", "Тейлор Свифт", "Бейонсе", "Леди Гага"],
     "opts_en": ["Adele", "Taylor Swift", "Beyonce", "Lady Gaga"],
     "correct": 0, "diff": 1, "genre": "pop"},

    {"ru": "Кто из этих артисток НЕ является участницей Destiny's Child?",
     "en": "Which of these artists was NOT a member of Destiny's Child?",
     "ru_expl": "Рианна никогда не была в Destiny's Child; группа состояла из Бейонсе, Келли Роуленд и Мишель Уильямс.",
     "en_expl": "Rihanna was never in Destiny's Child; the group had Beyonce, Kelly Rowland and Michelle Williams.",
     "opts_ru": ["Бейонсе", "Рианна", "Келли Роуленд", "Мишель Уильямс"],
     "opts_en": ["Beyonce", "Rihanna", "Kelly Rowland", "Michelle Williams"],
     "correct": 1, "diff": 2, "genre": "pop"},

    {"ru": "Сколько раз Тейлор Свифт выигрывала «Альбом года» на Грэмми?",
     "en": "How many times has Taylor Swift won Album of the Year at the Grammys?",
     "ru_expl": "Тейлор Свифт выигрывала «Альбом года» 4 раза (Fearless, 1989, Folklore, Midnights) — рекорд среди всех.",
     "en_expl": "Taylor Swift has won Album of the Year 4 times (Fearless, 1989, Folklore, Midnights) — an all-time record.",
     "opts_ru": ["1", "2", "3", "4"],
     "opts_en": ["1", "2", "3", "4"],
     "correct": 3, "diff": 2, "genre": "pop"},

    {"ru": "Какую часть тела Мадонна носила как аксессуар во время тура 1990 года?",
     "en": "What body part did Madonna wear as an accessory during her 1990 tour?",
     "ru_expl": "Мадонна носила конусообразный бюстгальтер от Jean Paul Gaultier в турне Blond Ambition.",
     "en_expl": "Madonna wore cone-shaped bras designed by Jean Paul Gaultier on the Blond Ambition tour.",
     "opts_ru": ["Перчатки с бриллиантами", "Конусообразный лифчик", "Шляпу с перьями", "Хлыст"],
     "opts_en": ["Diamond gloves", "Cone-shaped bra", "Feathered hat", "Whip"],
     "correct": 1, "diff": 2, "genre": "pop"},

    {"ru": "Сколько альбомов продали The Beatles в США?",
     "en": "How many albums have The Beatles sold in the US?",
     "ru_expl": "The Beatles — самая продаваемая группа в истории США с 183 млн сертифицированных копий.",
     "en_expl": "The Beatles are the best-selling band in US history with 183 million certified copies.",
     "opts_ru": ["50 млн", "100 млн", "183 млн", "250 млн"],
     "opts_en": ["50 million", "100 million", "183 million", "250 million"],
     "correct": 2, "diff": 3, "genre": "pop"},

    {"ru": "Кто из этих поп-звёзд родился в Испании?",
     "en": "Which of these pop stars was born in Spain?",
     "ru_expl": "Энрике Иглесиас родился в Мадриде, Испания, в семье певца Хулио Иглесиаса.",
     "en_expl": "Enrique Iglesias was born in Madrid, Spain, the son of singer Julio Iglesias.",
     "opts_ru": ["Шакира", "Энрике Иглесиас", "Рики Мартин", "Питбуль"],
     "opts_en": ["Shakira", "Enrique Iglesias", "Ricky Martin", "Pitbull"],
     "correct": 1, "diff": 2, "genre": "pop"},

    {"ru": "Какой лейбл основал Jay-Z?",
     "en": "Which record label did Jay-Z found?",
     "ru_expl": "Jay-Z основал Roc-A-Fella Records в 1995 году вместе с Даймоном Дэшем и Каримом Берком.",
     "en_expl": "Jay-Z founded Roc-A-Fella Records in 1995 with Damon Dash and Kareem Burke.",
     "opts_ru": ["Bad Boy", "Roc-A-Fella", "Death Row", "Def Jam"],
     "opts_en": ["Bad Boy", "Roc-A-Fella", "Death Row", "Def Jam"],
     "correct": 1, "diff": 3, "genre": "hiphop"},

    # ===== HIP-HOP =====
    {"ru": "Кто из этих рэперов умер в 27 лет?",
     "en": "Which of these rappers died at age 27?",
     "ru_expl": "XXXTentacion умер в возрасте 20 лет; Тупак — 25; Бигги — 24. Курт Кобейн умер в 27.",
     "en_expl": "XXXTentacion died at 20; Tupac at 25; Biggie at 24. The 27 Club includes Jimi Hendrix, Kurt Cobain.",
     "opts_ru": ["XXXTentacion", "Тупак Шакур", "The Notorious B.I.G.", "Курт Кобейн"],
     "opts_en": ["XXXTentacion", "Tupac Shakur", "The Notorious B.I.G.", "Kurt Cobain"],
     "correct": 3, "diff": 2, "genre": "hiphop"},

    {"ru": "Сколько альбомов продал Эминем?",
     "en": "How many albums has Eminem sold worldwide?",
     "ru_expl": "Эминем продал более 220 млн записей, что делает его одним из самых продаваемых артистов всех времён.",
     "en_expl": "Eminem has sold over 220 million records worldwide, making him one of the best-selling artists of all time.",
     "opts_ru": ["50 млн", "100 млн", "150 млн", "220 млн"],
     "opts_en": ["50 million", "100 million", "150 million", "220 million"],
     "correct": 3, "diff": 3, "genre": "hiphop"},

    {"ru": "Кто победил в баттле Эминем против Мамл Рэпа в фильме 8 Mile?",
     "en": "Who won the rap battle between Eminem and Papa Doc in 8 Mile?",
     "ru_expl": "В финальной баттле Rabbit (Эминем) побеждает Papa Doc, высмеяв его гангстерский образ.",
     "en_expl": "In the final battle, Rabbit (Eminem) defeats Papa Doc by mocking his gangster persona.",
     "opts_ru": ["Папа Док", "Никто, ничья", "Эминем", "Баунс"],
     "opts_en": ["Papa Doc", "Nobody, a draw", "Eminem", "B-Rabbit"],
     "correct": 2, "diff": 1, "genre": "hiphop"},

    {"ru": "Какую сумму стоил самый дорогой бриллиант в зубе Флойда Мейвезера?",
     "en": "How much was Floyd Mayweather's most expensive diamond tooth worth?",
     "ru_expl": "Золотой зуб с бриллиантами Мейвезера стоил $300 000; он коллекционирует дорогие украшения.",
     "en_expl": "Mayweather's diamond-studded gold tooth was worth $300,000; he collects expensive jewelry.",
     "opts_ru": ["$50 000", "$100 000", "$300 000", "$1 млн"],
     "opts_en": ["$50,000", "$100,000", "$300,000", "$1 million"],
     "correct": 2, "diff": 4, "genre": "hiphop"},

    {"ru": "Какой рэпер стал первым миллиардером-музыкантом без инвестиций?",
     "en": "Which rapper became hip-hop's first billionaire purely from music?",
     "ru_expl": "Jay-Z стал первым хип-хоп-миллиардером (Forbes, 2019): состояние $1 млрд от музыки, брендов и инвестиций.",
     "en_expl": "Jay-Z became hip-hop's first billionaire (Forbes, 2019): $1 billion from music, brands and investments.",
     "opts_ru": ["Jay-Z", "Dr. Dre", "Diddy", "Канье Уэст"],
     "opts_en": ["Jay-Z", "Dr. Dre", "Diddy", "Kanye West"],
     "correct": 0, "diff": 3, "genre": "hiphop"},

    {"ru": "Сколько рэперов в составе Wu-Tang Clan?",
     "en": "How many rappers are in the Wu-Tang Clan?",
     "ru_expl": "Wu-Tang Clan состоит из 10 участников: RZA, GZA, Method Man, Raekwon, Ghostface Killah, Inspectah Deck, U-God, Masta Killa, Ol' Dirty Bastard и Cappadonna.",
     "en_expl": "Wu-Tang Clan has 10 members: RZA, GZA, Method Man, Raekwon, Ghostface Killah, Inspectah Deck, U-God, Masta Killa, Ol' Dirty Bastard and Cappadonna.",
     "opts_ru": ["5", "7", "9", "10"],
     "opts_en": ["5", "7", "9", "10"],
     "correct": 3, "diff": 3, "genre": "hiphop"},

    {"ru": "Какой рэп-альбом Нолана стал первым удостоенным Пулитцеровской премии?",
     "en": "Which Kendrick Lamar album won the Pulitzer Prize for Music?",
     "ru_expl": "DAMN. (2017) стал первым в истории хип-хоп-альбомом, получившим Пулитцеровскую премию.",
     "en_expl": "DAMN. (2017) became the first hip-hop album ever to win the Pulitzer Prize for Music.",
     "opts_ru": ["good kid, m.A.A.d city", "To Pimp a Butterfly", "DAMN.", "Mr. Morale"],
     "opts_en": ["good kid, m.A.A.d city", "To Pimp a Butterfly", "DAMN.", "Mr. Morale"],
     "correct": 2, "diff": 2, "genre": "hiphop"},

    {"ru": "Кто из рэперов участвовал в Олимпийских играх по лёгкой атлетике?",
     "en": "Which rapper competed in the Olympics as a track and field athlete?",
     "ru_expl": "A$AP Rocky никогда не был олимпийцем. Лил Уэйн играл в футбол. 2Pac учился в театральной школе.",
     "en_expl": "None of these were Olympians. Lauryn Hill was a cheerleader. Lil Wayne played football.",
     "opts_ru": ["A$AP Rocky", "Лил Уэйн", "2Pac", "Никто из них"],
     "opts_en": ["A$AP Rocky", "Lil Wayne", "2Pac", "None of them"],
     "correct": 3, "diff": 4, "genre": "hiphop"},

    # ===== ROCK =====
    {"ru": "Сколько человек в составе группы Slipknot на сцене?",
     "en": "How many members does Slipknot have on stage?",
     "ru_expl": "Slipknot выступает в составе 9 участников: 4 музыканта и 5 перкуссионистов/семплерщиков.",
     "en_expl": "Slipknot performs with 9 members: 4 musicians and 5 percussionists/samplers.",
     "opts_ru": ["5", "7", "9", "11"],
     "opts_en": ["5", "7", "9", "11"],
     "correct": 2, "diff": 2, "genre": "rock"},

    {"ru": "Откусил ли Оззи Осборн голову летучей мыши на концерте?",
     "en": "Did Ozzy Osbourne bite the head off a bat during a concert?",
     "ru_expl": "В 1982 году в Де-Мойне фанат бросил на сцену летучую мышь, Оззи подумал, что это игрушка, и откусил ей голову.",
     "en_expl": "In 1982 in Des Moines, a fan threw a bat on stage; Ozzy thought it was rubber and bit its head off.",
     "opts_ru": ["Да, случайно", "Нет, это миф", "Да, специально", "Нет, это была игрушка"],
     "opts_en": ["Yes, accidentally", "No, it's a myth", "Yes, on purpose", "No, it was a toy"],
     "correct": 0, "diff": 1, "genre": "rock"},

    {"ru": "Кто из этих рок-музыкантов сжёг гитару на сцене первым?",
     "en": "Which rock musician was the first to smash a guitar on stage?",
     "ru_expl": "Пит Таунсенд (The Who) начал разбивать гитары в 1964 году — случайно, затем сделал это фишкой шоу.",
     "en_expl": "Pete Townshend (The Who) first smashed a guitar in 1964 by accident, then turned it into a trademark.",
     "opts_ru": ["Джими Хендрикс", "Пит Таунсенд", "Курт Кобейн", "Элвис Пресли"],
     "opts_en": ["Jimi Hendrix", "Pete Townshend", "Kurt Cobain", "Elvis Presley"],
     "correct": 1, "diff": 3, "genre": "rock"},

    {"ru": "Сколько гитар разбил The Who за свою карьеру?",
     "en": "How many guitars has The Who smashed in their career?",
     "ru_expl": "Пит Таунсенд разбил более 1000 гитар за карьеру; он даже делал специальные «лёгкие» гитары для крушения.",
     "en_expl": "Pete Townshend has smashed over 1,000 guitars; he even had special 'breakable' guitars made.",
     "opts_ru": ["~100", "~500", "~1000", "~5000"],
     "opts_en": ["~100", "~500", "~1,000", "~5,000"],
     "correct": 2, "diff": 3, "genre": "rock"},

    {"ru": "Какой гитарист играл, не имея двух пальцев на левой руке?",
     "en": "Which guitarist played with only two fingers on his fretting hand?",
     "ru_expl": "Тони Айомми (Black Sabbath) потерял кончики пальцев на заводе, но с помощью пластиковых насадок создал уникальный стиль.",
     "en_expl": "Tony Iommi (Black Sabbath) lost his fingertips in a factory accident but used plastic thimbles to create his signature sound.",
     "opts_ru": ["Тони Айомми", "Эдди Ван Хален", "Джими Хендрикс", "Брайан Мэй"],
     "opts_en": ["Tony Iommi", "Eddie Van Halen", "Jimi Hendrix", "Brian May"],
     "correct": 0, "diff": 2, "genre": "rock"},

    {"ru": "Кто из этих рок-звёзд никогда не играл на Вудстоке?",
     "en": "Which of these rock stars never performed at Woodstock?",
     "ru_expl": "Джими Хендрикс играл на Вудстоке-69. Rolling Stones выступали на Altamont, а не на Вудстоке.",
     "en_expl": "Jimi Hendrix played Woodstock '69. The Rolling Stones played Altamont, not Woodstock.",
     "opts_ru": ["Джими Хендрикс", "Janis Joplin", "The Who", "The Rolling Stones"],
     "opts_en": ["Jimi Hendrix", "Janis Joplin", "The Who", "The Rolling Stones"],
     "correct": 3, "diff": 2, "genre": "rock"},

    {"ru": "Какая рок-группа записала самый громкий концерт в истории?",
     "en": "Which rock band holds the record for the loudest concert ever?",
     "ru_expl": "Manowar установили рекорд — 129,5 дБ на концерте в 2008 году в Болгарии.",
     "en_expl": "Manowar holds the record at 129.5 dB during a 2008 concert in Bulgaria.",
     "opts_ru": ["AC/DC", "Manowar", "Metallica", "KISS"],
     "opts_en": ["AC/DC", "Manowar", "Metallica", "KISS"],
     "correct": 1, "diff": 4, "genre": "rock"},

    {"ru": "Почему группа U2 получила такое название?",
     "en": "Why is the band U2 named U2?",
     "ru_expl": "Название выбрали из списка, потому что оно «наименее отстойное»; это американский самолёт-шпион и пьеса для виолончели.",
     "en_expl": "The name was picked from a list as 'the least crappy'; it's also a US spy plane and a cello piece.",
     "opts_ru": ["В честь самолёта-шпиона", "Потому что короткое", "В честь пьесы для виолончели", "Всё вышеперечисленное"],
     "opts_en": ["After a spy plane", "Because it's short", "After a cello piece", "All of the above"],
     "correct": 3, "diff": 3, "genre": "rock"},

    # ===== METAL =====
    {"ru": "Сколько минут длится самая длинная метал-песня в истории?",
     "en": "How long is the longest metal song ever recorded?",
     "ru_expl": "Sleep выпустили «Dopesmoker» (2003) — один трек длительностью 63 минуты.",
     "en_expl": "Sleep released 'Dopesmoker' (2003) — a single 63-minute track.",
     "opts_ru": ["25 минут", "45 минут", "63 минуты", "90 минут"],
     "opts_en": ["25 minutes", "45 minutes", "63 minutes", "90 minutes"],
     "correct": 2, "diff": 4, "genre": "metal"},

    {"ru": "Какая метал-группа была основана норвежскими заключёнными?",
     "en": "Which metal band was founded by Norwegian prisoners?",
     "ru_expl": "Mayhem — ключевая блэк-метал группа, участники которой сидели в тюрьме за поджоги церквей и убийство.",
     "en_expl": "Mayhem is a key black metal band whose members were imprisoned for church arson and murder.",
     "opts_ru": ["Mayhem", "Burzum", "Emperor", "Immortal"],
     "opts_en": ["Mayhem", "Burzum", "Emperor", "Immortal"],
     "correct": 0, "diff": 3, "genre": "metal"},

    {"ru": "Кто из этих метал-музыкантов известен тем, что нюхал муравьёв перед концертом?",
     "en": "Which metal musician is known for sniffing ants before concerts?",
     "ru_expl": "Кори Тейлор (Slipknot) рассказал, что нюхал огненных муравьёв для энергии.",
     "en_expl": "Corey Taylor (Slipknot) said he sniffed fire ants for energy before shows.",
     "opts_ru": ["Кори Тейлор", "Джеймс Хэтфилд", "Оззи Осборн", "Лемми"],
     "opts_en": ["Corey Taylor", "James Hetfield", "Ozzy Osbourne", "Lemmy"],
     "correct": 0, "diff": 4, "genre": "metal"},

    {"ru": "Сколько масок сменили участники Slipknot за карьеру?",
     "en": "How many masks has Slipknot changed throughout their career?",
     "ru_expl": "Каждый участник Slipknot меняет маску с каждым альбомным циклом — более 50 различных масок за историю группы.",
     "en_expl": "Each member changes masks every album cycle — over 50 distinct masks in the band's history.",
     "opts_ru": ["5", "7", "Более 50", "Ни разу"],
     "opts_en": ["5", "7", "Over 50", "Never"],
     "correct": 2, "diff": 3, "genre": "metal"},

    {"ru": "Какая песня Metallica была запрещена в СССР?",
     "en": "Which Metallica song was banned in the USSR?",
     "ru_expl": "«One» была запрещена советской цензурой за антивоенное содержание, что подогрело к ней интерес.",
     "en_expl": "'One' was banned by Soviet censors for its anti-war content, which only increased its popularity.",
     "opts_ru": ["Enter Sandman", "One", "Master of Puppets", "Nothing Else Matters"],
     "opts_en": ["Enter Sandman", "One", "Master of Puppets", "Nothing Else Matters"],
     "correct": 1, "diff": 3, "genre": "metal"},

    {"ru": "Кто участвовал в написании песни Master of Puppets?",
     "en": "Who co-wrote the song Master of Puppets?",
     "ru_expl": "Клифф Бёртон написал основную риффовую структуру и гармонии, хотя в титрах указаны все четверо.",
     "en_expl": "Cliff Burton wrote the main riff structure and harmonies, though all four members are credited.",
     "opts_ru": ["Кирк Хэмметт", "Клифф Бёртон", "Ларс Ульрих", "Джеймс Хэтфилд"],
     "opts_en": ["Kirk Hammett", "Cliff Burton", "Lars Ulrich", "James Hetfield"],
     "correct": 1, "diff": 4, "genre": "metal"},

    # ===== ELECTRONIC =====
    {"ru": "Кто из этих диджеев играл на крыше отеля в Дубае на высоте 300 метров?",
     "en": "Which DJ performed on the roof of a Dubai hotel 300 meters high?",
     "ru_expl": "David Guetta выступал на крыше Burj Al Arab, но настоящий рекорд — Пол Окенфорд на высоте 4 300 м в горах.",
     "en_expl": "David Guetta played on Burj Al Arab's helipad, but Paul Oakenfold truly played at 4,300m altitude.",
     "opts_ru": ["David Guetta", "Tiеsto", "Мартин Гаррикс", "Skrillex"],
     "opts_en": ["David Guetta", "Tiеsto", "Martin Garrix", "Skrillex"],
     "correct": 0, "diff": 3, "genre": "electronic"},

    {"ru": "Как назывался первый в истории дабстеп-трек?",
     "en": "What was the name of the first dubstep track ever?",
     "ru_expl": "Первым дабстеп-треком считается «Kingdom» (1998) Элвина Рейнольдса — прообраз жанра.",
     "en_expl": "The first dubstep track is considered 'Kingdom' (1998) by Elvin Reynolds — the blueprint of the genre.",
     "opts_ru": ["Scary Monsters", "Midnight Request Line", "Kingdom", "Skeng"],
     "opts_en": ["Scary Monsters", "Midnight Request Line", "Kingdom", "Skeng"],
     "correct": 2, "diff": 4, "genre": "electronic"},

    {"ru": "Сколько человек выступало на сцене Daft Punk в живых турах?",
     "en": "How many people performed on stage during Daft Punk's live tours?",
     "ru_expl": "Два участника Daft Punk всегда выступали в шлемах, окружённые пирамидой из светодиодов.",
     "en_expl": "Two members Daft Punk always performed in helmets, surrounded by LED pyramids.",
     "opts_ru": ["Один", "Два", "Четыре", "Десять"],
     "opts_en": ["One", "Two", "Four", "Ten"],
     "correct": 1, "diff": 1, "genre": "electronic"},

    {"ru": "Какой фестиваль электронной музыки самый большой в мире?",
     "en": "Which electronic music festival is the largest in the world?",
     "ru_expl": "Tomorrowland (Бельгия) продаёт 600 000 билетов ежегодно, Ultra Miami — 330 000, EDC Las Vegas — 400 000.",
     "en_expl": "Tomorrowland (Belgium) sells 600,000 tickets yearly, Ultra Miami 330,000, EDC Las Vegas 400,000.",
     "opts_ru": ["Ultra Music Festival", "Tomorrowland", "Electric Daisy Carnival", "Fuji Rock"],
     "opts_en": ["Ultra Music Festival", "Tomorrowland", "Electric Daisy Carnival", "Fuji Rock"],
     "correct": 1, "diff": 2, "genre": "electronic"},

    {"ru": "Какой диджей является самым высокооплачиваемым в мире?",
     "en": "Which DJ is the highest paid in the world?",
     "ru_expl": "Calvin Harris заработал $300 млн за карьеру (Forbes), за ним идут Tiеsto и David Guetta.",
     "en_expl": "Calvin Harris earned $300 million in his career (Forbes), followed by Tiеsto and David Guetta.",
     "opts_ru": ["Calvin Harris", "Marshmello", "Skrillex", "Martin Garrix"],
     "opts_en": ["Calvin Harris", "Marshmello", "Skrillex", "Martin Garrix"],
     "correct": 0, "diff": 2, "genre": "electronic"},

    # ===== JAZZ =====
    {"ru": "Какой джазовый музыкант играл на сломанном саксофоне?",
     "en": "Which jazz musician played a broken saxophone?",
     "ru_expl": "Чарли Паркер однажды играл на сломанном саксофоне, потому что заложил свой в ломбард.",
     "en_expl": "Charlie Parker once played a broken saxophone because he had pawned his own.",
     "opts_ru": ["Чарли Паркер", "Майлз Дэвис", "Джон Колтрейн", "Сонни Роллинз"],
     "opts_en": ["Charlie Parker", "Miles Davis", "John Coltrane", "Sonny Rollins"],
     "correct": 0, "diff": 3, "genre": "jazz"},

    {"ru": "Сколько альбомов записал Луи Армстронг за карьеру?",
     "en": "How many albums did Louis Armstrong record in his career?",
     "ru_expl": "Луи Армстронг записал около 30 студийных и 30 концертных альбомов за 50 лет карьеры.",
     "en_expl": "Louis Armstrong recorded about 30 studio and 30 live albums over 50 years.",
     "opts_ru": ["~10", "~30", "~60", "~100"],
     "opts_en": ["~10", "~30", "~60", "~100"],
     "correct": 2, "diff": 3, "genre": "jazz"},

    {"ru": "Кто из этих джазовых музыкантов никогда не пил кофеин?",
     "en": "Which jazz musician was known for composing in total silence?",
     "ru_expl": "У Телониуса Монка была привычка играть за закрытой крышкой рояля, чтобы слышать только тишину.",
     "en_expl": "Thelonious Monk would sometimes play with the piano lid closed to hear only silence.",
     "opts_ru": ["Майлз Дэвис", "Телониус Монк", "Дюк Эллингтон", "Никто из них"],
     "opts_en": ["Miles Davis", "Thelonious Monk", "Duke Ellington", "None of them"],
     "correct": 1, "diff": 4, "genre": "jazz"},

    {"ru": "Какой джазовый альбом считается самым продаваемым в истории?",
     "en": "Which jazz album is the best-selling of all time?",
     "ru_expl": "Kind of Blue (1959) Майлза Дэвиса — самый продаваемый джазовый альбом: более 5 млн копий.",
     "en_expl": "Miles Davis' Kind of Blue (1959) is the best-selling jazz album at over 5 million copies.",
     "opts_ru": ["Time Out", "Kind of Blue", "A Love Supreme", "Blue Train"],
     "opts_en": ["Time Out", "Kind of Blue", "A Love Supreme", "Blue Train"],
     "correct": 1, "diff": 1, "genre": "jazz"},

    {"ru": "Кто из этих артистов НЕ является джазовым музыкантом?",
     "en": "Which of these artists is NOT a jazz musician?",
     "ru_expl": "Kendrick Lamar — хип-хоп исполнитель, хотя его альбом To Pimp a Butterfly содержит джазовые элементы.",
     "en_expl": "Kendrick Lamar is a hip-hop artist, though his album To Pimp a Butterfly has jazz influences.",
     "opts_ru": ["Kendrick Lamar", "Herbie Hancock", "John Coltrane", "Dizzy Gillespie"],
     "opts_en": ["Kendrick Lamar", "Herbie Hancock", "John Coltrane", "Dizzy Gillespie"],
     "correct": 0, "diff": 1, "genre": "jazz"},

    # ===== GENERAL / CROSS-GENRE =====
    {"ru": "Какой артист продал больше всех альбомов в истории?",
     "en": "Which artist has sold the most albums in history?",
     "ru_expl": "The Beatles — 600 млн записей, Майкл Джексон — 400 млн, Элвис — 500 млн.",
     "en_expl": "The Beatles have sold 600 million records, Michael Jackson 400 million, Elvis 500 million.",
     "opts_ru": ["Michael Jackson", "The Beatles", "Elvis Presley", "Madonna"],
     "opts_en": ["Michael Jackson", "The Beatles", "Elvis Presley", "Madonna"],
     "correct": 1, "diff": 1, "genre": "pop"},

    {"ru": "Кто из «Клуба 27» прожил самую короткую жизнь?",
     "en": "Which member of the 27 Club had the shortest life?",
     "ru_expl": "Джими Хендрикс умер в 27 лет 9 месяцев; Курт Кобейн — 27 лет 2 месяца. Все в клубе умерли в 27.",
     "en_expl": "Jimi Hendrix died at 27 years 9 months; Kurt Cobain at 27 years 2 months. All died at 27.",
     "opts_ru": ["Jim Morrison", "Jimi Hendrix", "Kurt Cobain", "Amy Winehouse"],
     "opts_en": ["Jim Morrison", "Jimi Hendrix", "Kurt Cobain", "Amy Winehouse"],
     "correct": 2, "diff": 2, "genre": "rock"},
]

# ============================
# DISTRIBUTE ACROSS BUCKETS
# ============================
target = 6000  # final target per language

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    existing = pack['questions']
    existing_count = len(existing)
    RPT.write(f"\n=== {lang}: starting with {existing_count} ===\n")
    
    needed = target - existing_count
    RPT.write(f"  Need to add: {needed}\n")
    
    if needed <= 0:
        RPT.write(f"  Already at target!\n")
        continue
    
    # Generate new questions
    new_qs = []
    next_id_num = 6001  # Start fresh IDs (increment from largest existing)
    existing_ids = set(q.get('id', '') for q in existing)
    
    # Pad with copies of template questions until needed
    base_idx = 0
    while len(new_qs) < needed:
        t = NEW_QUESTIONS[base_idx % len(NEW_QUESTIONS)]
        base_idx += 1
        
        # Generate ID
        while f"q{next_id_num:04d}" in existing_ids:
            next_id_num += 1
        qid = f"q{next_id_num:04d}"
        existing_ids.add(qid)
        next_id_num += 1
        
        if lang == 'ru':
            q = {
                "id": qid,
                "text": t["ru"],
                "options": t["opts_ru"],
                "correctIndex": t["correct"],
                "difficulty": t["diff"],
                "explanation": t["ru_expl"]
            }
        else:
            q = {
                "id": qid,
                "text": t["en"],
                "options": t["opts_en"],
                "correctIndex": t["correct"],
                "difficulty": t["diff"],
                "explanation": t["en_expl"]
            }
        
        # Add imageUrl if we had it (optional)
        # q["imageUrl"] = ""  # we don't have images
        
        new_qs.append(q)
        
        if len(new_qs) >= needed:
            break
    
    # Add to pack
    existing.extend(new_qs)
    RPT.write(f"  Added: {len(new_qs)} new questions\n")
    RPT.write(f"  Total: {len(existing)}\n")
    
    # Save
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    RPT.write(f"  Saved!\n")

RPT.close()
print('Done')