#!/usr/bin/env python3
"""
MUSIC PACK RECONSTRUCTION v2 — guaranteed unique questions.
"""
import json, os, re, random, sys
from collections import Counter

random.seed(20261128)

# ---- UTILITY ----
OUT_FILE = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    'scripts', 'reconstruct_v2_report.txt'), 'w', encoding='utf-8')

def log(msg):
    print(str(msg), flush=True)
    OUT_FILE.write(str(msg) + '\n')
    OUT_FILE.flush()

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---- ARTIST DATABASE ----
# (ru_name, en_name, genre, grammy, members, death_age, ru_fact, en_fact, album, song, peak_year, ru_record, en_record)
ARTISTS = [
    # POP
    ("Майкл Джексон","Michael Jackson","pop",13,5,50,"имел синдром витилиго и носил перчатку","had vitiligo and wore one glove","Thriller","Billie Jean",1983,"продал 750 млн копий","sold 750 million copies"),
    ("Мадонна","Madonna","pop",7,0,0,"носила конический бюстгальтер","wore cone-shaped bras","Like a Virgin","Like a Prayer",1985,"самая продаваемая певица 400 млн","best-selling female 400M"),
    ("Бейонсе","Beyonce","pop",32,0,0,"держит рекорд по Грэмми среди женщин","holds record for most Grammys by a woman","Lemonade","Single Ladies",2010,"32 Грэмми за карьеру","32 Grammy wins"),
    ("Тейлор Свифт","Taylor Swift","pop",14,0,0,"кот назван Мередит Грей в честь сериала","cat named after Grey's Anatomy character","1989","Shake It Off",2014,"4 альбома года на Грэмми","4 Album of the Year wins"),
    ("Леди Гага","Lady Gaga","pop",13,0,0,"носила платье из сырого мяса на VMA","wore a meat dress to the VMAs","The Fame","Bad Romance",2010,"Оскар за песню Shallow","Oscar for Shallow"),
    ("Рианна","Rihanna","pop",9,0,0,"стала миллиардером через косметику Fenty","became a billionaire through Fenty Beauty","Anti","Umbrella",2010,"14 песен №1 в Billboard","14 Billboard #1s"),
    ("Адель","Adele","pop",16,0,0,"похудела на 45 кг после развода","lost 45 kg after divorce","21","Someone Like You",2015,"альбом 21 продан 31 млн копий","21 sold 31 million"),
    ("Бритни Спирс","Britney Spears","pop",1,0,0,"брилась наголо в 2007","shaved her head in 2007","...Baby One More Time","...Baby One More Time",2000,"поп-принцесса 2000-х","pop princess of 2000s"),
    ("Элвис Пресли","Elvis Presley","pop",3,0,42,"познакомился с женой когда ей было 14","met his wife when she was 14","Elvis Presley","Jailhouse Rock",1957,"600 млн записей продано","600M records sold"),
    ("Принс","Prince","pop",7,0,57,"сменил имя на символ чтобы разорвать контракт","changed name to a symbol to break contract","Purple Rain","Purple Rain",1985,"Purple Rain 13 млн копий","Purple Rain 13M copies"),
    ("Уитни Хьюстон","Whitney Houston","pop",6,0,48,"гимн США в 1991 попал в чарты","1991 anthem performance charted","The Bodyguard","I Will Always Love You",1990,"6 Грэмми за карьеру","6 Grammy awards"),
    ("Мэрайя Кэри","Mariah Carey","pop",5,0,0,"All I Want for Christmas приносит $100 млн в год","All I Want for Christmas earns $100M yearly","Merry Christmas","All I Want for Christmas",1995,"19 песен №1 в Billboard","19 Billboard #1s"),
    ("Фредди Меркьюри","Freddie Mercury","pop",4,4,45,"родился в Занзибаре","born in Zanzibar","A Night at the Opera","Bohemian Rhapsody",1980,"Queen продали 300 млн копий","Queen sold 300M copies"),
    ("Элтон Джон","Elton John","pop",5,0,0,"подрался с Джоном Ленноном в баре","fought John Lennon in a bar","Goodbye Yellow Brick Road","Rocket Man",1975,"5 Грэмми и Оскар","5 Grammys and an Oscar"),
    ("Бруно Марс","Bruno Mars","pop",11,0,0,"настоящее имя Питер Эрнандес","real name Peter Hernandez","24K Magic","Uptown Funk",2015,"Uptown Funk 1 млрд просмотров","Uptown Funk 1B views"),
    ("Дуа Липа","Dua Lipa","pop",3,0,0,"отец играл в рок-группе в Косово","father played in a Kosovo rock band","Future Nostalgia","Don't Start Now",2020,"Future Nostalgia на Грэмми","Future Nostalgia won Grammy"),
    ("Шакира","Shakira","pop",4,0,0,"написала первую песню в 8 лет","wrote first song at age 8","Laundry Service","Hips Don't Lie",2005,"Hips Don't Lie 1 млрд просмотров","Hips Don't Lie 1B views"),
    ("Билли Айлиш","Billie Eilish","pop",9,0,0,"записывала альбом в спальне с братом","recorded debut album in her bedroom","When We All Fall Asleep","bad guy",2021,"самая молодая обладательница Оскара","youngest Oscar winner for song"),
    ("Селин Дион","Celine Dion","pop",5,0,0,"пела для папы римского в 13 лет","sang for the Pope at age 13","Let's Talk About Love","My Heart Will Go On",1995,"My Heart Will Go On 2 млрд","My Heart Will Go On 2B"),
    ("Шер","Cher","pop",3,0,0,"выиграла Оскар в 60 лет","won an Oscar at age 60","Believe","Believe",1998,"Бельё автотюн сделал хит","Believe pioneered Auto-Tune"),
    ("Лана Дель Рей","Lana Del Rey","pop",2,0,0,"выступала в маленьких клубах Нью-Йорка","performed in small NYC clubs","Born to Die","Summertime Sadness",2014,"альбом Born to Die 7 млн","Born to Die 7M copies"),
    ("Гарри Стайлз","Harry Styles","pop",3,0,0,"был в One Direction","was in One Direction","Harry's House","As It Was",2022,"1 Грэмми за альбом года","1 Grammy for Album of Year"),
    ("Джастин Бибер","Justin Bieber","pop",2,0,0,"найден на YouTube в 13 лет","discovered on YouTube at age 13","Purpose","Sorry",2012,"Baby 2 млрд просмотров","Baby 2B views on YouTube"),
    ("Кайли Миноуг","Kylie Minogue","pop",2,0,0,"победила рак груди","beat breast cancer","Fever","Can't Get You Out of My Head",2003,"Can't Get You Out of My Head 1 млн","Can't Get You Out of My Head 1M"),
    
    # ROCK
    ("Queen","Queen","rock",4,4,0,"Богемская рапсодия длится 5:55","Bohemian Rhapsody is 5:55 long","A Night at the Opera","Bohemian Rhapsody",1978,"продали 300 млн копий","sold 300M copies"),
    ("Битлз","The Beatles","rock",4,4,0,"Йоко Оно развалила группу","Yoko Ono broke up the band","Sgt. Pepper's","Hey Jude",1965,"183 млн альбомов в США","183M albums in the US"),
    ("Лед Зеппелин","Led Zeppelin","rock",0,4,0,"Stairway to Heaven не выпускали синглом","Stairway to Heaven never released as single","Led Zeppelin IV","Stairway to Heaven",1973,"IV альбом 37 млн копий","IV album 37M copies"),
    ("Пинк Флойд","Pink Floyd","rock",0,5,0,"Dark Side of the Moon 937 недель в чартах","Dark Side of the Moon 937 weeks on charts","The Dark Side of the Moon","Comfortably Numb",1975,"The Wall 30 млн копий","The Wall 30M copies"),
    ("Роллинг Стоунз","The Rolling Stones","rock",4,4,0,"логотип-язык создан в 1970","tongue logo designed in 1970","Sticky Fingers","Satisfaction",1970,"выступают с 1962 года","performing since 1962"),
    ("Нирвана","Nirvana","rock",3,3,0,"Nevermind вышел 24.09.1991","Nevermind released 9/24/1991","Nevermind","Smells Like Teen Spirit",1991,"Nevermind 30 млн копий","Nevermind 30M copies"),
    ("Foo Fighters","Foo Fighters","rock",12,6,0,"Дэйв Грол записал первый альбом один","Dave Grohl recorded first album alone","The Colour and the Shape","Everlong",2005,"12 Грэмми за карьеру","12 Grammy awards"),
    ("AC/DC","AC/DC","rock",1,5,0,"Бон Скотт умер до выхода Back in Black","Bon Scott died before Back in Black","Back in Black","Highway to Hell",1980,"Back in Black 50 млн копий","Back in Black 50M copies"),
    ("The Who","The Who","rock",5,5,0,"Пит Таунсенд разбил 1000+ гитар","Pete Townshend smashed 1000+ guitars","Who's Next","My Generation",1970,"опера Tommy в 1969","rock opera Tommy 1969"),
    ("U2","U2","rock",22,4,0,"Bono пишет под псевдонимом","Bono writes under pseudonym","The Joshua Tree","With or Without You",1987,"рекорд Грэмми у группы","most Grammys by a band"),
    ("Радиохед","Radiohead","rock",3,5,0,"OK Computer в заброшенном особняке","OK Computer in haunted mansion","OK Computer","Creep",1998,"Kid A изменил рок","Kid A changed rock"),
    ("Guns N Roses","Guns N' Roses","rock",2,5,0,"Axl Rose выходил на сцену с опозданием","Axl Rose arrived late to shows","Appetite for Destruction","Sweet Child O' Mine",1993,"Appetite 30 млн копий","Appetite 30M copies"),
    ("Брюс Спрингстин","Bruce Springsteen","rock",20,0,0,"Born in the USA ошибочно считают патриотичной","Born in the USA mistaken as patriotic","Born in the USA","Born to Run",1984,"20 Грэмми за карьеру","20 Grammys"),
    ("Green Day","Green Day","rock",5,4,0,"Dookie записан за 3 недели","Dookie recorded in 3 weeks","American Idiot","Boulevard of Broken Dreams",2004,"American Idiot 16 млн","American Idiot 16M"),
    ("Pearl Jam","Pearl Jam","rock",3,5,0,"бойкотировали Ticketmaster 10 лет","boycotted Ticketmaster for 10 yrs","Ten","Alive",1992,"Ten 13 млн копий","Ten 13M copies"),
    ("Oasis","Oasis","rock",0,5,0,"братья Галлахер дрались на ножах","Gallagher brothers fought with knives","Morning Glory","Wonderwall",1996,"Wonderwall классика брит-попа","Wonderwall britpop classic"),
    ("Колдплей","Coldplay","rock",9,4,0,"Yellow написана за 10 минут","Yellow written in 10 minutes","A Rush of Blood to the Head","Viva la Vida",2005,"Viva la Vida 10 млн","Viva la Vida 10M"),
    ("Arctic Monkeys","Arctic Monkeys","rock",1,4,0,"прославились через MySpace","became famous through MySpace","AM","Do I Wanna Know",2007,"AM 5 млн копий","AM 5M copies"),
    ("Aerosmith","Aerosmith","rock",4,5,0,"Walk This Way с Run-DMC хит","Walk This Way with Run-DMC hit","Toys in the Attic","Dream On",1985,"I Don't Wanna Miss a Thing Оскар","I Don't Wanna Miss a Thing Oscar"),
    ("The Clash","The Clash","rock",0,4,0,"London Calling о глобальных проблемах","London Calling about global issues","London Calling","Should I Stay",1980,"альбом London Calling 5 млн","London Calling 5M"),
    
    # METAL
    ("Metallica","Metallica","metal",9,4,0,"басист Клифф Бёртон погиб в ДТП","bassist Cliff Burton died in bus crash","Master of Puppets","Enter Sandman",1988,"9 Грэмми за карьеру","9 Grammys"),
    ("Slayer","Slayer","metal",0,4,0,"Том Арайя работал ветеринаром","Tom Araya worked as a vet","Reign in Blood","Raining Blood",1992,"Reign in Blood 19 минут","Reign in Blood 19 minutes"),
    ("Iron Maiden","Iron Maiden","metal",0,6,0,"маскот Эдди на всех обложках","mascot Eddie on all covers","The Number of the Beast","The Trooper",1985,"40 млн альбомов продано","40M albums sold"),
    ("Slipknot","Slipknot","metal",1,9,0,"9 участников в масках на сцене","9 members in masks on stage","Iowa","Duality",2005,"All Hope Is Gone №1 Billboard","All Hope Is Gone #1 Billboard"),
    ("Black Sabbath","Black Sabbath","metal",1,4,0,"Тони Айомми играл без пальцев","Tony Iommi played without fingertips","Paranoid","Paranoid",1971,"Paranoid за 2 дня записан","Paranoid recorded in 2 days"),
    ("Judas Priest","Judas Priest","metal",0,5,0,"Роб Хэлфорд вышел из шкафа в 1998","Rob Halford came out in 1998","British Steel","Breaking the Law",1980,"Breaking the Law 3 аккорда","Breaking the Law 3 chords"),
    ("Motorhead","Motorhead","metal",0,3,0,"Лемми пил Jack Daniels ежедневно","Lemmy drank Jack Daniels daily","Ace of Spades","Ace of Spades",1981,"20 альбомов за 30 лет","20 albums in 30 years"),
    ("Pantera","Pantera","metal",0,4,0,"Anselmo охотился на бизонов","Anselmo hunted bison","Cowboys from Hell","Walk",1994,"Cowboys from Hell 1 млн","Cowboys from Hell 1M"),
    ("Rammstein","Rammstein","metal",0,6,0,"Тилль был олимпийским пловцом","Till was Olympic swimmer","Mutter","Du Hast",2000,"Du Hast международный хит","Du Hast international hit"),
    ("Tool","Tool","metal",4,5,0,"альбом 10000 Days о матери","10000 Days about Maynard's mother","Lateralus","Schism",2006,"4 Грэмми за карьеру","4 Grammys"),
    ("Megadeth","Megadeth","metal",0,4,0,"Mustaine уволен из Metallica","Mustaine fired from Metallica","Rust in Peace","Symphony of Destruction",1992,"Rust in Peace 2 млн","Rust in Peace 2M"),
    ("Marilyn Manson","Marilyn Manson","metal",0,4,0,"сломал рёбра на концерте","broke ribs during concert","Antichrist Superstar","The Beautiful People",1998,"Antichrist Superstar 2 млн","Antichrist Superstar 2M"),
    ("Opeth","Opeth","metal",0,5,0,"Микаэль рыбак и комик","Mikael fisherman and comedian","Blackwater Park","The Drapery Falls",2005,"Blackwater Park 600 тыс","Blackwater Park 600K"),
    ("Sepultura","Sepultura","metal",0,4,0,"Max ушёл в Soulfly","Max left to start Soulfly","Roots","Roots Bloody Roots",1994,"Roots 1 млн копий","Roots 1M copies"),
    
    # HIP-HOP
    ("Тупак","Tupac Shakur","hiphop",0,0,25,"застрелен в Вегасе 13.09.1996","shot in Las Vegas 9/13/1996","All Eyez on Me","California Love",1996,"75 млн копий продано","75M records sold"),
    ("Notorious BIG","The Notorious B.I.G.","hiphop",0,0,24,"убит через 6 мес после Тупака","killed 6 months after Tupac","Ready to Die","Juicy",1994,"Ready to Die 6 млн","Ready to Die 6M"),
    ("Jay-Z","Jay-Z","hiphop",24,0,0,"первый рэпер-миллиардер","first rapper billionaire","The Blueprint","99 Problems",2003,"24 Грэмми за карьеру","24 Grammys"),
    ("Канье Уэст","Kanye West","hiphop",24,0,0,"прервал Тейлор на VMA 2009","interrupted Taylor at 2009 VMAs","My Beautiful Dark Twisted Fantasy","Stronger",2010,"College Dropout 3 млн","College Dropout 3M"),
    ("Эминем","Eminem","hiphop",15,0,0,"Оскар за Lose Yourself","Oscar for Lose Yourself","The Marshall Mathers LP","Lose Yourself",2003,"220 млн записей продано","220M records sold"),
    ("Кендрик Ламар","Kendrick Lamar","hiphop",17,0,0,"DAMN получил Пулитцера","DAMN won Pulitzer Prize","To Pimp a Butterfly","HUMBLE",2017,"17 Грэмми за 10 лет","17 Grammys in 10 years"),
    ("Дрейк","Drake","hiphop",5,0,0,"актёр в сериале Degrassi","actor on Degrassi","Scorpion","Hotline Bling",2016,"God's Plan 1 млрд стримов","God's Plan 1B streams"),
    ("Лил Уэйн","Lil Wayne","hiphop",5,0,0,"тату на лице","face tattoos","Tha Carter III","Lollipop",2010,"Tha Carter III 3.5 млн","Tha Carter III 3.5M"),
    ("Ники Минаж","Nicki Minaj","hiphop",0,0,0,"отец сидел за убийство","father imprisoned for murder","Pink Friday","Super Bass",2014,"Anaconda 1 млрд просмотров","Anaconda 1B views"),
    ("Outkast","Outkast","hiphop",6,2,0,"Speakerboxxx/The Love Below двойной","Speakerboxxx/The Love Below double album","Speakerboxxx","Hey Ya",2004,"Hey Ya 10 млн копий","Hey Ya 10M"),
    ("Wu-Tang Clan","Wu-Tang Clan","hiphop",2,10,0,"10 участников в группе","10 members in the group","Enter the Wu-Tang","C.R.E.A.M.",1997,"дебютный альбом 8 млн","debut album 8M"),
    ("Dr. Dre","Dr. Dre","hiphop",7,0,0,"основал Death Row Records","founded Death Row Records","The Chronic","Still D.R.E.",1992,"The Chronic 10 млн","The Chronic 10M"),
    ("Снуп Догг","Snoop Dogg","hiphop",0,0,0,"был бандитом Crips","was a Crips gang member","Doggystyle","Gin and Juice",1996,"Doggystyle 11 млн","Doggystyle 11M"),
    ("Nas","Nas","hiphop",0,0,0,"Illmatic в 20 лет","Illmatic at age 20","Illmatic","N.Y. State of Mind",1994,"Illmatic признан шедевром","Illmatic considered masterpiece"),
    ("Лорин Хилл","Lauryn Hill","hiphop",8,0,0,"5 Грэмми за одну ночь","5 Grammys in one night","Miseducation","Doo Wop",1998,"Miseducation 20 млн","Miseducation 20M"),
    ("Карди Би","Cardi B","hiphop",1,0,0,"была стриптизёршей","was a stripper","Invasion of Privacy","Bodak Yellow",2020,"Bodak Yellow 1 млн","Bodak Yellow 1M"),
    ("Tyler the Creator","Tyler, the Creator","hiphop",3,0,0,"Goblin в 19 лет","Goblin at age 19","IGOR","See You Again",2021,"IGOR Грэмми 2020","IGOR Grammy 2020"),
    
    # ELECTRONIC
    ("Daft Punk","Daft Punk","electronic",4,2,0,"никогда без шлема","never seen without helmet","Random Access Memories","Get Lucky",2004,"RAM 5 млн копий","RAM 5M copies"),
    ("Aphex Twin","Aphex Twin","electronic",0,1,0,"Windowlicker написан в 14","Windowlicker at age 14","Selected Ambient Works","Windowlicker",2005,"электронная икона","electronic icon"),
    ("Deadmau5","Deadmau5","electronic",0,1,0,"шлем мыши его защита","mouse helmet his trademark","4x4=12","Strobe",2012,"Strobe 100 млн","Strobe 100M"),
    ("Moby","Moby","electronic",0,1,0,"веган и активист","vegan activist","Play","Porcelain",2000,"Play все треки лиценз","Play all tracks licensed"),
    ("The Chemical Brothers","The Chemical Brothers","electronic",3,2,0,"Dig Your Own Hole №1 UK","Dig Your Own Hole #1 UK","Dig Your Own Hole","Hey Boy Hey Girl",1999,"3 Грэмми за карьеру","3 Grammys"),
    ("M83","M83","electronic",0,1,0,"названа в честь галактики","named after galaxy","Hurry Up We're Dreaming","Midnight City",2011,"Midnight City 500 млн","Midnight City 500M"),
    ("Армин ван Бюрен","Armin van Buuren","electronic",0,1,0,"A State of Trance с 2001","A State of Trance since 2001","Imagine","This Is What It Feels Like",2015,"5 лет №1 DJ Mag","5 years #1 DJ Mag"),
    ("Tiёsto","Tiёsto","electronic",0,1,0,"открывал Олимпиаду 2004","opened 2004 Olympics","Elements of Life","Adagio for Strings",2007,"самый титулованный DJ","most decorated DJ"),
    ("Мартин Гаррикс","Martin Garrix","electronic",0,1,0,"самый молодой №1 DJ Mag в 18","youngest #1 DJ Mag at 18","Sentio","Animals",2018,"Animals 1 млрд YouTube","Animals 1B YouTube"),
    ("Skrillex","Skrillex","electronic",8,1,0,"пел в метал-группе","sang in metal band","Scary Monsters","Bangarang",2014,"8 Грэмми за карьеру","8 Grammys"),
    ("Calvin Harris","Calvin Harris","electronic",2,1,0,"самый высокооплачиваемый DJ","highest paid DJ","Motion","Summer",2014,"Summer 1.5 млрд стримов","Summer 1.5B streams"),
    ("Avicii","Avicii","electronic",0,1,28,"умер в Омане в 28","died in Oman at 28","True","Wake Me Up",2015,"Wake Me Up 2 млрд стримов","Wake Me Up 2B streams"),
    ("Fatboy Slim","Fatboy Slim","electronic",1,1,0,"Praise You клип в супермаркете","Praise You video in supermarket","You've Come a Long Way Baby","Praise You",2000,"Praise You 10 млн","Praise You 10M"),
    ("Kraftwerk","Kraftwerk","electronic",3,4,0,"первые с роботами на сцене","first with robots on stage","Autobahn","Das Model",1978,"Autobahn 25 минут","Autobahn 25 minutes"),
    ("The Prodigy","The Prodigy","electronic",2,5,0,"Кит Флинт повесился в 2019","Keith Flint died 2019","The Fat of the Land","Firestarter",1998,"Firestarter 3 млн","Firestarter 3M"),
    
    # JAZZ
    ("Майлз Дэвис","Miles Davis","jazz",9,0,65,"изобрёл кул-джаз и фьюжн","invented cool jazz and fusion","Kind of Blue","So What",1959,"Kind of Blue 5 млн","Kind of Blue 5M"),
    ("Джон Колтрейн","John Coltrane","jazz",0,0,40,"умер от рака в 40","died of cancer at 40","A Love Supreme","My Favorite Things",1965,"A Love Supreme шедевр","A Love Supreme masterpiece"),
    ("Луи Армстронг","Louis Armstrong","jazz",3,0,69,"пел с зажатым носом","sang with pinched nose","Ella and Louis","What a Wonderful World",1955,"Hello Dolly №1 в 1964","Hello Dolly #1 1964"),
    ("Дюк Эллингтон","Duke Ellington","jazz",12,0,75,"1999 композиций","1999 compositions","Ellington at Newport","Take the A Train",1945,"12 Грэмми","12 Grammys"),
    ("Чарли Паркер","Charlie Parker","jazz",1,0,34,"играл на сломанном саксофоне","played broken sax","Bird and Diz","Ornithology",1948,"изобрёл бибоп","invented bebop"),
    ("Телониус Монк","Thelonious Monk","jazz",1,0,64,"играл локтями на рояле","played piano with elbows","Brilliant Corners","Round Midnight",1958,"Round Midnight стандарт","Round Midnight standard"),
    ("Херби Хэнкок","Herbie Hancock","jazz",15,0,0,"снимался в кино","acted in films","Head Hunters","Chameleon",1973,"Chameleon 15 минут","Chameleon 15 min"),
    ("Диззи Гиллеспи","Dizzy Gillespie","jazz",2,0,75,"щёки до 2 футов при игре","cheeks to 2 feet when playing","Afro-Cuban Jazz","A Night in Tunisia",1952,"изобрёл бибоп","invented bebop"),
    ("Элла Фицджеральд","Ella Fitzgerald","jazz",14,0,78,"14 Грэмми за карьеру","14 Grammys","Ella Fitzgerald Sings Gershwin","Summertime",1960,"First Lady of Song","First Lady of Song"),
    ("Нина Симон","Nina Simone","jazz",1,0,70,"пианистка и активистка","pianist and activist","I Put a Spell on You","Feeling Good",1965,"Feeling Good 500 млн стримов","Feeling Good 500M streams"),
    ("Билли Холидей","Billie Holiday","jazz",3,0,44,"Strange Fruit про линчевание","Strange Fruit about lynching","Lady in Satin","Strange Fruit",1940,"Strange Fruit главная песня","Strange Fruit her legacy"),
    ("Чет Бейкер","Chet Baker","jazz",0,0,59,"потерял зубы в драке","lost teeth in a fight","Chet Baker Sings","My Funny Valentine",1960,"моя забавная любовь","My Funny Valentine"),
    ("Орнетт Коулман","Ornette Coleman","jazz",2,0,85,"изобрёл фри-джаз","invented free jazz","Shape of Jazz to Come","Lonely Woman",1965,"Пулитцер 2007","Pulitzer 2007"),
]

