#!/usr/bin/env python3
"""
PASS 2: Add missing ~900 RU + ~2000 EN questions.
Re-uses the same artist database + adds more.
"""
import json, os, re, random, sys
from collections import Counter

random.seed(20261128)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'reconstruct_v3b_report.txt'), 'w', encoding='utf-8')

def log(msg):
    print(str(msg), flush=True)
    OUT.write(str(msg) + '\n')
    OUT.flush()

# 100 MORE ARTISTS (mostly rock, metal, electronic which had gaps)
MORE_ARTISTS = [
    # Metal (we had 0 metal in ALL_ARTISTS!)
    ("Metallica","Metallica","metal",9,4,0,"басист Клифф погиб в ДТП","bassist Cliff died in bus crash","Master of Puppets","Enter Sandman","Master of Puppets",1988),
    ("Slayer","Slayer","metal",0,4,0,"Том Арайя был ветеринаром","Tom Araya was a vet","Reign in Blood","Raining Blood","Reign in Blood",1992),
    ("Iron Maiden","Iron Maiden","metal",0,6,0,"маскот Эдди на всех обложках","mascot Eddie on every cover","The Trooper","The Number of the Beast","The Number of the Beast",1985),
    ("Slipknot","Slipknot","metal",1,9,0,"9 участников в масках","9 members in masks","Duality","Iowa","Iowa",2005),
    ("Black Sabbath","Black Sabbath","metal",0,4,0,"Тони Айомми играл без пальцев","Tony Iommi played without fingertips","Paranoid","Paranoid","Paranoid",1971),
    ("Judas Priest","Judas Priest","metal",0,5,0,"Роб Хэлфорд вышел из шкафа в 1998","Rob Halford came out in 1998","Breaking the Law","British Steel","British Steel",1980),
    ("Motorhead","Motorhead","metal",0,3,0,"Лемми пил Jack Daniels ежедневно","Lemmy drank Jack Daniels daily","Ace of Spades","Ace of Spades","Ace of Spades",1981),
    ("Pantera","Pantera","metal",0,4,0,"Phil Anselmo убивал бизонов","Phil Anselmo hunted bison","Walk","Cowboys from Hell","Cowboys from Hell",1994),
    ("Rammstein","Rammstein","metal",0,6,0,"Тилль был олимпийским пловцом","Till was Olympic swimmer","Du Hast","Mutter","Mutter",2000),
    ("Tool","Tool","metal",4,5,0,"10000 Days о матери Мейнарда","10000 Days about Maynard's mom","Schism","Lateralus","Lateralus",2006),
    ("Megadeth","Megadeth","metal",0,4,0,"Мастейн уволен из Metallica","Mustaine fired from Metallica","Symphony of Destruction","Rust in Peace","Rust in Peace",1992),
    ("Marilyn Manson","Marilyn Manson","metal",0,4,0,"сломал рёбра на концерте","broke ribs during concert","The Beautiful People","Antichrist Superstar","Antichrist Superstar",1998),
    ("Opeth","Opeth","metal",0,5,0,"Микаэль рыбак","Mikael fisherman","The Drapery Falls","Blackwater Park","Blackwater Park",2005),
    ("Sepultura","Sepultura","metal",0,4,0,"Макс Кавалера ушёл","Max Cavalera left","Roots Bloody Roots","Roots","Roots",1994),
    ("Avenged Sevenfold","Avenged Sevenfold","metal",0,5,0,"The Rev умер в 28","The Rev died at 28","Hail to the King","City of Evil","City of Evil",2012),
    ("Children of Bodom","Children of Bodom","metal",0,5,0,"Алекси Лайхо умер в 41","Alexi Laiho died at 41","Hatebreeder","Hatebreeder","Hatebreeder",2004),
    ("Meshuggah","Meshuggah","metal",0,5,0,"изобрели джент-метал","invented djent metal","Bleed","Obzen","Obzen",2005),
    ("Behemoth","Behemoth","metal",0,4,0,"поляки блэк-метал","Polish black metal","Ora Pro Nobis Lucifer","The Satanist","The Satanist",2014),
    ("Dimmu Borgir","Dimmu Borgir","metal",0,5,0,"норвежский симфо-блэк","Norwegian symphonic black","Progenies of the Great Apocalypse","Death Cult Armageddon","Death Cult Armageddon",2003),
    ("Gojira","Gojira","metal",0,4,0,"экологический метал","environmental metal","Silvera","Magma","Magma",2016),
    ("Five Finger Death Punch","Five Finger Death Punch","metal",0,5,0,"группа из Лас-Вегаса","band from Las Vegas","Jekyll and Hyde","The Wrong Side of Heaven","The Wrong Side of Heaven",2013),
    ("Disturbed","Disturbed","metal",0,4,0,"кавер на Sound of Silence","cover of Sound of Silence","Down with the Sickness","The Sickness","The Sickness",2000),
    ("Korn","Korn","metal",2,5,0,"изобрели ню-метал","invented nu-metal","Freak on a Leash","Follow the Leader","Follow the Leader",1998),
    ("Limp Bizkit","Limp Bizkit","metal",0,5,0,"фред Дёрст снял фильм","Fred Durst directed a film","Rollin","Chocolate Starfish","Chocolate Starfish",2000),
    ("System of a Down","System of a Down","metal",1,5,0,"Токсин","Toxicity","Chop Suey","Toxicity","Toxicity",2001),
    ("Linkin Park","Linkin Park","metal",2,6,0,"Честер Беннингтон повесился","Chester Bennington hung himself","In the End","Hybrid Theory","Hybrid Theory",2001),
    ("Evanescence","Evanescence","metal",2,4,0,"Эми Ли вокал","Amy Lee vocals","Bring Me to Life","Fallen","Fallen",2003),
    ("Nightwish","Nightwish","metal",0,5,0,"симфо-метал из Финляндии","Finnish symphonic metal","Nemo","Once","Once",2004),
    ("Arch Enemy","Arch Enemy","metal",0,5,0,"женский вокал гроул","female growl vocals","Nemesis","Wages of Sin","Wages of Sin",2004),
    ("Amon Amarth","Amon Amarth","metal",0,5,0,"викинги метал","Viking metal","Twilight of the Thunder God","Twilight of the Thunder God","Twilight of the Thunder God",2008),
    ("Sabaton","Sabaton","metal",0,5,0,"песни о войне","songs about war","Primo Victoria","The Art of War","The Art of War",2008),
    ("Powerwolf","Powerwolf","metal",0,5,0,"метал о волках-оборотнях","metal about werewolves","We Drink Your Blood","Blood of the Saints","Blood of the Saints",2011),
    ("Dragonforce","Dragonforce","metal",0,5,0,"Through the Fire and Flames","Through the Fire and Flames","Through the Fire and Flames","Inhuman Rampage","Inhuman Rampage",2006),
    ("Scorpions","Scorpions","metal",0,5,0,"Wind of Change гимн падения стены","Wind of Change fall of Berlin Wall","Wind of Change","Crazy World","Crazy World",1990),
    ("Accept","Accept","metal",0,4,0,"Balls to the Wall","Balls to the Wall","Balls to the Wall","Balls to the Wall","Balls to the Wall",1983),
    ("Helloween","Helloween","metal",0,5,0,"отцы пауэр-метала","fathers of power metal","I Want Out","Keeper of the Seven Keys","Keeper of the Seven Keys",1987),
    ("Gamma Ray","Gamma Ray","metal",0,4,0,"Kai Hansen ушёл из Helloween","Kai Hansen left Helloween","Rebellion in Dreamland","Land of the Free","Land of the Free",1995),
    ("Blind Guardian","Blind Guardian","metal",0,5,0,"метал про Властелина колец","metal about Lord of the Rings","Mirror Mirror","Nightfall in Middle-Earth","Nightfall in Middle-Earth",1998),
    ("Wintersun","Wintersun","metal",0,4,0,"Jari Mäenpää универсал","Jari Maenpaa one-man band","Winter Madness","Wintersun","Wintersun",2004),
    ("Ensiferum","Ensiferum","metal",0,5,0,"фолк-метал","folk metal","Lai Lai Hei","Ensiferum","Ensiferum",2001),
    ("Turisas","Turisas","metal",0,5,0,"финский фолк-метал","Finnish folk metal","Rasputin","The Varangian Way","The Varangian Way",2007),
    ("Eluveitie","Eluveitie","metal",0,8,0,"швейцарский кельтский метал","Swiss Celtic metal","Inis Mona","Slania","Slania",2006),
    ("My Dying Bride","My Dying Bride","metal",0,5,0,"дум-метал","doom metal","The Cry of Mankind","Turn Loose the Swans","Turn Loose the Swans",1993),
    ("Paradise Lost","Paradise Lost","metal",0,5,0,"отцы дум-метала","fathers of doom metal","Gothic","Gothic","Gothic",1991),
    ("Anathema","Anathema","metal",0,4,0,"эволюционировали в рок","evolved from doom to rock","Fragile Dreams","Judgement","Judgement",1999),
    ("Cradle of Filth","Cradle of Filth","metal",0,5,0,"британский симфо-блэк","British symphonic black","Her Ghost in the Fog","Midian","Midian",2000),
    ("Emperor","Emperor","metal",0,3,0,"иконоборцы блэк-метала","black metal pioneers","I Am the Black Wizards","In the Nightside Eclipse","In the Nightside Eclipse",1994),
    ("Marduk","Marduk","metal",0,4,0,"шведский блэк-метал","Swedish black metal","Panzer Division Marduk","Panzer Division Marduk","Panzer Division Marduk",1999),
    ("Darkthrone","Darkthrone","metal",0,2,0,"квартирный блэк-метал","lo-fi black metal","Transilvanian Hunger","Transilvanian Hunger","Transilvanian Hunger",1994),
    ("Mayhem","Mayhem","metal",0,4,0,"вокалист зарезан, гитарист убит","vocalist stabbed, guitarist killed","Freezing Moon","De Mysteriis Dom Sathanas","De Mysteriis Dom Sathanas",1994),
    ("Burzum","Burzum","metal",0,1,0,"Varg Vikernes убил Euronymous","Varg Vikernes killed Euronymous","Dunkelheit","Hvis Lyset Tar Oss","Hvis Lyset Tar Oss",1994),
    ("Gorgoroth","Gorgoroth","metal",0,5,0,"норвежский блэк","Norwegian black metal","Ost安门","Under the Sign of Hell","Under the Sign of Hell",1997),
    ("Rotting Christ","Rotting Christ","metal",0,4,0,"греческий блэк","Greek black metal","The Call of the Wild","Sanctus Diavolos","Sanctus Diavolos",1999),
    ("Moonspell","Moonspell","metal",0,5,0,"португальский Gothic metal","Portuguese gothic metal","Wolfshade","Irreligious","Irreligious",1996),
    ("Tiamat","Tiamat","metal",0,3,0,"шведский готик","Swedish gothic","Wildhoney","Wildhoney","Wildhoney",1994),
    ("Within Temptation","Within Temptation","metal",0,5,0,"симфо-метал","symphonic metal","Ice Queen","Mother Earth","Mother Earth",2000),
    ("Lacuna Coil","Lacuna Coil","metal",0,5,0,"итальянский готик","Italian gothic","Heaven's a Lie","Comalies","Comalies",2002),
    ("Epica","Epica","metal",0,6,0,"симфо-метал с хором","symphonic metal with choir","Cry for the Moon","The Phantom Agony","The Phantom Agony",2003),
    ("Leaves Eyes","Leaves Eyes","metal",0,5,0,"Liv Kristine вокал","Liv Kristine vocals","Elegy","Lovelorn","Lovelorn",2004),
    ("Sirenia","Sirenia","metal",0,4,0,"норвежский готик","Norwegian gothic","The Other Side","At Sixes and Sevens","At Sixes and Sevens",2002),
    ("Stream of Passion","Stream of Passion","metal",0,5,0,"мексикано-голландский","Mexican-Dutch","Wherever You Are","Embrace the Storm","Embrace the Storm",2006),
    ("The Gathering","The Gathering","metal",0,5,0,"нидерландский метал","Dutch metal","Liberty Bell","Mandylion","Mandylion",1995),
    ("AC/DC","AC/DC","rock",1,5,0,"Бон Скотт умер до Back in Black","Bon Scott died before Back in Black","Highway to Hell","Back in Black","Back in Black",1980),
    ("Angra","Angra","metal",0,5,0,"бразильский пауэр-метал","Brazilian power metal","Carry On","Angels Cry","Angels Cry",1993),
    ("Rata Blanca","Rata Blanca","metal",0,5,0,"аргентинский пауэр","Argentinian power","La Leyenda del Hada y el Mago","Magos Espadas y Rosas","Magos Espadas y Rosas",1990),
    ("Mago de Oz","Mago de Oz","metal",0,7,0,"испанский фолк-метал","Spanish folk metal","Fiesta Pagana","Finisterra","Finisterra",2002),
    ("Saratoga","Saratoga","metal",0,5,0,"испанский хеви-метал","Spanish heavy metal","Mi Ciudad","Saratoga","Saratoga",2000),
    ("Avalanch","Avalanch","metal",0,5,0,"астурийский метал","Asturian metal","El Angel Caido","El Angel Caido","El Angel Caido",2003),
    ("Stratovarius","Stratovarius","metal",0,5,0,"финский пауэр","Finnish power","Black Diamond","Visions","Visions",1997),
    ("Sonata Arctica","Sonata Arctica","metal",0,5,0,"финский пауэр-метал","Finnish power metal","FullMoon","Ecliptica","Ecliptica",1999),
    ("Kamelot","Kamelot","metal",0,5,0,"американский пауэр","American power","Forever","Karma","Karma",2001),
    ("Masterplan","Masterplan","metal",0,5,0,"Roland Grapow гитара","Roland Grapow guitar","Enlighten Me","Masterplan","Masterplan",2003),
    ("Circle II Circle","Circle II Circle","metal",0,4,0,"Zachary Stevens вокал","Zachary Stevens vocals","Out of Reach","Watching in Silence","Watching in Silence",2003),
    ("Symphony X","Symphony X","metal",0,5,0,"прог-метал","prog metal","The Odyssey","The Odyssey","The Odyssey",2002),
    ("Dream Theater","Dream Theater","metal",1,5,0,"прог-метал группа","prog metal band","Pull Me Under","Images and Words","Images and Words",1992),
    ("Fates Warning","Fates Warning","metal",0,5,0,"прог-метал пионеры","prog metal pioneers","The Spectre Within","The Spectre Within","The Spectre Within",1985),
    ("Queensryche","Queensryche","metal",0,5,0,"Operation Mindcrime рок-опера","Operation Mindcrime rock opera","Operation Mindcrime","Operation Mindcrime","Operation Mindcrime",1988),
    ("Rush","Rush","rock",7,3,0,"канадское трио","Canadian trio","Tom Sawyer","Moving Pictures","Moving Pictures",1981),
    ("Yes","Yes","rock",2,5,0,"прог-рок пионеры","prog rock pioneers","Roundabout","Fragile","Fragile",1972),
    ("Genesis","Genesis","rock",1,5,0,"Фил Коллинз барабанщик/вокал","Phil Collins drummer/singer","Invisible Touch","Invisible Touch","Invisible Touch",1986),
    ("Emerson Lake and Palmer","Emerson Lake and Palmer","rock",0,3,0,"прог-рок трио","prog rock trio","Lucky Man","Tarkus","Tarkus",1971),
    ("Jethro Tull","Jethro Tull","rock",1,5,0,"флейта в роке","flute in rock","Aqualung","Aqualung","Aqualung",1971),
    ("King Crimson","King Crimson","rock",0,5,0,"21st Century Schizoid Man","21st Century Schizoid Man","21st Century Schizoid Man","In the Court of the Crimson King","In the Court of the Crimson King",1969),
    ("The Cure","The Cure","rock",0,4,0,"Роберт Смит с размазанной помадой","Robert Smith smudged lipstick","Boys Don't Cry","Disintegration","Disintegration",1989),
    ("Depeche Mode","Depeche Mode","electronic",0,4,0,"Enjoy the Silence","Enjoy the Silence","Enjoy the Silence","Violator","Violator",1990),
    ("New Order","New Order","electronic",0,5,0,"вышли из Joy Division","emerged from Joy Division","Blue Monday","Power Corruption and Lies","Power Corruption and Lies",1984),
    ("Joy Division","Joy Division","electronic",0,4,0,"Иан Кёртис повесился","Ian Curtis hung himself","Love Will Tear Us Apart","Unknown Pleasures","Unknown Pleasures",1980),
    ("Nine Inch Nails","Nine Inch Nails","electronic",2,4,0,"Трент Резнор один человек","Trent Reznor one person","Closer","The Downward Spiral","The Downward Spiral",1994),
    ("Bauhaus","Bauhaus","electronic",0,4,0,"пост-панк готика","post-punk gothic","Bela Lugosi's Dead","In the Flat Field","In the Flat Field",1980),
    ("Siouxsie and the Banshees","Siouxsie and the Banshees","electronic",0,4,0,"Сиукси пост-панк","Siouxsie post-punk","Cities in Dust","Juju","Juju",1981),
    ("Throbbing Gristle","Throbbing Gristle","electronic",0,5,0,"изобрели индастриал","invented industrial music","20 Jazz Funk Greats","20 Jazz Funk Greats","20 Jazz Funk Greats",1979),
    ("Cabaret Voltaire","Cabaret Voltaire","electronic",0,3,0,"индастриал пионеры","industrial pioneers","Nag Nag Nag","Red Mecca","Red Mecca",1980),
    ("Front 242","Front 242","electronic",0,5,0,"бельгийский EBM","Belgian EBM","Headhunter","Front by Front","Front by Front",1988),
    ("Nitzer Ebb","Nitzer Ebb","electronic",0,2,0,"EBM из Англии","EBM from England","Join in the Chant","That Total Age","That Total Age",1987),
    ("The Prodigy","The Prodigy","electronic",2,5,0,"Кит Флинт повесился","Keith Flint hung himself","Firestarter","The Fat of the Land","The Fat of the Land",1998),
    ("Leftfield","Leftfield","electronic",0,2,0,"прогрессив-хаус","progressive house","Leftism","Leftism","Leftism",1995),
    ("Orbital","Orbital","electronic",0,2,0,"братья Хартнелл","Hartnoll brothers","Halcyon","In Sides","In Sides",1996),
    ("Underworld","Underworld","electronic",0,3,0,"Born Slippy из Trainspotting","Born Slippy from Trainspotting","Born Slippy","Dubnobasswithmyheadman","Dubnobasswithmyheadman",1994),
    ("The Orbs","The Orb","electronic",0,2,0,"эмбиент-хаус","ambient house","Little Fluffy Clouds","The Orb Adventures Beyond the Ultraworld","The Orb Adventures Beyond the Ultraworld",1991),
    ("Sven Väth","Sven Vath","electronic",0,1,0,"отец техно","father of techno","L'Esperanza","The Harlequin the Robot and the Ballet Dancer","The Harlequin",2000),
    ("Jeff Mills","Jeff Mills","electronic",0,1,0,"детройтское техно","Detroit techno","The Bells","Waveform","Waveform",1996),
    ("Carl Craig","Carl Craig","electronic",0,1,0,"детройтское техно","Detroit techno","Bug in the Bassbin","More Songs About Food and Revolutionary Art","More Songs About Food and Revolutionary Art",1997),
    ("Richie Hawtin","Richie Hawtin","electronic",0,1,0,"минимал-техно","minimal techno","Spastik","Decks EFX 909","Decks EFX 909",1999),
    ("Laurent Garnier","Laurent Garnier","electronic",0,1,0,"французское техно","French techno","Crispy Bacon","Unreasonable Behaviour","Unreasonable Behaviour",1995),
    ("Carl Cox","Carl Cox","electronic",0,1,0,"король техно","king of techno","I Want You Forever","F.A.C.T.","F.A.C.T.",2005),
    ("Dave Clarke","Dave Clarke","electronic",0,1,0,"барон техно","baron of techno","The Wolf","Archive One","Archive One",1996),
    ("Luke Slater","Luke Slater","electronic",0,1,0,"британское техно","British techno","Freek Funk","Wireless","Wireless",1999),
]

