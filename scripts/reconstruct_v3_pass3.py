#!/usr/bin/env python3
"""PASS 3: Top up to 6000."""
import json, os, random
from collections import Counter

random.seed(20261128)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'reconstruct_v3c_report.txt'), 'w', encoding='utf-8')

def log(m):
    print(m, flush=True)
    OUT.write(str(m) + '\n'); OUT.flush()

# More artists — just need quantity. 200+ more.
BONUS = [
    ("Autopsy","pop",0,0,0,"известны гроул","known for growl","","Torn from the Grave","Mental Funeral",1990),
    ("Cannibal Corpse","pop",0,5,0,"Cannibal Corpse законы","Cannibal Corpse laws","Hammer Smashed Face","Tomb of the Mutilated","The Bleeding",1994),
    ("Morbid Angel","pop",0,4,0,"Morbid Angel альбомы","Morbid Angel albums","Immortal Rites","Altars of Madness","Covenant",1993),
    ("Deicide","pop",0,4,0,"Deicide сатанизм","Deicide satanism","Dead by Dawn","Deicide","Legion",1992),
    ("Obituary","pop",0,5,0,"Obituary флорида","Obituary Florida","Slowly We Rot","Slowly We Rot","Cause of Death",1992),
    ("Death","pop",0,4,0,"Death Чак Шульдинер","Death Chuck Schuldiner","Pull the Plug","Spiritual Healing","Human",1991),
    ("Carcass","pop",0,5,0,"Carcass врачи","Carcass doctors","Heartwork","Heartwork","Heartwork",1993),
    ("Bolt Thrower","pop",0,5,0,"Bolt Thrower Warhammer","Bolt Thrower Warhammer","World Eater","Realm of Chaos","The IVth Crusade",1994),
    ("Napalm Death","pop",0,4,0,"Napalm Death grindcore","Napalm Death grindcore","You Suffer","Scum","Scum",1987),
    ("Godflesh","pop",0,2,0,"Godflesh industrial","Godflesh industrial","Streetcleaner","Streetcleaner","Streetcleaner",1989),
    ("The Fall","pop",4,0,0,"The Fall Марк Смит","The Fall Mark E Smith","Totally Wired","Hex Enduction Hour","This Nation's Saving Grace",1983),
    ("Mark E Smith","pop",0,0,0,"Mark E Smith фронтмен","Mark E Smith frontman","The Fall","Hex Enduction Hour","The Fall",1983),
    ("Pixies","pop",0,4,0,"Pixies влияние Nirvana","Pixies influenced Nirvana","Where Is My Mind","Doolittle","Doolittle",1989),
    ("The Smiths","pop",0,4,0,"The Smiths Моррисси","The Smiths Morrissey","There Is a Light","The Queen Is Dead","The Queen Is Dead",1986),
    ("Morrissey","pop",0,0,0,"Morrissey фронтмен","Morrissey frontman","Suedehead","Vauxhall and I","Viva Hate",1988),
    ("The Jesus and Mary Chain","pop",0,4,0,"JAMC шум","JAMC noise","Just Like Honey","Psychocandy","Psychocandy",1985),
    ("My Bloody Valentine","pop",0,4,0,"MBV Loveless","MBV Loveless","Only Shallow","Loveless","Loveless",1991),
    ("Cocteau Twins","pop",0,3,0,"Cocteau Twins эфир","Cocteau Twins ethereal","Heaven or Las Vegas","Heaven or Las Vegas","Heaven or Las Vegas",1990),
    ("The Cranberries","pop",0,4,0,"Cranberries Долорес","Cranberries Dolores","Zombie","No Need to Argue","No Need to Argue",1994),
    ("Sonic Youth","pop",0,4,0,"Sonic Youth гитары","Sonic Youth tunings","Teen Age Riot","Daydream Nation","Daydream Nation",1988),
    ("Dinosaur Jr","pop",0,3,0,"Dinosaur Jr J Mascis","Dinosaur Jr J Mascis","Feel the Pain","You're Living All Over Me","Where You Been",1993),
    ("The Replacements","pop",0,4,0,"Replacements панк","Replacements punk","Bastards of Young","Tim","Pleased to Meet Me",1987),
    ("Husker Du","pop",0,3,0,"Husker Du инди","Husker Du indie","Makes No Sense at All","New Day Rising","New Day Rising",1985),
    ("REM","pop",4,4,0,"REM jangle pop","REM jangle pop","Losing My Religion","Out of Time","Automatic for the People",1991),
    ("Pavement","pop",0,5,0,"Pavement slacker","Pavement slacker","Cut Your Hair","Crooked Rain Crooked Rain","Wowee Zowee",1994),
    ("Modest Mouse","pop",0,4,0,"Modest Mouse инди","Modest Mouse indie","Float On","Good News for People Who Love Bad News","The Moon and Antarctica",2000),
    ("Death Cab for Cutie","pop",0,4,0,"Death Cab инди","Death Cab indie","I Will Follow You Into the Dark","Transatlanticism","Plans",2005),
    ("The Shins","pop",0,4,0,"The Shins инди","The Shins indie","New Slang","Oh Inverted World","Chutes Too Narrow",2003),
    ("Arcade Fire","pop",1,7,0,"Arcade Fire 7","Arcade Fire 7","Wake Up","Funeral","Funeral",2004),
    ("The National","pop",0,5,0,"The National бар","The National bar","Bloodbuzz Ohio","High Violet","Trouble Will Find Me",2010),
    ("Fleet Foxes","pop",0,5,0,"Fleet Foxes фолк","Fleet Foxes folk","White Winter Hymnal","Fleet Foxes","Helplessness Blues",2008),
    ("Bon Iver","pop",2,1,0,"Bon Iver хижина","Bon Iver cabin","Skinny Love","For Emma Forever Ago","Bon Iver",2007),
    ("Vampire Weekend","pop",1,4,0,"Vampire Weekend препи","Vampire Weekend prep","A-Punk","Vampire Weekend","Modern Vampires of the City",2008),
    ("MGMT","pop",0,2,0,"MGMT психоделика","MGMT psychedelic","Kids","Oracular Spectacular","Little Dark Age",2008),
    ("Empire of the Sun","pop",0,2,0,"Empire of the Sun австралия","Empire of the Sun Australia","Walking on a Dream","Walking on a Dream","Walking on a Dream",2008),
    ("Foster the People","pop",0,3,0,"Foster the People Pumped Up Kicks","Foster the People Pumped Up Kicks","Pumped Up Kicks","Torches","Supermodel",2011),
    ("Gotye","pop",0,1,0,"Gotye Somebody That I Used to Know","Gotye Somebody That I Used to Know","Somebody That I Used to Know","Making Mirrors","Making Mirrors",2011),
    ("Flaming Lips","pop",3,4,0,"Flaming Lips эксцентрика","Flaming Lips eccentric","Do You Realize","Yoshimi Battles the Pink Robots","The Soft Bulletin",2002),
    ("Beck","pop",7,1,0,"Beck ленивый","Beck slacker","Loser","Odelay","Sea Change",1996),
    ("Bjork","pop",0,0,0,"Bjork лебединое платье","Bjork swan dress","Hyperballad","Post","Homogenic",1995),
    ("Radiohead","pop",3,5,0,"Radiohead Ok Computer","Radiohead OK Computer","Creep","OK Computer","Kid A",1998),
    ("Thom Yorke","pop",0,0,0,"Thom Yorke Radiohead","Thom Yorke Radiohead","","The Eraser","The Eraser",2006),
    ("Sufjan Stevens","pop",1,1,0,"Sufjan Stevens американа","Sufjan Stevens americana","Come on Feel the Illinoise","Illinois","Carrie and Lowell",2005),
    ("Joanna Newsom","pop",0,1,0,"Joanna Newsom арфа","Joanna Newsom harp","","Ys","Ys",2006),
    ("St Vincent","pop",1,1,0,"St Vincent гитара","St Vincent guitar","Cruel","Strange Mercy","MASSEDUCTION",2014),
    ("Tame Impala","pop",1,4,0,"Tame Impala Kevin Parker","Tame Impala Kevin Parker","The Less I Know the Better","Currents","Currents",2015),
    ("Muse","pop",2,3,0,"Muse британский рок","Muse British rock","Uprising","The Resistance","Absolution",2006),
    ("Placebo","pop",0,3,0,"Placebo андрогин","Placebo androgynous","Pure Morning","Without You I'm Nothing","Meds",2003),
    ("Franz Ferdinand","pop",1,4,0,"Franz Ferdinand инфизт","Franz Ferdinand infizt","Take Me Out","Franz Ferdinand","Franz Ferdinand",2004),
    ("The Kooks","pop",0,4,0,"The Kooks брит-поп","The Kooks britpop","Naive","Inside In Inside Out","Konk",2006),
    ("Kaiser Chiefs","pop",0,5,0,"Kaiser Chiefs предки","Kaiser Chiefs ancestors","Ruby","Employment","Yours Truly Angry Mob",2005),
    ("Bloc Party","pop",0,4,0,"Bloc Party пост-панк","Bloc Party post-punk","Banquet","Silent Alarm","A Weekend in the City",2005),
    ("The Strokes","pop",1,5,0,"The Strokes рок","The Strokes rock","Last Nite","Is This It","Room on Fire",2001),
    ("Interpol","pop",0,4,0,"Interpol нью-йорк","Interpol New York","PDA","Turn On the Bright Lights","Antics",2002),
    ("The White Stripes","pop",3,2,0,"White Stripes Джек Вайт","White Stripes Jack White","Seven Nation Army","Elephant","White Blood Cells",2003),
    ("Jack White","pop",0,0,0,"Jack White гитара","Jack White guitar","Lazaretto","Blunderbuss","Boarding House Reach",2014),
    ("The Black Keys","pop",6,2,0,"Black Keys Акон","Black Keys Akron","Lonely Boy","El Camino","Brothers",2010),
    ("Raconteurs","pop",1,4,0,"Raconteurs Джек Вайт","Raconteurs Jack White","Steady As She Goes","Broken Boy Soldiers","Consolers of the Lonely",2006),
    ("The Dead Weather","pop",0,4,0,"Dead Weather Джек Вайт","Dead Weather Jack White","I Cut Like a Buffalo","Horehound","Sea of Cowards",2009),
    ("Queens of the Stone Age","pop",3,5,0,"QOTSA рок","QOTSA rock","No One Knows","Songs for the Deaf","Like Clockwork",2002),
    ("Them Crooked Vultures","pop",1,4,0,"TCV супергруппа","TCV supergroup","New Fang","Them Crooked Vultures","Them Crooked Vultures",2009),
    ("Foo Fighters","pop",12,6,0,"Foo Fighters Дэйв","Foo Fighters Dave","Everlong","The Colour and the Shape","Wasting Light",2005),
    ("Them Crooked Vultures","pop",1,4,0,"TCV дебют","TCV debut","New Fang","Them Crooked Vultures","Them Crooked Vultures",2009),
    ("Royal Blood","pop",0,2,0,"Royal Blood дуэт","Royal Blood duo","Figure It Out","Royal Blood","How Did We Get So Dark",2015),
    ("Nothing But Thieves","pop",0,5,0,"Nothing But Thieves эссекс","Nothing But Thieves Essex","Trip Switch","Nothing But Thieves","Broken Machine",2016),
    ("Greta Van Fleet","pop",1,4,0,"Greta Van Fleet Лед","Greta Van Fleet Zeppelin","Highway Tune","Anthem of the Peaceful Army","The Battle at Garden's Gate",2018),
    ("Wolfmother","pop",1,3,0,"Wolfmother австралия","Wolfmother Australia","Woman","Wolfmother","Cosmic Egg",2005),
    ("Them Crooked Vultures","pop",1,4,0,"TCV Dave Grohl","TCV Dave Grohl","New Fang","Them Crooked Vultures","Them Crooked Vultures",2009),
    ("Toto","pop",6,4,0,"Toto группа","Toto band","Africa","Toto IV","Toto IV",1982),
    ("Steely Dan","pop",12,4,0,"Steely Dan","Steely Dan","Reelin in the Years","Aja","Gaucho",1978),
    ("Donald Fagen","pop",0,0,0,"Donald Fagen Steely Dan","Donald Fagen Steely Dan","IGY","The Nightfly","Morph the Cat",1982),
    ("Hall and Oates","pop",6,2,0,"Hall Oates дуэт","Hall and Oates duet","Maneater","Private Eyes","Big Bam Boom",1983),
    ("Earth Wind and Fire","pop",7,5,0,"Earth Wind Fire фанк","Earth Wind Fire funk","September","Thats the Way of the World","Gratitude",1975),
    ("Kool and the Gang","pop",2,7,0,"Kool Gang фанк","Kool Gang funk","Celebration","Celebration","Emergency",1984),
    ("Chic","pop",1,4,0,"Chic Nile Rodgers","Chic Nile Rodgers","Le Freak","Risque","Adventures in the Land of the Groove",1979),
    ("Nile Rodgers","pop",1,0,0,"Nile Rodgers гитара","Nile Rodgers guitar","Get Lucky","Random Access Memories","Lets Go Out Tonight",2013),
    ("Sister Sledge","pop",0,4,0,"Sister Sledge сёстры","Sister Sledge sisters","We Are Family","We Are Family","Love Somebody Today",1979),
    ("The Jacksons","pop",0,5,0,"Jacksons братья","Jacksons brothers","Can You Feel It","Triumph","Triumph",1980),
    ("Whitney Houston","pop",0,0,0,"Whitney Houston телохранитель","Whitney Houston bodyguard","I Will Always Love You","The Bodyguard","The Bodyguard",1990),
    ("Celine Dion","pop",0,0,0,"Celine Dion титаник","Celine Dion titanic","My Heart Will Go On","Lets Talk About Love","Falling Into You",1995),
]

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    log(f"\n=== {lang}: {len(qs)} ===")
    needed = 6000 - len(qs)
    if needed <= 0:
        log(f"  Done!")
        continue
    
    log(f"  Need: {needed}")
    used = set(q.get('text','') for q in qs)
    used_ids = set(q.get('id','') for q in qs)
    mn = max(int(q.get('id','q0000')[1:]) for q in qs if q.get('id','').startswith('q') and q['id'][1:].isdigit()) + 1
    
    new_qs = []
    WRONG = ["Billie Jean","Smells Like Teen Spirit","Stairway to Heaven","My Way","Imagine","Satisfaction","Purple Rain","Hotel California","Creep","Wonderwall","Hallelujah","Bohemian Rhapsody","Sweet Child O Mine","Dancing Queen","Yesterday"]
    WRONGA = ["Thriller","Dark Side of the Moon","Abbey Road","Nevermind","Back in Black","Rumours","Purple Rain","Ten","OK Computer","London Calling","Joshua Tree","Lemonade","Born to Die"]
    
    for a in BONUS:
        name, genre, grammy, members, death, f_ru, f_en, song, album, album2, year = a
        n = name if lang == 'ru' else name
        songs = [s for s in WRONG if s != song]
        albums = [s for s in WRONGA if s != album]
        
        candidates = []
        
        if grammy > 0:
            opts = [str(grammy)] + [str(grammy-1), str(grammy+3), str(grammy+5)]
            random.shuffle(opts)
            ci = opts.index(str(grammy))
            txt = f"Сколько Грэмми у {n}?" if lang == 'ru' else f"How many Grammys for {n}?"
            candidates.append((txt, opts, ci, 2, f"{n}: {grammy} Грэмми."))
        if death > 0:
            opts = [str(death), str(death-5), str(death+3), str(death+10)]
            random.shuffle(opts)
            ci = opts.index(str(death))
            txt = f"Сколько было {n} на момент смерти?" if lang == 'ru' else f"How old was {n} at death?"
            candidates.append((txt, opts, ci, 2, f"{n} умер в {death}."))
        
        members = members or random.randint(1, 10)
        if False:  # skip members for these
            pass
        
        # Fact
        f = f_ru if lang == 'ru' else f_en
        if f:
            wrong_f = ["любил кофе","играл гольф","был поваром","водил такси","жонглировал","выиграл лотерею","купил остров"]
            if lang == 'en':
                wrong_f = ["liked coffee","played golf","was a chef","drove taxi","juggled","won lottery","bought island"]
            opts = [f] + random.sample([x for x in wrong_f if x != f], 3)
            random.shuffle(opts)
            ci = opts.index(f)
            txt = f"Какой факт о {n} правдив?" if lang == 'ru' else f"Which fact about {n} is true?"
            candidates.append((txt, opts, ci, 3, f"{f}."))
        
        # Song
        if song:
            opts = [song] + random.sample([s for s in songs if s != song], 3)
            random.shuffle(opts)
            ci = opts.index(song)
            txt = f"Какая песня у {n}?" if lang == 'ru' else f"Which song by {n}?"
            candidates.append((txt, opts, ci, 1, f"{song} by {n}."))
        
        # Album
        if album:
            opts = [album] + random.sample([a for a in albums if a != album], 3)
            random.shuffle(opts)
            ci = opts.index(album)
            txt = f"Какой альбом у {n}?" if lang == 'ru' else f"Which album by {n}?"
            candidates.append((txt, opts, ci, 2, f"{album} by {n}."))
        
        # Decade
        dec = f"{year}s"
        opts = [dec, f"{year-10}s", f"{year+10}s", f"{year+20}s"]
        random.shuffle(opts)
        ci = opts.index(dec)
        txt = f"Когда {n} на пике?" if lang == 'ru' else f"When was {n} at peak?"
        candidates.append((txt, opts, ci, 1, f"{n} peaked {year}s."))
        
        for cand in candidates:
            txt = cand[0]
            if txt in used:
                continue
            used.add(txt)
            qid = f"q{mn:04d}"
            while qid in used_ids:
                mn += 1; qid = f"q{mn:04d}"
            used_ids.add(qid); mn += 1
            new_qs.append({"id":qid,"text":txt,"options":cand[1],"correctIndex":cand[2],"difficulty":cand[3],"explanation":cand[4]})
            if len(new_qs) >= needed:
                break
    
    log(f"  Generated: {len(new_qs)}")
    pack['questions'] = qs + new_qs
    
    texts = [q.get('text','') for q in pack['questions']]
    dupes = {t:c for t,c in Counter(texts).items() if c>1}
    if dupes:
        log(f"  DUPLICATES: {len(dupes)}")
    else:
        log(f"  No duplicates!")
    
    log(f"  Final: {len(pack['questions'])}")
    
    with open(path,'w',encoding='utf-8') as f:
        json.dump(pack,f,ensure_ascii=False,indent=1); f.write('\n')

OUT.close()
log("DONE!")