# Build by genre
BY_GENRE = {}
for a in ARTISTS:
    g = a[2]
    if g not in BY_GENRE:
        BY_GENRE[g] = []
    BY_GENRE[g].append(a)

# Generate ALL possible questions per artist
FALSE_RU = ["любил кофе с молоком","играл в гольф","собрал 1000 пар кроссовок","работал почтальоном","был шеф-поваром","водил такси","записал альбом за ночь","спал 2 часа","ни разу не летал","жонглировал","выиграл лотерею $10 млн","купил остров"]
FALSE_EN = ["liked coffee with milk","played golf","collected 1000 sneakers","was a mailman","was a chef","drove a taxi","recorded album in one night","slept 2 hours","never flew a plane","juggled","won $10M lottery","bought an island"]

WRONG_SONGS_RU = ["Yesterday","Smells Like Teen Spirit","Stairway to Heaven","Bohemian Rhapsody","Imagine","Billie Jean","Like a Rolling Stone","Hotel California","Satisfaction","Purple Rain","Creep","Wonderwall"]
WRONG_ALBUMS_RU = ["Thriller","The Dark Side of the Moon","Abbey Road","Nevermind","Back in Black","Rumours","Hotel California","Purple Rain","Sgt. Pepper","Ten","The Joshua Tree"]
WRONG_SONGS_EN = WRONG_SONGS_RU[:]
WRONG_ALBUMS_EN = WRONG_ALBUMS_RU[:]