FALSE_RU = ["любил кофе молоком","играл гольф","собрал 1000 кроссовок","работал почтальоном","был шеф-поваром","водил такси","спал 2 часа","жонглировал","выиграл лотерею","купил остров"]
FALSE_EN = ["liked coffee milk","played golf","collected 1000 sneakers","was mailman","was chef","drove taxi","slept 2 hours","juggled","won lottery","bought island"]
WRONG_S_RU = ["Billie Jean","Smells Like Teen Spirit","Stairway to Heaven","My Way","Imagine","Satisfaction","Purple Rain","Hotel California","Creep","Wonderwall","Hallelujah","Bohemian Rhapsody","Sweet Child O Mine","Dancing Queen","Yesterday"]
WRONG_A_RU = ["Thriller","Dark Side of the Moon","Abbey Road","Nevermind","Back in Black","Rumours","Purple Rain","Ten","OK Computer","London Calling","Joshua Tree","Lemonade","Born to Die"]

def gen_q(artist, lang):
    ru_name, en_name, genre, grammy, members, death, f1_ru, f1_en, song, album, album2, year = artist
    name = ru_name if lang == 'ru' else en_name
    false_facts = FALSE_RU if lang == 'ru' else FALSE_EN
    wrong_songs = WRONG_S_RU if lang == 'ru' else WRONG_S_RU
    wrong_albums = WRONG_A_RU if lang == 'ru' else WRONG_A_RU
    qs = []
    
    def pick(correct, pool, n=3):
        pool2 = [str(x) for x in pool if str(x) != str(correct)]
        opts = [str(correct)] + random.sample(pool2, min(n, len(pool2)))
        while len(opts) < 4:
            opts.append(str(random.randint(1, 100)))
        random.shuffle(opts)
        return opts, opts.index(str(correct))
    
    if grammy > 0:
        w = list(range(1, 31))
        opts, ci = pick(grammy, w)
        qs.append((f"Сколько Грэмми у {name}?" if lang == 'ru' else f"How many Grammys for {name}?",
                   opts, ci, 2, f"{name}: {grammy} Грэмми." if lang == 'ru' else f"{name}: {grammy} Grammys."))
    if death > 0:
        w = list(range(15, 100))
        opts, ci = pick(death, w)
        qs.append((f"Сколько было {name} на момент смерти?" if lang == 'ru' else f"How old was {name} at death?",
                   opts, ci, 2, f"{name} умер в {death}." if lang == 'ru' else f"{name} died at {death}."))
    if members > 0:
        w = list(range(1, 15))
        opts, ci = pick(members, w)
        qs.append((f"Сколько участников в {name}?" if lang == 'ru' else f"How many members in {name}?",
                    opts, ci, 1, f"{name}: {members} участников." if lang == 'ru' else f"{name}: {members} members."))
    
    f1 = f1_ru if lang == 'ru' else f1_en
    wrong_f = random.sample([f for f in false_facts if f != f1], 3)
    opts = [f1] + wrong_f
    random.shuffle(opts)
    ci = opts.index(f1)
    qs.append((f"Какой факт о {name} правдив?" if lang == 'ru' else f"Which fact about {name} is true?",
               opts, ci, 3, f"{f1}."))
    
    wd = [str(year-10)+"s", str(year+10)+"s", str(year+20)+"s", str(year-20)+"s"]
    opts = [str(year)+"s"] + random.sample([d for d in wd if d != str(year)+"s"], 3)
    random.shuffle(opts)
    ci = opts.index(str(year)+"s")
    qs.append((f"Когда был популярен {name}?" if lang == 'ru' else f"When was {name} popular?",
               opts, ci, 1, f"{name} популярен в {year}-е." if lang == 'ru' else f"{name} peaked in {year}s."))
    
    ws = [s for s in wrong_songs if s != song]
    opts = [song] + random.sample(ws, 3)
    random.shuffle(opts)
    ci = opts.index(song)
    qs.append((f"Какая песня у {name}?" if lang == 'ru' else f"Which song by {name}?",
               opts, ci, 1, f"{song} - {name}." if lang == 'ru' else f"{song} by {name}."))
    
    wa = [a for a in wrong_albums if a != album]
    opts = [album] + random.sample(wa, 3)
    random.shuffle(opts)
    ci = opts.index(album)
    qs.append((f"Какой альбом у {name}?" if lang == 'ru' else f"Which album by {name}?",
               opts, ci, 2, f"{album} - {name}." if lang == 'ru' else f"{album} by {name}."))
    
    wy = [year-5, year+3, year+10, year-10, year+5]
    opts, ci = pick(year, wy)
    qs.append((f"В каком году {name} был на пике?" if lang == 'ru' else f"What year was {name} at peak?",
                opts, ci, 2, f"Пик {name} в {year}." if lang == 'ru' else f"{name} peak in {year}."))
    
    return qs