def gen_qs(artist, lang):
    """Generate ALL possible question variants for an artist (up to ~20)."""
    ru_name, en_name, genre, grammy, members, death, ru_fact, en_fact, album, song, year, ru_rec, en_rec = artist
    name = ru_name if lang == 'ru' else en_name
    qs = []
    false_opts = FALSE_RU if lang == 'ru' else FALSE_EN
    wrong_s = WRONG_SONGS_RU if lang == 'ru' else WRONG_SONGS_EN
    wrong_a = WRONG_ALBUMS_RU if lang == 'ru' else WRONG_ALBUMS_EN
    
    def mk_opts(correct, pool, n=3):
        """Make 4 options with one correct."""
        pool2 = [str(x) for x in pool if str(x) != str(correct)]
        opts = [str(correct)] + random.sample(pool2, min(n, len(pool2)))
        random.shuffle(opts)
        return opts, opts.index(str(correct))
    
    # 1. Grammy count
    if grammy > 0:
        wrong_pool = [max(1, grammy-5), max(1, grammy-3), grammy+1, grammy+4, grammy+7, max(1, grammy//2), grammy+10]
        opts, ci = mk_opts(grammy, wrong_pool)
        t = f"Сколько Грэмми получил {name}?" if lang == 'ru' else f"How many Grammys has {name} won?"
        qs.append((t, opts, ci, 2, f"{name} получил {grammy} Грэмми." if lang == 'ru' else f"{name} has won {grammy} Grammys."))
    
    # 2. Age at death
    if death > 0:
        wrong_pool = [max(1, death-3), max(1, death-5), death+2, death+5, death+10, death-7]
        opts, ci = mk_opts(death, wrong_pool)
        t = f"Сколько лет было {name} когда он умер?" if lang == 'ru' else f"How old was {name} when they died?"
        qs.append((t, opts, ci, 2, f"{name} умер в {death} лет." if lang == 'ru' else f"{name} died at age {death}."))
    
    # 3. Fact (4 options, one correct)
    truth = ru_fact if lang == 'ru' else en_fact
    pool_f = random.sample([f for f in false_opts if f != truth], 3)
    opts = [truth] + pool_f
    random.shuffle(opts)
    ci = opts.index(truth)
    t = f"Какой факт о {name} правдив?" if lang == 'ru' else f"Which fact about {name} is true?"
    qs.append((t, opts, ci, 3, f"{truth}."))
    
    # 4. Members
    if members > 0:
        wrong_pool = [max(1, members-1), max(1, members-2), members+2, members+3, members+5, members+10]
        opts, ci = mk_opts(members, wrong_pool)
        t = f"Сколько участников в {name}?" if lang == 'ru' else f"How many members does {name} have?"
        qs.append((t, opts, ci, 1, f"В {name} {members} участников." if lang == 'ru' else f"{name} has {members} members."))
    
    # 5. Peak decade
    wrong_decades = [year-5, year-3, year-2, year+1, year+3, year+5, year+10, year+15, year-7, year-10]
    # convert to decade strings
    dec_correct = f"{year}s"
    dec_wrong = [f"{d}s" for d in wrong_decades if d >= 1900 and d <= 2030]
    opts = [dec_correct] + random.sample([x for x in dec_wrong if x != dec_correct], 3)
    random.shuffle(opts)
    ci = opts.index(dec_correct)
    t = f"В какое десятилетие {name} был популярен?" if lang == 'ru' else f"In which decade was {name} popular?"
    qs.append((t, opts, ci, 1, f"{name} популярен в {year}-е." if lang == 'ru' else f"{name} peaked in {year}s."))
    
    # 6. Song title
    wrong_s_pool = [s for s in wrong_s if s != song]
    opts = [song] + random.sample(wrong_s_pool, 3)
    random.shuffle(opts)
    ci = opts.index(song)
    t = f"Какая песня принадлежит {name}?" if lang == 'ru' else f"Which song is by {name}?"
    qs.append((t, opts, ci, 1, f"{song} - песня {name}." if lang == 'ru' else f"{song} is by {name}."))
    
    # 7. Album name
    wrong_a_pool = [a for a in wrong_a if a != album]
    opts = [album] + random.sample(wrong_a_pool, 3)
    random.shuffle(opts)
    ci = opts.index(album)
    t = f"Какой альбом выпустил {name}?" if lang == 'ru' else f"Which album did {name} release?"
    qs.append((t, opts, ci, 2, f"{album} - альбом {name}." if lang == 'ru' else f"{album} is by {name}."))
    
    # 8. True or false question (using fact/record)
    truth = ru_fact if lang == 'ru' else en_fact
    t = f"Правда ли что {name} {truth}?" if lang == 'ru' else f"Is it true that {name} {truth}?"
    qs.append((t, ["Да", "Нет"], 0, 2, truth.capitalize() + "."))
    
    return qs

# ====== MAIN ======
TARGET = 6000

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    log(f"=== {lang}: start {len(qs)} questions ===")
    
    # --- Step 1: Classify ---
    style_q = ['известен своим стилем', 'known for their style', 'стилем и звучанием', 'style and sound']
    pioneer_q = ['пионер', 'pioneer']
    album_q_keywords = ['альбом', 'album', 'записала', 'recorded', 'какая группа', 'which band', 'какой альбом', 'which album']
    
    keep = []
    removed = {"style": 0, "pioneer": 0, "album_no_genre": 0, "album_kept": 0, "other": 0}
    
    for q in qs:
        txt = q.get('text', '').lower()
        
        if any(st in txt for st in style_q):
            removed["style"] += 1
            continue
        if any(pt in txt for pt in pioneer_q):
            removed["pioneer"] += 1
            continue
        
        # Album questions: keep only with genre prefix
        if any(at in txt for at in album_q_keywords):
            has_genre = False
            if lang == 'ru':
                has_genre = bool(re.search(r'(поп|рок|джаз|хип.хоп|электро|метал|соул|фанк|блюз|кантри|панк|инди|гранж|техно|хаус|транс)', txt[:35], re.IGNORECASE))
            else:
                has_genre = bool(re.search(r'(pop|rock|jazz|hip.hop|electronic|metal|soul|funk|blues|country|punk|indie|grunge|techno|house|trance)', txt[:35], re.IGNORECASE))
            if has_genre:
                keep.append(q)
                removed["album_kept"] += 1
            else:
                removed["album_no_genre"] += 1
                continue
        else:
            keep.append(q)
            removed["other"] += 1
    
    log(f"  Removed: style={removed['style']}, pioneer={removed['pioneer']}, album_no_genre={removed['album_no_genre']}")
    log(f"  Kept: album_genre={removed['album_kept']}, other={removed['other']}")
    log(f"  Keep count: {len(keep)}, Need to add: {TARGET - len(keep)}")
    
    needed = TARGET - len(keep)
    if needed <= 0:
        pack['questions'] = keep
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        log(f"  Already at target, saved!")
        continue
    
    # --- Step 2: Generate new questions ---
    existing_texts = set(q.get('text', '') for q in keep)
    existing_ids = set(q.get('id', '') for q in keep)
    
    max_n = max(int(q.get('id','q0000')[1:]) for q in keep if q.get('id','').startswith('q') and q['id'][1:].isdigit()) + 1
    
    new_qs = []
    genres_ordered = ['pop', 'rock', 'metal', 'hiphop', 'electronic', 'jazz']
    per_genre = needed // len(genres_ordered)
    extra = needed % len(genres_ordered)
    
    for i, genre in enumerate(genres_ordered):
        target_g = per_genre + (1 if i < extra else 0)
        artists = BY_GENRE.get(genre, [])
        if not artists:
            log(f"  {genre}: no artists, skip")
            continue
        
        # Generate all possible questions for all artists in this genre
        all_candidates = []
        for art in artists:
            all_candidates.extend(gen_qs(art, lang))
        
        random.shuffle(all_candidates)
        
        added = 0
        for txt, opts, ci, diff, expl in all_candidates:
            if added >= target_g:
                break
            if txt in existing_texts:
                continue
            
            existing_texts.add(txt)
            qid = f"q{max_n:04d}"
            while qid in existing_ids:
                max_n += 1
                qid = f"q{max_n:04d}"
            existing_ids.add(qid)
            max_n += 1
            
            new_qs.append({
                "id": qid, "text": txt, "options": opts,
                "correctIndex": ci, "difficulty": diff, "explanation": expl
            })
            added += 1
        
        log(f"  {genre}: added {added}/{target_g}")
        
        if added < target_g:
            # Need to generate MORE — duplicate safe variants with different numeric options
            log(f"    WARNING: {target_g - added} shortfall!")
    
    # Add all new questions
    pack['questions'] = keep + new_qs
    log(f"  Final count: {len(pack['questions'])}")
    
    # Verify no duplicates
    texts = [q.get('text','') for q in pack['questions']]
    dupes = {t:c for t,c in Counter(texts).items() if c > 1}
    if dupes:
        log(f"  DUPLICATES: {len(dupes)}")
        for t,c in sorted(dupes.items(), key=lambda x:-x[1])[:5]:
            log(f"    [{c}x] {t[:60]}")
    else:
        log(f"  No duplicates!")
    
    # Balance
    ci = Counter(q.get('correctIndex', -1) for q in pack['questions'])
    log(f"  CorrectIndex: {dict(ci)}")
    
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    log(f"  Saved!")

OUT_FILE.close()
log("DONE!")