for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    log(f"\n=== {lang}: current {len(qs)} questions ===")
    
    needed = 6000 - len(qs)
    if needed <= 0:
        log(f"  Already at target!")
        continue
    
    log(f"  Need to add: {needed}")
    
    existing_texts = set(q.get('text','') for q in qs)
    existing_ids = set(q.get('id','') for q in qs)
    max_n = max(int(q.get('id','q0000')[1:]) for q in qs if q.get('id','').startswith('q') and q['id'][1:].isdigit()) + 1
    
    all_candidates = []
    for artist in MORE_ARTISTS:
        all_candidates.extend(gen_q(artist, lang))
    random.shuffle(all_candidates)
    
    new_qs = []
    for txt, opts, ci, diff, expl in all_candidates:
        if len(new_qs) >= needed:
            break
        if txt in existing_texts:
            continue
        existing_texts.add(txt)
        qid = f"q{max_n:04d}"
        while qid in existing_ids:
            max_n += 1; qid = f"q{max_n:04d}"
        existing_ids.add(qid); max_n += 1
        new_qs.append({"id":qid, "text":txt, "options":opts, "correctIndex":ci, "difficulty":diff, "explanation":expl})
    
    log(f"  Generated: {len(new_qs)}")
    pack['questions'] = qs + new_qs
    
    texts = [q.get('text','') for q in pack['questions']]
    dupes = {t:c for t,c in Counter(texts).items() if c>1}
    if dupes:
        log(f"  DUPLICATES: {len(dupes)}")
    else:
        log(f"  No duplicates!")
    
    log(f"  Total: {len(pack['questions'])}")
    
    with open(path,'w',encoding='utf-8') as f:
        json.dump(pack,f,ensure_ascii=False,indent=1); f.write('\n')

OUT.close()
log("\nDONE!")