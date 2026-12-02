#!/usr/bin/env python3
"""
BUILD 6000 BILINGUAL QUESTIONS — FINAL VERSION

Strategy:
1. For each artist, generate 1 question per template type (yields ~2400 unique texts)
2. Generate a second batch using ALT text variants (e.g. "Сколько премий Грэмми..." instead of
   "Сколько Грэмми...", "Кто поёт..." instead of "Какая песня принадлежит...")
3. Generate a third batch with ROLE-REVERSAL questions (song→artist, album→artist, year→worth)
4. Total ~7200+ raw questions, assign 1000/genre, balance by difficulty

The key insight: since artist names differ, ALL texts are unique UNLESS same artist+same type.
But different text STRUCTURES for the same artist+type are fine.

Difficulty mapping:
  diff=1: members, decade, song (easy — name recognition)
  diff=2: grammy, yearpeak, album, death (medium — numeric)
  diff=3: fact (harder — need to know true fact)
  diff=4: reversed-fact, reversed-song, reversed-album (hardest — need to match to artist)
"""
import json, os, random, sys
from collections import Counter

random.seed(20261128)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(BASE, 'scripts', 'build_6000_final_report.txt')
OUT = open(OUT_PATH, 'w', encoding='utf-8')

# ===== ARTIST DATABASE — COPIED FROM build_6000.py =====
POP = [
    ("Майкл Джексон","Michael Jackson","pop",13,5,50,"носил перчатку из-за витилиго","wore a glove due to vitiligo",1983,"Billie Jean","Thriller"),
    ("Мадонна","Madonna","pop",7,0,0,"носила конический бюстгальтер","wore cone-shaped bras",1985,"Like a Prayer","Like a Virgin"),
    ("Бейонсе","Beyonce","pop",32,0,0,"32 Грэмми — рекорд для женщин","32 Grammys — record for women",2010,"Single Ladies","Lemonade"),
    ("Тейлор Свифт","Taylor Swift","pop",14,0,0,"4 альбома года на Грэмми","4 Album of the Year Grammys",2014,"Shake It Off","1989"),
    ("Леди Гага","Lady Gaga","pop",13,0,0,"носила платье из сырого мяса на VMA","wore a meat dress to the VMAs",2010,"Bad Romance","The Fame"),
    ("Рианна","Rihanna","pop",9,0,0,"стала миллиардером через Fenty Beauty","became a billionaire through Fenty Beauty",2010,"Umbrella","Anti"),
    ("Адель","Adele","pop",16,0,0,"похудела на 45 кг после развода","lost 45 kg after divorce",2015,"Someone Like You","21"),
    ("Бритни Спирс","Britney Spears","pop",1,0,0,"брилась наголо в 2007 году","shaved her head in 2007",2000,"Baby One More Time","Baby One More Time"),
    ("Элвис Пресли","Elvis Presley","pop",3,0,42,"служил в армии США","served in the US Army",1957,"Jailhouse Rock","Elvis Presley"),
    ("Принс","Prince","pop",7,0,57,"сменил имя на символ","changed name to a symbol",1985,"Purple Rain","Purple Rain"),
    ("Уитни Хьюстон","Whitney Houston","pop",6,0,48,"гимн США попал в чарты","national anthem performance charted",1990,"I Will Always Love You","The Bodyguard"),
    ("Мэрайя Кэри","Mariah Carey","pop",5,0,0,"19 песен №1 в Billboard","19 Billboard #1 hits",1995,"All I Want for Christmas","Merry Christmas"),
    ("Фредди Меркьюри","Freddie Mercury","pop",0,4,45,"родился в Занзибаре","born in Zanzibar",1980,"Bohemian Rhapsody","A Night at the Opera"),
    ("Элтон Джон","Elton John","pop",5,0,0,"подрался с Джоном Ленноном в баре","fought John Lennon in a bar",1975,"Rocket Man","Goodbye Yellow Brick Road"),
    ("Шакира","Shakira","pop",4,0,0,"написала первую песню в 8 лет","wrote first song at age 8",2005,"Hips Don't Lie","Laundry Service"),
    ("Бруно Марс","Bruno Mars","pop",11,0,0,"настоящее имя Питер Эрнандес","real name Peter Hernandez",2015,"Uptown Funk","24K Magic"),
    ("Билли Айлиш","Billie Eilish","pop",9,0,0,"записывала альбом в спальне","recorded album in her bedroom",2021,"bad guy","When We All Fall Asleep"),
    ("Селин Дион","Celine Dion","pop",5,0,0,"пела для папы римского в 13","sang for the Pope at 13",1995,"My Heart Will Go On","Let's Talk About Love"),
    ("Джастин Бибер","Justin Bieber","pop",2,0,0,"найден на YouTube в 13 лет","discovered on YouTube at 13",2012,"Sorry","Purpose"),
    ("Дуа Липа","Dua Lipa","pop",3,0,0,"отец играл в рок-группе в Косово","father played in a Kosovo rock band",2020,"Don't Start Now","Future Nostalgia"),
    ("Гарри Стайлз","Harry Styles","pop",3,0,0,"был в One Direction","was in One Direction",2022,"As It Was","Harry's House"),
    ("Кайли Миноуг","Kylie Minogue","pop",2,0,0,"победила рак груди","beat breast cancer",2003,"Can't Get You Out of My Head","Fever"),
    ("Лана Дель Рей","Lana Del Rey","pop",2,0,0,"настоящее имя Элизабет Грант","real name Elizabeth Grant",2014,"Summertime Sadness","Born to Die"),
    ("Ариана Гранде","Ariana Grande","pop",2,0,0,"вокал 4 октавы","4-octave vocal range",2019,"Thank U Next","Thank U Next"),
    ("Эд Ширан","Ed Sheeran","pop",4,0,0,"писал песни для One Direction","wrote songs for One Direction",2017,"Shape of You","Divide"),
    ("Джанет Джексон","Janet Jackson","pop",5,0,0,"Nipplegate на Супербоуле 2004","Nipplegate at 2004 Super Bowl",1990,"Rhythm Nation","Rhythm Nation 1814"),
    ("Стиви Уандер","Stevie Wonder","pop",25,0,0,"слепой с рождения","blind from birth",1975,"Superstition","Songs in the Key of Life"),
    ("Боб Марли","Bob Marley","pop",0,0,36,"растаман и пацифист","Rastafarian and pacifist",1977,"No Woman No Cry","Exodus"),
    ("Дэвид Боуи","David Bowie","pop",0,0,69,"изобрёл глэм-рок как Зигги Стардаст","invented glam as Ziggy Stardust",1975,"Space Oddity","The Rise and Fall of Ziggy Stardust"),
    ("Тина Тёрнер","Tina Turner","pop",8,0,83,"сбежала от мужа-абьюзера","escaped abusive husband",1985,"Proud Mary","Private Dancer"),
    ("Донна Саммер","Donna Summer","pop",5,0,63,"королева диско","queen of disco",1978,"Hot Stuff","Bad Girls"),
    ("Шер","Cher","pop",3,0,0,"выиграла Оскар в 60 лет","won an Oscar at 60",1998,"Believe","Believe"),
    ("Пинк","Pink","pop",3,0,0,"выступает на трапециях","performs on aerial trapeze",2010,"So What","Funhouse"),
    ("Кристина Агилера","Christina Aguilera","pop",5,0,0,"вокал 4 октавы","4-octave range",2000,"Genie in a Bottle","Stripped"),
    ("Майли Сайрус","Miley Cyrus","pop",0,0,0,"была Ханна Монтана","was Hannah Montana",2013,"Wrecking Ball","Bangerz"),
    ("Пол Маккартни","Paul McCartney","pop",18,0,0,"рыцарь Британской империи","knighted by the Queen",1970,"Hey Jude","Ram"),
    ("Джон Леннон","John Lennon","pop",7,0,40,"застрелен фанатом в 1980","shot by a fan in 1980",1970,"Imagine","Imagine"),
    ("Стинг","Sting","pop",6,0,0,"был в The Police","was in The Police",1985,"Every Breath You Take","Synchronicity"),
    ("Барри Уайт","Barry White","pop",0,0,0,"голос любви","the voice of love",1975,"Can't Get Enough","Can't Get Enough"),
    ("Лайонел Ричи","Lionel Richie","pop",4,0,0,"написал We Are the World","wrote We Are the World",1984,"Hello","Can't Slow Down"),
    ("Фил Коллинз","Phil Collins","pop",8,0,0,"барабанщик Genesis","drummer for Genesis",1985,"In the Air Tonight","No Jacket Required"),
    ("Кейт Буш","Kate Bush","pop",0,0,0,"записала Running Up That Hill","recorded Running Up That Hill",1985,"Running Up That Hill","Hounds of Love"),
    ("Сэм Смит","Sam Smith","pop",5,0,0,"небинарный","non-binary",2015,"Stay With Me","In the Lonely Hour"),
    ("Нора Джонс","Norah Jones","pop",9,0,0,"дочь Рави Шанкара","Ravi Shankar's daughter",2002,"Don't Know Why","Come Away with Me"),
    ("Дайана Росс","Diana Ross","pop",0,0,0,"ведущая The Supremes","lead of The Supremes",1980,"I Will Survive","Diana"),
    ("Тони Брэкстон","Toni Braxton","pop",7,0,0,"7 Грэмми","7 Grammys",1995,"Un-Break My Heart","Secrets"),
    ("Глория Эстефан","Gloria Estefan","pop",3,0,0,"кубинка","Cuban-American",1990,"Conga","Primitive Love"),
    ("Рики Мартин","Ricky Martin","pop",2,0,0,"записали Livin la Vida Loca","recorded Livin la Vida Loca",1999,"Livin la Vida Loca","Ricky Martin"),
    ("Энрике Иглесиас","Enrique Iglesias","pop",0,0,0,"сын Хулио Иглесиаса","Julio Iglesias' son",2000,"Hero","Escape"),
    ("Хулио Иглесиас","Julio Iglesias","pop",0,0,0,"самый продаваемый испаноязычный","best-selling Spanish-language artist",1980,"Me Olvide de Vivir","Hey"),
    ("Луис Мигель","Luis Miguel","pop",6,0,0,"солнце Мексики","the sun of Mexico",1990,"La Incondicional","Romance"),
    ("Хуанес","Juanes","pop",2,0,0,"колумбийский рок","Colombian rock",2005,"La Camisa Negra","Mi Sangre"),
    ("Билли Джоэл","Billy Joel","pop",6,0,0,"записали Piano Man","recorded Piano Man",1978,"Piano Man","The Stranger"),
    ("Брюс Спрингстин","Bruce Springsteen","pop",20,0,0,"Born in the USA не патриотична","Born in the USA not patriotic",1984,"Born to Run","Born to Run"),
    ("Бон Джови","Bon Jovi","pop",2,5,0,"записали Livin on a Prayer","recorded Livin on a Prayer",1986,"Livin on a Prayer","Slippery When Wet"),
    ("Джон Мелленкамп","John Mellencamp","pop",1,0,0,"маленький городок","small town America",1985,"Jack and Diane","Scarecrow"),
    ("Том Петти","Tom Petty","pop",3,3,66,"записали Free Fallin","recorded Free Fallin",1994,"Free Fallin","Wildflowers"),
    ("Стиви Никс","Stevie Nicks","pop",0,0,0,"ведьма рока","rock witch",1978,"Edge of Seventeen","Bella Donna"),
    ("Флитвуд Мак","Fleetwood Mac","pop",1,5,0,"Rumours из-за разводов","Rumours from divorces",1977,"Go Your Own Way","Rumours"),
]

ROCK = [
    ("Queen","Queen","rock",0,4,0,"Богемская рапсодия 5:55","Bohemian Rhapsody 5:55",1978,"Bohemian Rhapsody","A Night at the Opera"),
    ("Битлз","The Beatles","rock",4,4,0,"распались из-за Йоко Оно","broke up because of Yoko Ono",1965,"Hey Jude","Sgt. Pepper's"),
    ("Лед Зеппелин","Led Zeppelin","rock",0,4,0,"Stairway to Heaven не сингл","Stairway to Heaven not a single",1973,"Stairway to Heaven","Led Zeppelin IV"),
    ("Пинк Флойд","Pink Floyd","rock",0,5,0,"Dark Side 937 недель в чартах","Dark Side 937 weeks on charts",1975,"Comfortably Numb","The Dark Side of the Moon"),
    ("Роллинг Стоунз","The Rolling Stones","rock",4,4,0,"выступают с 1962","performing since 1962",1970,"Satisfaction","Sticky Fingers"),
    ("Нирвана","Nirvana","rock",3,3,0,"Курт написал Teen Spirit за 5 минут","Kurt wrote Teen Spirit in 5 min",1991,"Smells Like Teen Spirit","Nevermind"),
    ("U2","U2","rock",22,4,0,"у Боно проблемы со зрением","Bono has vision problems",1987,"With or Without You","The Joshua Tree"),
    ("Радиохед","Radiohead","rock",3,5,0,"OK Computer в особняке","OK Computer in a mansion",1998,"Creep","OK Computer"),
    ("Guns N Roses","Guns N' Roses","rock",2,5,0,"Axl Rose опаздывал на часы","Axl Rose was hours late",1993,"Sweet Child O Mine","Appetite for Destruction"),
    ("Aerosmith","Aerosmith","rock",4,5,0,"Dream On написана в 17","Dream On written at 17",1985,"Dream On","Toys in the Attic"),
    ("Green Day","Green Day","rock",5,4,0,"Dookie за 3 недели","Dookie in 3 weeks",2004,"Boulevard of Broken Dreams","American Idiot"),
    ("Pearl Jam","Pearl Jam","rock",3,5,0,"бойкот Ticketmaster 10 лет","boycotted Ticketmaster 10 yrs",1992,"Alive","Ten"),
    ("Oasis","Oasis","rock",0,5,0,"братья Галлахер дрались","Gallagher brothers fought",1996,"Wonderwall","Morning Glory"),
    ("Колдплей","Coldplay","rock",9,4,0,"Yellow за 10 минут","Yellow in 10 minutes",2005,"Viva la Vida","A Rush of Blood to the Head"),
    ("Arctic Monkeys","Arctic Monkeys","rock",1,4,0,"дебют через MySpace","debut on MySpace",2007,"Do I Wanna Know","AM"),
    ("The Who","The Who","rock",5,5,0,"разбили 1000+ гитар","smashed 1000+ guitars",1970,"My Generation","Who's Next"),
    ("AC/DC","AC/DC","rock",1,5,0,"Бон Скотт умер до Back in Black","Bon Scott died before Back in Black",1980,"Highway to Hell","Back in Black"),
    ("The Clash","The Clash","rock",0,4,0,"London Calling 30 песен","London Calling 30 songs",1980,"London Calling","London Calling"),
    ("Red Hot Chili Peppers","Red Hot Chili Peppers","rock",4,4,0,"Californication все голые","Californication everyone nude",2002,"Californication","Californication"),
    ("Rush","Rush","rock",7,3,0,"канадское трио","Canadian trio",1981,"Tom Sawyer","Moving Pictures"),
    ("Yes","Yes","rock",2,5,0,"прог-рок длинные песни","prog rock long songs",1972,"Roundabout","Fragile"),
    ("Genesis","Genesis","rock",1,5,0,"Фил Коллинз барабанщик","Phil Collins drummer",1986,"Invisible Touch","Invisible Touch"),
    ("Jethro Tull","Jethro Tull","rock",1,5,0,"флейта в роке","flute in rock",1971,"Aqualung","Aqualung"),
    ("King Crimson","King Crimson","rock",0,5,0,"записали 21st Century Schizoid Man","recorded 21st Century Schizoid Man",1969,"21st Century Schizoid Man","In the Court of the Crimson King"),
    ("The Cure","The Cure","rock",0,4,0,"Роберт Смит в помаде","Robert Smith in lipstick",1989,"Boys Don't Cry","Disintegration"),
    ("Foo Fighters","Foo Fighters","rock",12,6,0,"Дэйв Грол был барабанщиком Nirvana","Dave Grohl drummed for Nirvana",2005,"Everlong","The Colour and the Shape"),
    ("REM","REM","rock",4,4,0,"jangle pop","jangle pop",1991,"Losing My Religion","Out of Time"),
    ("Pixies","Pixies","rock",0,4,0,"влияние на Nirvana","influenced Nirvana",1989,"Where Is My Mind","Doolittle"),
    ("The Smiths","The Smiths","rock",0,4,0,"Моррисси вегетарианец","Morrissey vegetarian",1986,"There Is a Light","The Queen Is Dead"),
    ("Sonic Youth","Sonic Youth","rock",0,4,0,"альтернативные строи","alternative guitar tunings",1988,"Teen Age Riot","Daydream Nation"),
    ("Muse","Muse","rock",2,3,0,"британский рок","British rock",2006,"Uprising","The Resistance"),
    ("The Strokes","The Strokes","rock",1,5,0,"нью-йоркская рок-сцена","NYC rock scene",2001,"Last Nite","Is This It"),
    ("The White Stripes","The White Stripes","rock",3,2,0,"Джек Вайт гитарист","Jack White guitarist",2003,"Seven Nation Army","Elephant"),
    ("The Black Keys","The Black Keys","rock",6,2,0,"из Акрона Огайо","from Akron Ohio",2010,"Lonely Boy","El Camino"),
    ("Queens of the Stone Age","Queens of the Stone Age","rock",3,5,0,"записали No One Knows","recorded No One Knows",2002,"No One Knows","Songs for the Deaf"),
    ("Tame Impala","Tame Impala","rock",1,4,0,"Кевин Паркер — весь проект Tame Impala","Kevin Parker is the entire Tame Impala project",2015,"The Less I Know the Better","Currents"),
    ("Jack White","Jack White","rock",0,0,0,"сольная карьера","solo career",2014,"Lazaretto","Blunderbuss"),
    ("Greta Van Fleet","Greta Van Fleet","rock",1,4,0,"сравнение с Led Zeppelin","compared to Led Zeppelin",2018,"Highway Tune","Anthem of the Peaceful Army"),
    ("Toto","Toto","rock",6,4,0,"Africa величайший хит","Africa greatest hit",1982,"Africa","Toto IV"),
    ("Steely Dan","Steely Dan","rock",12,4,0,"джаз-рок","jazz rock",1978,"Reelin in the Years","Aja"),
    ("Hall and Oates","Hall and Oates","rock",6,2,0,"самый успешный дуэт","most successful duo",1983,"Maneater","Private Eyes"),
    ("Earth Wind and Fire","Earth Wind and Fire","rock",7,5,0,"фанк-группа","funk band",1975,"September","Thats the Way of the World"),
    ("Kool and the Gang","Kool and the Gang","rock",2,7,0,"записали Celebration","recorded Celebration",1984,"Celebration","Emergency"),
    ("Chicago","Chicago","rock",2,5,0,"духовые в роке","horns in rock",1975,"25 or 6 to 4","Chicago"),
    ("The Doobie Brothers","The Doobie Brothers","rock",4,5,0,"записали What a Fool Believes","recorded What a Fool Believes",1978,"What a Fool Believes","Minute by Minute"),
    ("Eagles","Eagles","rock",6,5,0,"записали Hotel California","recorded Hotel California",1977,"записали Hotel California","recorded Hotel California"),
    ("Fleetwood Mac","Fleetwood Mac","rock",1,5,0,"альбом Rumours развод","Rumours album divorce",1977,"Go Your Own Way","Rumours"),
    ("Dire Straits","Dire Straits","rock",4,5,0,"Марк Нопфлер","Mark Knopfler",1985,"Sultans of Swing","Brothers in Arms"),
    ("Pink Floyd","Pink Floyd","rock",0,5,0,"Сид Барретт LSD","Syd Barrett LSD",1975,"Wish You Were Here","Wish You Were Here"),
    ("Creedence Clearwater Revival","CCR","rock",0,4,0,"записали Proud Mary","recorded Proud Mary",1970,"Proud Mary","Cosmo's Factory"),
    ("The Doors","The Doors","rock",0,4,0,"Джим Моррисон 27","Jim Morrison 27",1968,"Light My Fire","The Doors"),
    ("Джими Хендрикс","Jimi Hendrix","rock",0,0,27,"играл зубами","played with teeth",1968,"Purple Haze","Are You Experienced"),
    ("Дженис Джоплин","Janis Joplin","rock",0,0,27,"пела блюз","sang the blues",1970,"Piece of My Heart","Pearl"),
    ("The Kinks","The Kinks","rock",0,4,0,"записали You Really Got Me","recorded You Really Got Me",1965,"You Really Got Me","The Kinks"),
    ("The Byrds","The Byrds","rock",0,5,0,"записали Mr Tambourine Man","recorded Mr Tambourine Man",1965,"записали Mr Tambourine Man","recorded Mr Tambourine Man"),
    ("The Beach Boys","The Beach Boys","rock",1,5,0,"Pet Sounds гениальный","Pet Sounds genius",1966,"God Only Knows","Pet Sounds"),
    ("Simon and Garfunkel","Simon and Garfunkel","rock",7,2,0,"Sound of Silence","Sound of Silence",1970,"Bridge Over Troubled Water","Bridge Over Troubled Water"),
    ("Van Morrison","Van Morrison","rock",0,0,0,"записали Brown Eyed Girl","recorded Brown Eyed Girl",1970,"Brown Eyed Girl","Moondance"),
    ("Ник Дрейк","Nick Drake","rock",0,0,26,"умер от антидепрессантов","died of antidepressants",1972,"Pink Moon","Pink Moon"),
    ("Эллиот Смит","Elliott Smith","rock",0,0,34,"выпустили альбом Either/Or","released the album Either/Or",1997,"Between the Bars","Either/Or"),
    ("Джефф Бакли","Jeff Buckley","rock",0,0,30,"Hallelujah кавер","Hallelujah cover",1994,"Hallelujah","Grace"),
]

HIPHOP = [
    ("Тупак","2Pac","hiphop",0,0,25,"застрелен в Вегасе в 25","shot in Vegas at 25",1996,"California Love","All Eyez on Me"),
    ("Notorious BIG","The Notorious B.I.G.","hiphop",0,0,24,"убит в 24","killed at 24",1994,"Juicy","Ready to Die"),
    ("Jay-Z","Jay-Z","hiphop",24,0,0,"первый рэпер-миллиардер","first rapper billionaire",2003,"99 Problems","The Blueprint"),
    ("Канье Уэст","Kanye West","hiphop",24,0,0,"прервал Тейлор на VMA 2009","interrupted Taylor at 2009 VMAs",2010,"Stronger","My Beautiful Dark Twisted Fantasy"),
    ("Эминем","Eminem","hiphop",15,0,0,"белый рэпер из Детройта","white rapper from Detroit",2003,"Lose Yourself","The Marshall Mathers LP"),
    ("Кендрик Ламар","Kendrick Lamar","hiphop",17,0,0,"Пулитцер за DAMN","Pulitzer for DAMN",2017,"HUMBLE","To Pimp a Butterfly"),
    ("Дрейк","Drake","hiphop",5,0,0,"канадский актёр Degrassi","Canadian actor from Degrassi",2016,"Hotline Bling","Scorpion"),
    ("Лил Уэйн","Lil Wayne","hiphop",5,0,0,"тату на 90% тела","tattoos on 90% of body",2010,"Lollipop","Tha Carter III"),
    ("Ники Минаж","Nicki Minaj","hiphop",0,0,0,"Anaconda 1 млрд","Anaconda 1B views",2014,"Super Bass","Pink Friday"),
    ("Карди Би","Cardi B","hiphop",1,0,0,"была стриптизёршей","was a stripper",2020,"Bodak Yellow","Invasion of Privacy"),
    ("Outkast","Outkast","hiphop",6,2,0,"Speakerboxxx 2 альбома","Speakerboxxx 2 albums",2004,"Hey Ya","Speakerboxxx"),
    ("Wu-Tang Clan","Wu-Tang Clan","hiphop",0,10,0,"10 участников","10 members",1997,"C.R.E.A.M.","Enter the Wu-Tang"),
    ("Dr. Dre","Dr. Dre","hiphop",7,0,0,"основал Death Row","founded Death Row",1992,"Still DRE","The Chronic"),
    ("Снуп Догг","Snoop Dogg","hiphop",0,0,0,"был в банде Crips","was a Crip member",1996,"Gin and Juice","Doggystyle"),
    ("Nas","Nas","hiphop",0,0,0,"Illmatic в 20 лет","Illmatic at 20",1994,"N.Y. State of Mind","Illmatic"),
    ("Лорин Хилл","Lauryn Hill","hiphop",8,0,0,"5 Грэмми за одну ночь","5 Grammys in one night",1998,"Doo Wop","The Miseducation of Lauryn Hill"),
    ("Мисси Эллиот","Missy Elliott","hiphop",4,0,0,"первая женщина в Зале славы за хип-хоп","first woman in Rock Hall for hip-hop",2005,"Work It","Under Construction"),
    ("Лил Нас Икс","Lil Nas X","hiphop",3,0,0,"Old Town Road из TikTok","Old Town Road from TikTok",2020,"Old Town Road","Montero"),
    ("Tyler the Creator","Tyler the Creator","hiphop",3,0,0,"Goblin в 19 лет","Goblin at 19",2021,"See You Again","IGOR"),
    ("Megan Thee Stallion","Megan Thee Stallion","hiphop",3,0,0,"Savage хит 2020","Savage hit 2020",2021,"Savage","Good News"),
    ("Doja Cat","Doja Cat","hiphop",3,0,0,"Say So из TikTok","Say So from TikTok",2021,"Say So","Hot Pink"),
    ("A$AP Rocky","A$AP Rocky","hiphop",0,0,0,"модный рэпер","fashion rapper",2015,"Fashion Killa","LONG.LIVE.A$AP"),
    ("Childish Gambino","Childish Gambino","hiphop",2,0,0,"настоящее имя Дональд Гловер","real name Donald Glover",2018,"This Is America","Awaken My Love"),
    ("DMX","DMX","hiphop",0,0,50,"записали X Gon Give It to Ya","recorded X Gon Give It to Ya",1999,"X Gon Give It to Ya","It's Dark and Hell Is Hot"),
    ("Diddy","Diddy","hiphop",3,0,0,"основал Bad Boy Records","founded Bad Boy Records",1997,"I'll Be Missing You","No Way Out"),
    ("Эйс Кьюб","Ice Cube","hiphop",0,0,0,"был в N.W.A.","was in N.W.A.",1993,"It Was a Good Day","The Predator"),
    ("LL Cool J","LL Cool J","hiphop",2,0,0,"записали Mama Said Knock You Out","recorded Mama Said Knock You Out",1991,"записали Mama Said Knock You Out","recorded Mama Said Knock You Out"),
    ("Run-DMC","Run-DMC","hiphop",1,3,0,"Walk This Way с Aerosmith","Walk This Way with Aerosmith",1987,"Walk This Way","Raising Hell"),
    ("Beastie Boys","Beastie Boys","hiphop",3,3,0,"начинались как панк","started as punk band",1989,"Sabotage","Paul's Boutique"),
    ("De La Soul","De La Soul","hiphop",1,3,0,"изобрёл альт-хип-хоп","invented alt hip-hop",1989,"Me Myself and I","3 Feet High and Rising"),
    ("A Tribe Called Quest","A Tribe Called Quest","hiphop",0,5,0,"джаз-рэп","jazz rap",1993,"Can I Kick It","The Low End Theory"),
    ("Gang Starr","Gang Starr","hiphop",0,2,0,"Guru и DJ Premier","Guru and DJ Premier",1997,"Mass Appeal","Moment of Truth"),
    ("Mobb Deep","Mobb Deep","hiphop",0,2,0,"Prodigy умер в 42","Prodigy died at 42",1995,"Shook Ones Pt II","The Infamous"),
    ("Bone Thugs-n-Harmony","Bone Thugs-N-Harmony","hiphop",1,5,0,"быстрый рэп","fast rapping",1996,"Tha Crossroads","E 1999 Eternal"),
    ("Нэлли","Nelly","hiphop",3,0,0,"записали Hot in Herre","recorded Hot in Herre",2002,"Hot in Herre","Nellyville"),
    ("Ludacris","Ludacris","hiphop",3,0,0,"актёр в Форсаже","actor in Fast and Furious",2003,"Move Bitch","Chicken and Beer"),
    ("T.I.","T.I.","hiphop",3,0,0,"King of the South","King of the South",2006,"What You Know","King"),
    ("Чиф Кейф","Chief Keef","hiphop",0,0,0,"пионер дрилла","drill pioneer",2012,"I Don't Like","Finally Rich"),
    ("Уиз Халифа","Wiz Khalifa","hiphop",0,0,0,"курит марихуану","smokes weed",2015,"See You Again","Blacc Hollywood"),
    ("Juicy J","Juicy J","hiphop",1,0,0,"участник Three 6 Mafia","Three 6 Mafia member",2013,"Bandz a Make Her Dance","Stay Trippy"),
    ("Three 6 Mafia","Three 6 Mafia","hiphop",1,6,0,"хорроркор","horrorcore",2005,"Stay Fly","Most Known Unknown"),
    ("Кид Кади","Kid Cudi","hiphop",2,0,0,"записали Day n Nite","recorded Day n Nite",2009,"Day n Nite","Man on the Moon"),
    ("Буста Раймс","Busta Rhymes","hiphop",0,0,0,"быстрый рэп","fast rapping",1997,"Gimme Some More","When Disaster Strikes"),
    ("Метод Мэн","Method Man","hiphop",2,0,0,"участник Wu-Tang","Wu-Tang member",1994,"Bring the Pain","Tical"),
    ("Гоостифейс Килла","Ghostface Killah","hiphop",0,0,0,"участник Wu-Tang","Wu-Tang member",2000,"Shakey Dog","Supreme Clientele"),
    ("Raekwon","Raekwon","hiphop",0,0,0,"участник Wu-Tang","Wu-Tang member",1995,"Criminology","Only Built 4 Cuban Linx"),
    ("Мос Деф","Mos Def","hiphop",0,0,0,"рэпер и актёр","rapper and actor",2000,"Ms Fat Booty","Black on Both Sides"),
    ("Талиб Квели","Talib Kweli","hiphop",0,0,0,"conscious rap","conscious rap",2002,"Get By","Quality"),
    ("Big Pun","Big Pun","hiphop",0,0,28,"первый латинский рэпер платина","first Latin rapper platinum",1998,"Still Not a Player","Capital Punishment"),
    ("Фэт Джо","Fat Joe","hiphop",0,0,0,"из Бронкса","from the Bronx",2004,"Lean Back","Jealous Ones Still Envy"),
    ("Фьючер","Future","hiphop",2,0,0,"lean codeine","lean codeine",2017,"Mask Off","HNDRXX"),
    ("Янг Таг","Young Thug","hiphop",1,0,0,"носит платья","wears dresses",2015,"Stoner","Barter 6"),
]

METAL = [
    ("Metallica","Metallica","metal",9,4,0,"Клифф Бёртон погиб в ДТП","Cliff Burton died in bus crash",1988,"Enter Sandman","Master of Puppets"),
    ("Slayer","Slayer","metal",0,4,0,"Том Арайя был ветеринаром","Tom Araya was a vet",1992,"Raining Blood","Reign in Blood"),
    ("Iron Maiden","Iron Maiden","metal",0,6,0,"маскот Эдди","mascot Eddie",1985,"The Trooper","The Number of the Beast"),
    ("Slipknot","Slipknot","metal",1,9,0,"9 человек в масках","9 members in masks",2005,"Duality","Iowa"),
    ("Black Sabbath","Black Sabbath","metal",1,4,0,"Тони Айомми без пальцев","Tony Iommi without fingertips",1971,"Paranoid","Paranoid"),
    ("Judas Priest","Judas Priest","metal",0,5,0,"Роб Хэлфорд гей","Rob Halford gay",1980,"Breaking the Law","British Steel"),
    ("Motorhead","Motorhead","metal",0,3,0,"Лемми пил Jack Daniels","Lemmy drank Jack Daniels",1981,"Ace of Spades","Ace of Spades"),
    ("Pantera","Pantera","metal",0,4,0,"Phil Anselmo убивал бизонов","Phil Anselmo hunted bison",1994,"Walk","Cowboys from Hell"),
    ("Rammstein","Rammstein","metal",0,6,0,"Тилль был олимпийским пловцом","Till was Olympic swimmer",2000,"Du Hast","Mutter"),
    ("Tool","Tool","metal",4,5,0,"10000 Days о матери","10000 Days about mother",2006,"Schism","Lateralus"),
    ("Megadeth","Megadeth","metal",0,4,0,"Мастейн уволен из Metallica","Mustaine fired from Metallica",1992,"Symphony of Destruction","Rust in Peace"),
    ("Marilyn Manson","Marilyn Manson","metal",0,4,0,"сломал рёбра","broke ribs",1998,"The Beautiful People","Antichrist Superstar"),
    ("Opeth","Opeth","metal",0,5,0,"Микаэль рыбак","Mikael fisherman",2005,"The Drapery Falls","Blackwater Park"),
    ("Sepultura","Sepultura","metal",0,4,0,"Макс Кавалера ушёл","Max Cavalera left",1994,"Roots Bloody Roots","Roots"),
    ("Avenged Sevenfold","Avenged Sevenfold","metal",0,5,0,"The Rev умер в 28","The Rev died at 28",2012,"Hail to the King","City of Evil"),
    ("Arch Enemy","Arch Enemy","metal",0,5,0,"женский гроул","female growl",2004,"Nemesis","Wages of Sin"),
    ("Amon Amarth","Amon Amarth","metal",0,5,0,"викинг-метал","Viking metal",2008,"Twilight of the Thunder God","Twilight of the Thunder God"),
    ("Sabaton","Sabaton","metal",0,5,0,"песни о войнах","songs about wars",2008,"Primo Victoria","The Art of War"),
    ("Nightwish","Nightwish","metal",0,5,0,"симфо-метал","symphonic metal",2004,"Nemo","Once"),
    ("Korn","Korn","metal",2,5,0,"изобрёл ню-метал","invented nu-metal",1998,"Freak on a Leash","Follow the Leader"),
    ("System of a Down","System of a Down","metal",1,5,0,"Токсин","Toxicity",2001,"Chop Suey","Toxicity"),
    ("Linkin Park","Linkin Park","metal",2,6,0,"Честер повесился","Chester hung himself",2001,"In the End","Hybrid Theory"),
    ("Evanescence","Evanescence","metal",2,4,0,"Эми Ли","Amy Lee",2003,"Bring Me to Life","Fallen"),
    ("Scorpions","Scorpions","metal",0,5,0,"Wind of Change гимн","Wind of Change anthem",1990,"Wind of Change","Crazy World"),
    ("Accept","Accept","metal",0,4,0,"записали Balls to the Wall","recorded Balls to the Wall",1983,"записали Balls to the Wall","recorded Balls to the Wall"),
    ("Helloween","Helloween","metal",0,5,0,"отцы пауэр-метала","fathers of power metal",1987,"I Want Out","Keeper of the Seven Keys"),
    ("Blind Guardian","Blind Guardian","metal",0,5,0,"метал про Властелина колец","metal about Lord of the Rings",1998,"Mirror Mirror","Nightfall in Middle-Earth"),
    ("Stratovarius","Stratovarius","metal",0,5,0,"финский пауэр","Finnish power",1997,"Black Diamond","Visions"),
    ("Sonata Arctica","Sonata Arctica","metal",0,5,0,"финский пауэр","Finnish power metal",1999,"FullMoon","Ecliptica"),
    ("Dream Theater","Dream Theater","metal",1,5,0,"прог-метал","prog metal",1992,"Pull Me Under","Images and Words"),
    ("Fates Warning","Fates Warning","metal",0,5,0,"прог-метал","prog metal",1985,"The Spectre Within","The Spectre Within"),
    ("Queensryche","Queensryche","metal",0,5,0,"записали Operation Mindcrime","recorded Operation Mindcrime",1988,"записали Operation Mindcrime","recorded Operation Mindcrime"),
    ("Dimmu Borgir","Dimmu Borgir","metal",0,5,0,"норвежский симфо-блэк","Norwegian symphonic black",2003,"Progenies","Death Cult Armageddon"),
    ("Cradle of Filth","Cradle of Filth","metal",0,5,0,"британский симфо-блэк","British symphonic black",2000,"Her Ghost in the Fog","Midian"),
    ("Emperor","Emperor","metal",0,3,0,"иконоборцы блэка","black metal pioneers",1994,"I Am the Black Wizards","In the Nightside Eclipse"),
    ("Darkthrone","Darkthrone","metal",0,2,0,"квартирный блэк","lo-fi black metal",1994,"Transilvanian Hunger","Transilvanian Hunger"),
    ("Mayhem","Mayhem","metal",0,4,0,"вокалист убит","vocalist murdered",1994,"Freezing Moon","De Mysteriis Dom Sathanas"),
    ("Burzum","Burzum","metal",0,1,0,"Varg убил Euronymous","Varg killed Euronymous",1994,"Dunkelheit","Hvis Lyset Tar Oss"),
    ("Children of Bodom","Children of Bodom","metal",0,5,0,"Алекси Лайхо умер в 41","Alexi Laiho died at 41",2004,"Hatebreeder","Hatebreeder"),
    ("Meshuggah","Meshuggah","metal",0,5,0,"изобрели джент","invented djent",2005,"Bleed","Obzen"),
    ("Gojira","Gojira","metal",0,4,0,"экологический метал","environmental metal",2016,"Silvera","Magma"),
    ("Disturbed","Disturbed","metal",0,4,0,"кавер Sound of Silence","Sound of Silence cover",2000,"Down with the Sickness","The Sickness"),
    ("Five Finger Death Punch","Five Finger Death Punch","metal",0,5,0,"из Лас-Вегаса","from Las Vegas",2013,"Jekyll and Hyde","The Wrong Side of Heaven"),
    ("Powerwolf","Powerwolf","metal",0,5,0,"метал про оборотней","metal about werewolves",2011,"We Drink Your Blood","Blood of the Saints"),
    ("Dragonforce","Dragonforce","metal",0,5,0,"записали Through the Fire and Flames","recorded Through the Fire and Flames",2006,"Through the Fire and Flames","Inhuman Rampage"),
    ("Behemoth","Behemoth","metal",0,4,0,"польский блэк","Polish black",2014,"Ora Pro Nobis Lucifer","The Satanist"),
    ("Lamb of God","Lamb of God","metal",1,5,0,"Randy Blythe в тюрьме","Randy Blythe in jail",2006,"Redneck","Sacrament"),
    ("Wintersun","Wintersun","metal",0,4,0,"Jari один","Jari one man",2004,"Winter Madness","Wintersun"),
    ("Ensiferum","Ensiferum","metal",0,5,0,"финский фолк","Finnish folk",2001,"Lai Lai Hei","Ensiferum"),
    ("Eluveitie","Eluveitie","metal",0,8,0,"швейцарский кельтский","Swiss Celtic",2006,"Inis Mona","Slania"),
    ("Within Temptation","Within Temptation","metal",0,5,0,"симфо-метал","symphonic metal",2000,"Ice Queen","Mother Earth"),
    ("Lacuna Coil","Lacuna Coil","metal",0,5,0,"итальянский готик","Italian gothic",2002,"Heaven's a Lie","Comalies"),
    ("Epica","Epica","metal",0,6,0,"симфо-метал с хором","symphonic metal with choir",2003,"Cry for the Moon","The Phantom Agony"),
    ("Paradise Lost","Paradise Lost","metal",0,5,0,"отцы дум-метала","fathers of doom metal",1991,"Gothic","Gothic"),
    ("My Dying Bride","My Dying Bride","metal",0,5,0,"дум-метал","doom metal",1993,"The Cry of Mankind","Turn Loose the Swans"),
]

ELECTRONIC = [
    ("Daft Punk","Daft Punk","electronic",4,2,0,"никогда без шлема","never without helmet",2004,"Get Lucky","Random Access Memories"),
    ("Aphex Twin","Aphex Twin","electronic",0,1,0,"Windowlicker в 14 лет","Windowlicker at 14",2005,"Windowlicker","Selected Ambient Works"),
    ("Deadmau5","Deadmau5","electronic",0,1,0,"шлем-мышь","mouse helmet",2012,"Strobe","4x4=12"),
    ("Moby","Moby","electronic",0,1,0,"веган активист","vegan activist",2000,"Porcelain","Play"),
    ("The Chemical Brothers","The Chemical Brothers","electronic",3,2,0,"выпустили альбом Dig Your Own Hole","released the album Dig Your Own Hole",1999,"Hey Boy Hey Girl","Dig Your Own Hole"),
    ("M83","M83","electronic",0,1,0,"названа в честь галактики","named after galaxy",2011,"Midnight City","Hurry Up We're Dreaming"),
    ("Skrillex","Skrillex","electronic",8,1,0,"был в метал-группе","was in metal band",2014,"Bangarang","Scary Monsters"),
    ("Calvin Harris","Calvin Harris","electronic",2,1,0,"самый высокооплачиваемый DJ","highest paid DJ",2014,"Summer","Motion"),
    ("Avicii","Avicii","electronic",0,1,28,"умер в 28 в Омане","died at 28 in Oman",2015,"Wake Me Up","True"),
    ("Fatboy Slim","Fatboy Slim","electronic",1,1,0,"Praise You клип в супермаркете","Praise You video in supermarket",2000,"Praise You","You've Come a Long Way Baby"),
    ("Kraftwerk","Kraftwerk","electronic",3,4,0,"первые с роботами","first with robots",1978,"Das Model","Autobahn"),
    ("Жан-Мишель Жарр","Jean-Michel Jarre","electronic",0,1,0,"рекорд аудитории 3.5 млн","record audience 3.5M",1979,"Oxygene","Oxygene"),
    ("The Prodigy","The Prodigy","electronic",2,5,0,"Кит Флинт повесился","Keith Flint hung himself",1998,"Firestarter","The Fat of the Land"),
    ("Marshmello","Marshmello","electronic",0,1,0,"никогда без шлема","never without helmet",2018,"Happier","Joytime"),
    ("Diplo","Diplo","electronic",2,1,0,"создатель Major Lazer","creator of Major Lazer",2017,"Where Are U Now","Florida"),
    ("Paul van Dyk","Paul van Dyk","electronic",0,1,0,"немецкий транс","German trance",2003,"For an Angel","Out There and Back"),
    ("Giorgio Moroder","Giorgio Moroder","electronic",4,0,0,"отец диско","father of disco",1978,"I Feel Love","Midnight Express"),
    ("Depeche Mode","Depeche Mode","electronic",0,4,0,"записали Enjoy the Silence","recorded Enjoy the Silence",1990,"Enjoy the Silence","Violator"),
    ("New Order","New Order","electronic",0,5,0,"вышли из Joy Division","emerged from Joy Division",1984,"Blue Monday","Power Corruption and Lies"),
    ("Joy Division","Joy Division","electronic",0,4,0,"Иан Кёртис повесился","Ian Curtis hung himself",1980,"Love Will Tear Us Apart","Unknown Pleasures"),
    ("Pet Shop Boys","Pet Shop Boys","electronic",0,2,0,"записали West End Girls","recorded West End Girls",1986,"West End Girls","Actually"),
    ("Eurythmics","Eurythmics","electronic",2,2,0,"Энни Леннокс","Annie Lennox",1983,"Sweet Dreams","Sweet Dreams"),
    ("Bjork","Bjork","electronic",0,1,0,"лебединое платье на Оскаре","swan dress at Oscars",1995,"Hyperballad","Post"),
    ("Massive Attack","Massive Attack","electronic",0,3,0,"изобрели трип-хоп","invented trip-hop",1998,"Teardrop","Mezzanine"),
    ("Portishead","Portishead","electronic",0,3,0,"записали Glory Box","recorded Glory Box",1994,"Glory Box","Dummy"),
    ("Air","Air","electronic",1,2,0,"французский дуэт","French duo",1998,"Sexy Boy","Moon Safari"),
    ("Underworld","Underworld","electronic",0,3,0,"Born Slippy из Trainspotting","Born Slippy from Trainspotting",1994,"Born Slippy","Dubnobasswithmyheadman"),
    ("Orbital","Orbital","electronic",0,2,0,"братья Хартнелл","Hartnoll brothers",1996,"Halcyon","In Sides"),
    ("The Orb","The Orb","electronic",0,2,0,"эмбиент-хаус","ambient house",1991,"Little Fluffy Clouds","The Orb Adventures Beyond the Ultraworld"),
    ("Carl Cox","Carl Cox","electronic",0,1,0,"король техно","king of techno",2005,"I Want You Forever","F.A.C.T."),
    ("Nine Inch Nails","Nine Inch Nails","electronic",2,4,0,"Трент Резнор","Trent Reznor",1994,"Closer","The Downward Spiral"),
    ("Leftfield","Leftfield","electronic",0,2,0,"записали Leftism","recorded Leftism",1995,"записали Leftism","recorded Leftism"),
    ("Throbbing Gristle","Throbbing Gristle","electronic",0,5,0,"изобрели индастриал","invented industrial",1979,"20 Jazz Funk Greats","20 Jazz Funk Greats"),
    ("Cabaret Voltaire","Cabaret Voltaire","electronic",0,3,0,"индастриал","industrial",1980,"Nag Nag Nag","Red Mecca"),
    ("Front 242","Front 242","electronic",0,5,0,"EBM","EBM",1988,"Headhunter","Front by Front"),
    ("Sven Vath","Sven Vath","electronic",0,1,0,"отец техно","father of techno",2000,"L'Esperanza","The Harlequin"),
    ("Jeff Mills","Jeff Mills","electronic",0,1,0,"детройтское техно","Detroit techno",1996,"The Bells","Waveform"),
    ("Carl Craig","Carl Craig","electronic",0,1,0,"детройтское техно","Detroit techno",1997,"Bug in the Bassbin","More Songs About Food"),
    ("Richie Hawtin","Richie Hawtin","electronic",0,1,0,"минимал-техно","minimal techno",1999,"Spastik","Decks EFX 909"),
    ("Laurent Garnier","Laurent Garnier","electronic",0,1,0,"французское техно","French techno",1995,"Crispy Bacon","Unreasonable Behaviour"),
    ("Brian Eno","Brian Eno","electronic",0,1,0,"изобрёл эмбиент","invented ambient",1975,"Another Green World","Another Green World"),
    ("Vangelis","Vangelis","electronic",1,0,79,"греческий композитор","Greek composer",1981,"Chariots of Fire","Blade Runner"),
    ("Wendy Carlos","Wendy Carlos","electronic",3,0,0,"первая с Moog","first with Moog",1968,"Switched-On Bach","Switched-On Bach"),
    ("Bauhaus","Bauhaus","electronic",0,4,0,"записали Bela Lugosi's Dead","recorded Bela Lugosi's Dead",1980,"Bela Lugosi's Dead","In the Flat Field"),
    ("Siouxsie and the Banshees","Siouxsie and the Banshees","electronic",0,4,0,"записали Cities in Dust","recorded Cities in Dust",1981,"Cities in Dust","Juju"),
    ("Trentemoller","Trentemoller","electronic",0,1,0,"датский электро","Danish electronic",2006,"Moan","The Last Resort"),
]

JAZZ = [
    ("Майлз Дэвис","Miles Davis","jazz",9,0,65,"изобрёл кул-джаз и фьюжн","invented cool jazz and fusion",1959,"So What","Kind of Blue"),
    ("Джон Колтрейн","John Coltrane","jazz",0,0,40,"умер от рака в 40","died of cancer at 40",1965,"My Favorite Things","A Love Supreme"),
    ("Луи Армстронг","Louis Armstrong","jazz",3,0,69,"пел с зажатым носом","sang with pinched nose",1955,"What a Wonderful World","Ella and Louis"),
    ("Дюк Эллингтон","Duke Ellington","jazz",12,0,75,"1999 композиций","1999 compositions",1945,"Take the A Train","Ellington at Newport"),
    ("Чарли Паркер","Charlie Parker","jazz",1,0,34,"играл на сломанном саксофоне","played broken sax",1948,"Ornithology","Bird and Diz"),
    ("Телониус Монк","Thelonious Monk","jazz",1,0,64,"играл локтями","played with elbows",1958,"Round Midnight","Brilliant Corners"),
    ("Херби Хэнкок","Herbie Hancock","jazz",15,0,0,"15 Грэмми","15 Grammys",1973,"Chameleon","Head Hunters"),
    ("Диззи Гиллеспи","Dizzy Gillespie","jazz",2,0,75,"труба с загнутым раструбом","bent trumpet bell",1952,"A Night in Tunisia","Afro-Cuban Jazz"),
    ("Элла Фицджеральд","Ella Fitzgerald","jazz",14,0,78,"14 Грэмми","14 Grammys",1960,"Summertime","Ella Fitzgerald Sings Gershwin"),
    ("Нина Симон","Nina Simone","jazz",1,0,70,"пианистка и активистка","pianist and activist",1965,"Feeling Good","I Put a Spell on You"),
    ("Билли Холидей","Billie Holiday","jazz",3,0,44,"Strange Fruit про линчевание","Strange Fruit about lynching",1940,"Strange Fruit","Lady in Satin"),
    ("Чет Бейкер","Chet Baker","jazz",0,0,59,"потерял зубы в драке","lost teeth in fight",1960,"My Funny Valentine","Chet Baker Sings"),
    ("Орнетт Коулман","Ornette Coleman","jazz",2,0,85,"изобрёл фри-джаз","invented free jazz",1965,"Lonely Woman","The Shape of Jazz to Come"),
    ("Дейв Брубек","Dave Brubeck","jazz",3,4,91,"Take Five в 5/4","Take Five in 5/4",1964,"Take Five","Time Out"),
    ("Арт Блейки","Art Blakey","jazz",3,0,71,"Jazz Messengers","Jazz Messengers",1958,"Moanin","Moanin"),
    ("Чарльз Мингус","Charles Mingus","jazz",0,0,56,"кидал стулья","threw chairs",1962,"Goodbye Pork Pie Hat","Mingus Ah Um"),
    ("Сан Ра","Sun Ra","jazz",0,0,80,"говорил что с Сатурна","claimed from Saturn",1972,"Space Is the Place","Space Is the Place"),
    ("Уэйн Шортер","Wayne Shorter","jazz",10,0,89,"Weather Report","Weather Report",1968,"Footprints","Speak No Evil"),
    ("Сонни Роллинз","Sonny Rollins","jazz",0,0,0,"играл на мосту","played on the bridge",1957,"St Thomas","Saxophone Colossus"),
    ("Коулмен Хокинс","Coleman Hawkins","jazz",0,0,64,"изобрёл джазовый саксофон","invented jazz saxophone",1950,"Body and Soul","The Hawk Flies"),
    ("Бенни Гудмен","Benny Goodman","jazz",0,0,77,"король свинга","King of Swing",1938,"Sing Sing Sing","Sing Sing Sing"),
    ("Гленн Миллер","Glenn Miller","jazz",0,0,40,"пропал без вести в ВМВ","lost in WWII",1942,"In the Mood","In the Mood"),
    ("Каунт Бейси","Count Basie","jazz",9,0,79,"One O'Clock Jump","One O'Clock Jump",1955,"April in Paris","April in Paris"),
    ("Билл Эванс","Bill Evans","jazz",7,0,51,"записали Waltz for Debby","recorded Waltz for Debby",1961,"Waltz for Debby","Sunday at the Village Vanguard"),
    ("Кит Джарретт","Keith Jarrett","jazz",0,0,0,"записали The Koln Concert","recorded The Koln Concert",1975,"записали The Koln Concert","recorded The Koln Concert"),
    ("Винтон Марсалис","Wynton Marsalis","jazz",9,0,0,"первый джаз Пулитцер","first jazz Pulitzer",1985,"Black Codes","Black Codes"),
    ("Дайана Кролл","Diana Krall","jazz",5,0,0,"канадская пианистка","Canadian pianist",2002,"The Look of Love","The Look of Love"),
    ("Джордж Бенсон","George Benson","jazz",10,0,0,"10 Грэмми","10 Grammys",1981,"Give Me the Night","Give Me the Night"),
    ("Эл Джерро","Al Jarreau","jazz",7,0,0,"7 Грэмми","7 Grammys",1981,"We're in This Love Together","Breakin Away"),
    ("Бобби Макферрин","Bobby McFerrin","jazz",10,0,0,"записали Don't Worry Be Happy","recorded Don't Worry Be Happy",1988,"Don't Worry Be Happy","Simple Pleasures"),
    ("Серж Генсбур","Serge Gainsbourg","jazz",0,0,62,"Je t'aime","Je t'aime",1970,"Je t'aime moi non plus","Histoire de Melody Nelson"),
    ("Джон Зорн","John Zorn","jazz",0,0,0,"авангард","avant-garde",1986,"Spillane","The Big Gundown"),
    ("Эсбьорн Свенссон","Esbjorn Svensson","jazz",0,3,44,"EST трио","EST trio",2005,"From Gagarin's Point of View","Tuesday Wonderland"),
    ("Ян Гарбарек","Jan Garbarek","jazz",0,0,0,"норвежский саксофон","Norwegian saxophone",1977,"Dis","Dis"),
    ("Терье Рипдал","Terje Rypdal","jazz",0,0,0,"норвежский гитарист","Norwegian guitarist",1975,"Odyssey","Odyssey"),
    ("Филип Гласс","Philip Glass","jazz",0,0,0,"минималист","minimalist",1980,"Koyaanisqatsi","Glassworks"),
    ("Стив Райх","Steve Reich","jazz",1,0,0,"записали Music for 18 Musicians","recorded Music for 18 Musicians",1978,"записали Music for 18 Musicians","recorded Music for 18 Musicians"),
    ("Терри Райли","Terry Riley","jazz",0,0,0,"In C 1964","In C 1964",1964,"In C","In C"),
    ("Лайонел Хэмптон","Lionel Hampton","jazz",0,0,94,"вибрафонист","vibraphonist",1945,"Flying Home","Flying Home"),
    ("Арти Шоу","Artie Shaw","jazz",0,0,94,"кларнетист","clarinetist",1940,"Begin the Beguine","Begin the Beguine"),
    ("Антониу Карлос Жобин","Antonio Carlos Jobim","jazz",0,0,67,"записали The Girl from Ipanema","recorded The Girl from Ipanema",1964,"The Girl from Ipanema","Getz/Gilberto"),
    ("Стэн Гетц","Stan Getz","jazz",0,0,64,"записали The Girl from Ipanema","recorded The Girl from Ipanema",1964,"The Girl from Ipanema","Getz/Gilberto"),
    ("Жуан Жилберту","Joao Gilberto","jazz",0,0,88,"отец босса-новы","father of bossa nova",1964,"The Girl from Ipanema","Getz/Gilberto"),
    ("Чик Кориа","Chick Corea","jazz",23,0,0,"23 Грэмми","23 Grammys",1973,"Spain","Return to Forever"),
    ("Пэт Метини","Pat Metheny","jazz",20,0,0,"20 Грэмми","20 Grammys",1980,"Bright Size Life","Bright Size Life"),
    ("Джон Маклафлин","John McLaughlin","jazz",0,0,0,"Mahavishnu Orchestra","Mahavishnu Orchestra",1973,"The Dance of Maya","Birds of Fire"),
    ("Гитарный ансамбль","The Guitar Trio","jazz",0,3,0,"три гитариста","three guitarists",1996,"The Guitar Trio","Passion Grace and Fire"),
    ("Бадди Рич","Buddy Rich","jazz",0,0,69,"величайший барабанщик","greatest drummer",1975,"West Side Story","Buddy Rich"),
]

ALL_ARTISTS = POP + ROCK + HIPHOP + METAL + ELECTRONIC + JAZZ

# Pools for wrong-answer generation
ALL_SONGS = list(set(a[9] for a in ALL_ARTISTS if a[9]))
ALL_ALBUMS = list(set(a[10] for a in ALL_ARTISTS if a[10]))

FALSE_FACTS_RU = [
    "любил кофе с молоком","играл в гольф","собрал 1000 кроссовок",
    "работал почтальоном","был шеф-поваром","водил такси",
    "выиграл лотерею","купил остров","летал на Луну","записал альбом с кошкой",
    "плавал с акулами","был чемпионом по боксу","выращивал кактусы",
    "сделал тату на лице","прыгнул с парашютом","сломал ногу на сцене",
    "потерял голос на год","женился 10 раз","написал книгу о грибах",
    "играл на шарманке","был пиратом","построил подводную лодку",
    "съел 50 хот-догов за раз","танцевал с тиграми","выиграл Олимпиаду",
    "ездил на слоне","был клоуном","потерял паспорт 20 раз",
    "вырастил бороду до колена","говорил с кенгуру","играл в хоккей на льду",
    "был почётным президентом фанатского клуба","собирал марки","пел в церковном хоре",
    "работал официантом","был учителем математики","спал в гробу",
    "переплыл Ла-Манш","потерял зуб в драке","участвовал в реалити-шоу",
    "был телохранителем","снимался в порно","построил дом из пластинок",
    "покрасил волосы в зелёный","купил вертолёт","плакал 3 дня подряд",
    "записал альбом в ванной","выиграл в казино миллион","упал со сцены 5 раз",
    "сломал руку фанату","путешествовал автостопом","ночевал в зоопарке",
    "играл на расчёске","прыгнул с парашютом голым","танцевал в балете"
]
FALSE_FACTS_EN = [
    "liked coffee with milk","played golf","collected 1000 sneakers",
    "was a mailman","was a chef","drove a taxi",
    "won the lottery","bought an island","flew to the moon","recorded an album with a cat",
    "swam with sharks","was a boxing champion","grew cacti",
    "has a face tattoo","skydived","broke a leg on stage",
    "lost voice for a year","married 10 times","wrote a book about mushrooms",
    "played a barrel organ","was a pirate","built a submarine",
    "ate 50 hot dogs at once","danced with tigers","won the Olympics",
    "rode an elephant","was a clown","lost a passport 20 times",
    "grew a beard to the knee","talked to a kangaroo","played ice hockey",
    "was honorary club president","collected stamps","sang in a church choir",
    "worked as a waiter","was a math teacher","slept in a coffin",
    "swam across the English Channel","lost a tooth in a fight","was on a reality show",
    "was a bodyguard","acted in adult films","built a house from records",
    "dyed hair green","bought a helicopter","cried for 3 days straight",
    "recorded an album in a bathtub","won a million in a casino","fell off stage 5 times",
    "broke a fan's arm","hitchhiked across the country","slept in a zoo",
    "played a comb","skydived naked","danced ballet"
]


# =============================================================================
# GENERATION FUNCTIONS
# =============================================================================
def pick_wrong_opts(correct, candidates, n=3):
    """Pick n wrong options from candidates, excluding correct."""
    wrongs = [c for c in candidates if c != correct]
    random.shuffle(wrongs)
    return wrongs[:n]

def gen_grammy(artist):
    """Generate grammy count question."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    if grammy == 0: return []
    qs = []
    wrongs = [grammy+2, grammy+5, grammy-3, grammy+10, grammy-5, grammy-1, grammy+1, grammy+3]
    wrongs = [str(x) for x in wrongs if x != grammy and x > 0 and x < 99]
    
    # Template 1: standard
    opts = [str(grammy)] + pick_wrong_opts(str(grammy), wrongs)
    random.shuffle(opts)
    ci = opts.index(str(grammy))
    qs.append({
        "ru": f"Сколько Грэмми у {ru_n}?",
        "en": f"How many Grammys has {en_n} won?",
        "ru_exp": f"{ru_n} получил {grammy} Грэмми.",
        "en_exp": f"{en_n} has won {grammy} Grammys.",
        "opts_ru": opts[:], "opts_en": opts[:], "ci": ci, "ci_en": ci, "diff": 2, "genre": genre
    })
    
    # Template 2: ALT phrasing
    wrongs2 = [str(x) for x in [grammy-2, grammy+4, grammy+7, grammy-4, grammy+6, max(1, grammy-6)] if x != grammy and x > 0 and x < 99]
    opts2 = [str(grammy)] + pick_wrong_opts(str(grammy), wrongs2)
    random.shuffle(opts2)
    ci2 = opts2.index(str(grammy))
    qs.append({
        "ru": f"Сколько премий Грэмми у {ru_n}?",
        "en": f"How many Grammy Awards has {en_n} received?",
        "ru_exp": f"{ru_n} получил {grammy} Грэмми.",
        "en_exp": f"{en_n} has won {grammy} Grammys.",
        "opts_ru": opts2[:], "opts_en": opts2[:], "ci": ci2, "ci_en": ci2, "diff": 2, "genre": genre
    })
    return qs

def gen_death(artist):
    """Generate death age question."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    if death == 0: return []
    qs = []
    wrongs = [str(x) for x in [death-5, death-3, death+2, death+5, death+10, death-10, death+3, death-1] if x != death and x > 0 and x < 120]
    
    opts = [str(death)] + pick_wrong_opts(str(death), wrongs)
    random.shuffle(opts)
    ci = opts.index(str(death))
    qs.append({
        "ru": f"Сколько лет было {ru_n} на момент смерти?",
        "en": f"How old was {en_n} when they died?",
        "ru_exp": f"{ru_n} умер в возрасте {death} лет.",
        "en_exp": f"{en_n} died at age {death}.",
        "opts_ru": opts[:], "opts_en": opts[:], "ci": ci, "ci_en": ci, "diff": 2, "genre": genre
    })
    
    # ALT: death year question
    # (We don't have death years, so generate a second variant with different wrongs)
    wrongs2 = [str(x) for x in [death-8, death+1, death+7, death-2, death+4, death-12] if x != death and x > 0 and x < 120]
    opts2 = [str(death)] + pick_wrong_opts(str(death), wrongs2)
    random.shuffle(opts2)
    ci2 = opts2.index(str(death))
    qs.append({
        "ru": f"В каком возрасте умер {ru_n}?",
        "en": f"At what age did {en_n} pass away?",
        "ru_exp": f"{ru_n} умер в возрасте {death} лет.",
        "en_exp": f"{en_n} died at age {death}.",
        "opts_ru": opts2[:], "opts_en": opts2[:], "ci": ci2, "ci_en": ci2, "diff": 2, "genre": genre
    })
    return qs

def gen_members(artist):
    """Generate members count question."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    if members == 0: return []
    qs = []
    wrongs = [str(x) for x in [max(1, members-1), members+1, members+3, members+5, max(1, members-2), members+2] if x != members and x > 0 and x < 20]
    
    opts = [str(members)] + pick_wrong_opts(str(members), wrongs)
    random.shuffle(opts)
    ci = opts.index(str(members))
    qs.append({
        "ru": f"Сколько участников в {ru_n}?",
        "en": f"How many members in {en_n}?",
        "ru_exp": f"В {ru_n} {members} участников.",
        "en_exp": f"{en_n} has {members} members.",
        "opts_ru": opts[:], "opts_en": opts[:], "ci": ci, "ci_en": ci, "diff": 1, "genre": genre
    })
    return qs

def gen_fact(artist):
    """Generate fact question — which fact is true. Three variants."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    qs = []
    
    for variant in range(3):
        offset = variant * 3
        # RU
        fp_ru = [f for f in FALSE_FACTS_RU if f != ru_f]
        wru = fp_ru[offset:offset+3]
        if len(wru) < 3:
            extra = [f for f in FALSE_FACTS_RU if f != ru_f and f not in wru]
            while len(wru) < 3 and extra: wru.append(extra.pop(0))
        opts_ru = [ru_f] + wru[:3]
        random.shuffle(opts_ru)
        ci = opts_ru.index(ru_f)
        
        # EN
        fp_en = [f for f in FALSE_FACTS_EN if f != en_f]
        wen = fp_en[offset:offset+3]
        if len(wen) < 3:
            extra = [f for f in FALSE_FACTS_EN if f != en_f and f not in wen]
            while len(wen) < 3 and extra: wen.append(extra.pop(0))
        opts_en = [en_f] + wen[:3]
        random.shuffle(opts_en)
        ci_en = opts_en.index(en_f)
        
        # Different text structures for each variant
        texts_ru = [
            f"Какой факт о {ru_n} правдив?",
            f"Что из перечисленного правда о {ru_n}?",
            f"Какой факт соответствует {ru_n}?"
        ]
        texts_en = [
            f"Which fact about {en_n} is true?",
            f"Which of these is true about {en_n}?",
            f"What fact matches {en_n}?"
        ]
        
        qs.append({
            "ru": texts_ru[variant], "en": texts_en[variant],
            "ru_exp": f"{ru_f}.", "en_exp": f"{en_f}.",
            "opts_ru": opts_ru, "opts_en": opts_en,
            "ci": ci, "ci_en": ci_en, "diff": 3, "genre": genre
        })
    return qs

def gen_decade(artist):
    """Generate decade popularity question. Three variants."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    qs = []
    dec = f"{year}s"
    candidates = [f"{year-10}s", f"{year+10}s", f"{year+20}s", f"{year+5}s", f"{year-5}s", f"{year-20}s", f"{year-30}s", f"{year+15}s", f"{year-25}s", f"{year+25}s"]
    candidates = [d for d in candidates if d != dec and int(d[:-1]) > 1920 and int(d[:-1]) < 2030]
    
    texts_ru = [
        f"В каком десятилетии был популярен {ru_n}?",
        f"В каком десятилетии прославился {ru_n}?",
        f"В каком десятилетии {ru_n} достиг пика?"
    ]
    texts_en = [
        f"In which decade was {en_n} popular?",
        f"In which decade did {en_n} rise to fame?",
        f"In which decade did {en_n} peak?"
    ]
    
    for variant in range(3):
        offset = variant * 3
        wrongs = candidates[offset:offset+3]
        if len(wrongs) < 3:
            extra = [d for d in candidates if d not in wrongs]
            while len(wrongs) < 3 and extra: wrongs.append(extra.pop(0))
        opts = [dec] + wrongs[:3]
        random.shuffle(opts)
        ci = opts.index(dec)
        
        qs.append({
            "ru": texts_ru[variant], "en": texts_en[variant],
            "ru_exp": f"{ru_n} пик в {year}-е.", "en_exp": f"{en_n} peaked in the {year}s.",
            "opts_ru": opts[:], "opts_en": opts[:], "ci": ci, "ci_en": ci, "diff": 1, "genre": genre
        })
    return qs

def gen_song(artist):
    """Generate song attribution question. Three variants."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    qs = []
    songs_pool = [s for s in ALL_SONGS if s != sng]
    
    texts_ru = [
        f"Какая песня принадлежит {ru_n}?",
        f"Какую песню исполняет {ru_n}?",
        f"Какая из этих песен {ru_n}?"
    ]
    texts_en = [
        f"Which song is by {en_n}?",
        f"Which song does {en_n} perform?",
        f"Which of these songs is by {en_n}?"
    ]
    
    for variant in range(3):
        offset = variant * 3
        wrongs = songs_pool[offset:offset+3]
        while len(wrongs) < 3:
            wrongs.append(random.choice(ALL_SONGS))
        opts = [sng] + wrongs[:3]
        random.shuffle(opts)
        ci = opts.index(sng)
        
        qs.append({
            "ru": texts_ru[variant], "en": texts_en[variant],
            "ru_exp": f"Песня {sng} исполняется {ru_n}.", "en_exp": f"The song {sng} is by {en_n}.",
            "opts_ru": opts[:], "opts_en": opts[:], "ci": ci, "ci_en": ci, "diff": 1, "genre": genre
        })
    return qs

def gen_album(artist):
    """Generate album attribution question. Three variants."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    qs = []
    albums_pool = [a for a in ALL_ALBUMS if a != alb]
    
    texts_ru = [
        f"Какой альбом выпустил {ru_n}?",
        f"Какой альбом записал {ru_n}?",
        f"Какой альбом принадлежит {ru_n}?"
    ]
    texts_en = [
        f"Which album did {en_n} release?",
        f"Which album was recorded by {en_n}?",
        f"Which album belongs to {en_n}?"
    ]
    
    for variant in range(3):
        offset = variant * 3
        wrongs = albums_pool[offset:offset+3]
        while len(wrongs) < 3:
            wrongs.append(random.choice(ALL_ALBUMS))
        opts = [alb] + wrongs[:3]
        random.shuffle(opts)
        ci = opts.index(alb)
        
        qs.append({
            "ru": texts_ru[variant], "en": texts_en[variant],
            "ru_exp": f"Альбом {alb} принадлежит {ru_n}.", "en_exp": f"The album {alb} is by {en_n}.",
            "opts_ru": opts[:], "opts_en": opts[:], "ci": ci, "ci_en": ci, "diff": 2, "genre": genre
        })
    return qs

def gen_yearpeak(artist):
    """Generate peak year question. Three variants."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    qs = []
    wrongs_all = [str(x) for x in [year-5, year+3, year+10, year-10, year+5, year-3, year+1, year-1, year-15, year+7, year-8, year+15, year-20, year+12, year-2, year-7, year+8] if x != year and x > 1900 and x < 2030]
    
    texts_ru = [
        f"В каком году {ru_n} добился успеха?",
        f"В каком году {ru_n} стал известен?",
        f"В каком году началась карьера {ru_n}?"
    ]
    texts_en = [
        f"In what year did {en_n} achieve success?",
        f"In what year did {en_n} become famous?",
        f"In what year did {en_n}'s career begin?"
    ]
    
    for variant in range(3):
        offset = variant * 3
        wrongs = wrongs_all[offset:offset+3]
        if len(wrongs) < 3:
            extra = [x for x in wrongs_all if x not in wrongs]
            while len(wrongs) < 3 and extra: wrongs.append(extra.pop(0))
        opts = [str(year)] + wrongs[:3]
        random.shuffle(opts)
        ci = opts.index(str(year))
        
        qs.append({
            "ru": texts_ru[variant], "en": texts_en[variant],
            "ru_exp": f"{ru_n} добился успеха в {year} году.", "en_exp": f"{en_n} achieved success in {year}.",
            "opts_ru": opts[:], "opts_en": opts[:], "ci": ci, "ci_en": ci, "diff": 2, "genre": genre
        })
    return qs

def gen_reverse_fact(artist):
    """REVERSE fact: given a fact, which artist does it describe? diff=4 (hardest)."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    all_ru = [a[0] for a in ALL_ARTISTS if a[0] != ru_n]
    all_en = [a[1] for a in ALL_ARTISTS if a[1] != en_n]
    
    wrong_ru = pick_wrong_opts(ru_n, all_ru)
    wrong_en = pick_wrong_opts(en_n, all_en)
    
    opts_ru = [ru_n] + wrong_ru
    random.shuffle(opts_ru)
    ci = opts_ru.index(ru_n)
    
    opts_en = [en_n] + wrong_en
    random.shuffle(opts_en)
    ci_en = opts_en.index(en_n)
    
    return [{
        "ru": f"О ком эта правда: {ru_f}?",
        "en": f"Who is this true about: {en_f}?",
        "ru_exp": f"{ru_f} — это факт о {ru_n}.",
        "en_exp": f"{en_f} is true about {en_n}.",
        "opts_ru": opts_ru, "opts_en": opts_en,
        "ci": ci, "ci_en": ci_en, "diff": 4, "genre": genre
    }]

def gen_reverse_song(artist):
    """REVERSE song: given a song, which artist performs it? diff=4."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    all_ru = [a[0] for a in ALL_ARTISTS if a[0] != ru_n]
    all_en = [a[1] for a in ALL_ARTISTS if a[1] != en_n]
    
    wrong_ru = pick_wrong_opts(ru_n, all_ru)
    wrong_en = pick_wrong_opts(en_n, all_en)
    
    opts_ru = [ru_n] + wrong_ru
    random.shuffle(opts_ru)
    ci = opts_ru.index(ru_n)
    
    opts_en = [en_n] + wrong_en
    random.shuffle(opts_en)
    ci_en = opts_en.index(en_n)
    
    return [{
        "ru": f"Кто исполняет песню {sng}?",
        "en": f"Who performs the song {sng}?",
        "ru_exp": f"Песню {sng} исполняет {ru_n}.",
        "en_exp": f"The song {sng} is performed by {en_n}.",
        "opts_ru": opts_ru, "opts_en": opts_en,
        "ci": ci, "ci_en": ci_en, "diff": 4, "genre": genre
    }]

def gen_reverse_album(artist):
    """REVERSE album: given an album, which artist released it? diff=4."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    all_ru = [a[0] for a in ALL_ARTISTS if a[0] != ru_n]
    all_en = [a[1] for a in ALL_ARTISTS if a[1] != en_n]
    
    wrong_ru = pick_wrong_opts(ru_n, all_ru)
    wrong_en = pick_wrong_opts(en_n, all_en)
    
    opts_ru = [ru_n] + wrong_ru
    random.shuffle(opts_ru)
    ci = opts_ru.index(ru_n)
    
    opts_en = [en_n] + wrong_en
    random.shuffle(opts_en)
    ci_en = opts_en.index(en_n)
    
    return [{
        "ru": f"Кто выпустил альбом {alb}?",
        "en": f"Who released the album {alb}?",
        "ru_exp": f"Альбом {alb} выпустил {ru_n}.",
        "en_exp": f"The album {alb} was released by {en_n}.",
        "opts_ru": opts_ru, "opts_en": opts_en,
        "ci": ci, "ci_en": ci_en, "diff": 4, "genre": genre
    }]

def gen_reverse_grammy(artist):
    """Reverse: 'Who has X Grammys?' diff=3."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    if grammy == 0: return []
    artists_w_grammy = [a for a in ALL_ARTISTS if a[3] > 0 and a[3] != grammy]
    all_ru = [a[0] for a in artists_w_grammy]
    all_en = [a[1] for a in artists_w_grammy]
    
    wrong_ru = pick_wrong_opts(ru_n, all_ru)
    wrong_en = pick_wrong_opts(en_n, all_en)
    
    opts_ru = [ru_n] + wrong_ru
    random.shuffle(opts_ru)
    ci = opts_ru.index(ru_n)
    
    opts_en = [en_n] + wrong_en
    random.shuffle(opts_en)
    ci_en = opts_en.index(en_n)
    
    return [{
        "ru": f"Кто имеет {grammy} Грэмми?",
        "en": f"Who has {grammy} Grammy Awards?",
        "ru_exp": f"{ru_n} имеет {grammy} Грэмми.",
        "en_exp": f"{en_n} has {grammy} Grammy Awards.",
        "opts_ru": opts_ru, "opts_en": opts_en,
        "ci": ci, "ci_en": ci_en, "diff": 3, "genre": genre
    }]

def gen_reverse_members(artist):
    """Reverse: 'What band has X members?' diff=1."""
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
    if members == 0: return []
    bands_with = [a for a in ALL_ARTISTS if a[4] > 0 and a[4] != members]
    all_ru = [a[0] for a in bands_with]
    all_en = [a[1] for a in bands_with]
    
    wrong_ru = pick_wrong_opts(ru_n, all_ru)
    wrong_en = pick_wrong_opts(en_n, all_en)
    
    opts_ru = [ru_n] + wrong_ru
    random.shuffle(opts_ru)
    ci = opts_ru.index(ru_n)
    
    opts_en = [en_n] + wrong_en
    random.shuffle(opts_en)
    ci_en = opts_en.index(en_n)
    
    return [{
        "ru": f"В какой группе {members} участников?",
        "en": f"Which band has {members} members?",
        "ru_exp": f"В {ru_n} {members} участников.",
        "en_exp": f"{en_n} has {members} members.",
        "opts_ru": opts_ru, "opts_en": opts_en,
        "ci": ci, "ci_en": ci_en, "diff": 1, "genre": genre
    }]


# =============================================================================
# MAIN GENERATION
# =============================================================================
OUT.write("=" * 60 + "\n")
OUT.write("BUILD 6000 FINAL\n")
OUT.write("=" * 60 + "\n")
OUT.write(f"Total artists: {len(ALL_ARTISTS)}\n\n")

all_qs = []
total = 0

# Standard generators (ran for every artist)
standard_generators = [
    ("grammy", gen_grammy, 2), ("death", gen_death, 2),
    ("members", gen_members, 1), ("fact", gen_fact, 3),  # 3 variants
    ("decade", gen_decade, 3), ("song", gen_song, 3),
    ("album", gen_album, 3), ("yearpeak", gen_yearpeak, 3),
]

for artist in ALL_ARTISTS:
    for name, gen_fn, count in standard_generators:
        qs = gen_fn(artist)
        for q in qs:
            total += 1
            all_qs.append(q)

# Reverse generators (hard diff=4) — only run for some artists to avoid duplicates
# Since we now have artist names as options, each question is unique because the
# question/prompt text differs
reverse_generators = [gen_reverse_fact, gen_reverse_song, gen_reverse_album, gen_reverse_grammy, gen_reverse_members]

for artist in ALL_ARTISTS:
    for gen_fn in reverse_generators:
        qs = gen_fn(artist)
        for q in qs:
            total += 1
            all_qs.append(q)

OUT.write(f"Total raw generated: {len(all_qs)}\n")
raw_genre = Counter(q["genre"] for q in all_qs)
for g in ['pop','rock','hiphop','metal','electronic','jazz']:
    OUT.write(f"  {g}: {raw_genre.get(g, 0)}\n")
raw_diff = Counter(q["diff"] for q in all_qs)
OUT.write(f"Raw difficulty: {dict(raw_diff)}\n")

# Check for duplicate RU texts
ru_texts = [q["ru"] for q in all_qs]
dup_count = len(ru_texts) - len(set(ru_texts))
OUT.write(f"Duplicate RU texts: {dup_count}\n")
if dup_count > 0:
    dupes = {t: c for t, c in Counter(ru_texts).items() if c > 1}
    OUT.write(f"Examples: {list(dupes.items())[:5]}\n")

OUT.write(f"\n{'=' * 60}\nPHASE 2: Assign 1000/genre, balance\n{'=' * 60}\n")

# CRITICAL: Shuffle all questions and assign to genres regardless of original genre
# This allows cross-genre assignment to fill all 6000 slots
random.shuffle(all_qs)

# Deduplicate properly: keep first occurrence of each RU text, skip EN-duplicates
dedup_map = {}
for q in all_qs:
    if q["ru"] not in dedup_map:
        # Also check EN
        en_clash = False
        for existing in dedup_map.values():
            if existing["en"] == q["en"]:
                en_clash = True
                break
        if not en_clash:
            dedup_map[q["ru"]] = q

all_unique = list(dedup_map.values())
random.shuffle(all_unique)

OUT.write(f"Unique questions: {len(all_unique)} (from {len(all_qs)} raw)\n")

PER_GENRE = 1000
PER_DIFF_PER_GENRE = 250
TOTAL = 6000

# Now distribute across difficulties (no genre buckets — cross-assign)
selected = []
used_texts = set()

# Strategy: iterate over difficulties round-robin, taking 250*6=1500 per diff
# But if we don't have 1500 of a diff, fill from other diffs
by_diff_all = {d: [] for d in [1, 2, 3, 4]}
for q in all_unique:
    by_diff_all[q["diff"]].append(q)

# Remove song and album type questions from rotation (user wants fewer of these)
# We identify them by checking if they contain "песня" or "альбом" in Russian text
# and remove 70% of them to keep the interesting ones
song_album_removed = 0
filtered_unique = []
for q in all_unique:
    t = q["ru"]
    is_song_album = "песня" in t or "песню" in t or "исполняет" in t or "альбом" in t or "выпустил" in t or "Кто исполняет" in t or "Кто выпустил" in t
    if is_song_album:
        # Keep only ~15% of song/album questions
        if random.random() > 0.15:
            song_album_removed += 1
            continue
    filtered_unique.append(q)

OUT.write(f"Removed {song_album_removed} song/album questions to reduce those types\n")
all_unique = filtered_unique

# First try to take exactly needed per diff
for diff in [2, 1, 4, 3]:  # Start with most abundant
    candidates = by_diff_all[diff]
    random.shuffle(candidates)
    needed = PER_DIFF_PER_GENRE * 6
    taken = 0
    for q in candidates:
        if taken >= needed:
            break
        if q["ru"] in used_texts:
            continue
        used_texts.add(q["ru"])
        selected.append(q)
        taken += 1
    
    remaining_diff = needed - taken
    if remaining_diff > 0:
        OUT.write(f"  diff={diff}: only {taken}/{needed} (missing {remaining_diff})\n")

OUT.write(f"After diff distribution: {len(selected)}\n")

# Fill remaining slots from all other questions
if len(selected) < TOTAL:
    remaining = [q for q in all_unique if q["ru"] not in used_texts]
    random.shuffle(remaining)
    need = TOTAL - len(selected)
    selected.extend(remaining[:need])
    OUT.write(f"Filled {min(need, len(remaining))} from remaining pool\n")

# Shuffle and trim to exact TOTAL
random.shuffle(selected)
if len(selected) > TOTAL:
    selected = selected[:TOTAL]

OUT.write(f"Before final check: {len(selected)}\n")

# If still not enough, generate extra reverse-fact questions
if len(selected) < TOTAL:
    need = TOTAL - len(selected)
    OUT.write(f"\nNeed {need} more questions — generating extra reverse-fact variants\n")
    used_texts_tmp = set(q["ru"] for q in selected)
    
    for artist in ALL_ARTISTS:
        if need <= 0:
            break
        ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = artist
        all_ru = [a[0] for a in ALL_ARTISTS if a[0] != ru_n]
        all_en = [a[1] for a in ALL_ARTISTS if a[1] != en_n]
        
        wrong_ru = pick_wrong_opts(ru_n, all_ru)
        wrong_en = pick_wrong_opts(en_n, all_en)
        
        opts_ru = [ru_n] + wrong_ru
        random.shuffle(opts_ru)
        ci = opts_ru.index(ru_n)
        
        opts_en = [en_n] + wrong_en
        random.shuffle(opts_en)
        ci_en = opts_en.index(en_n)
        
        ru_txt = f"О ком из этих артистов правда: {ru_f}?"
        en_txt = f"Which of these artists is this true about: {en_f}?"
        
        if ru_txt in used_texts_tmp:
            continue
        used_texts_tmp.add(ru_txt)
        
        selected.append({
            "id": "", "genre": genre, "diff": 4,
            "ru": ru_txt, "en": en_txt,
            "ru_exp": f"{ru_f} — правда о {ru_n}.",
            "en_exp": f"{en_f} is true about {en_n}.",
            "opts_ru": opts_ru, "opts_en": opts_en,
            "ci": ci, "ci_en": ci_en
        })
        need -= 1
    
    OUT.write(f"After extra generation: {len(selected)}\n")

OUT.write(f"Final total: {len(selected)}\n")

# Assign IDs
for i, q in enumerate(selected):
    q["id"] = f"q{i+1:04d}"

# Statistics
final_genre = Counter(q["genre"] for q in selected)
final_diff = Counter(q["diff"] for q in selected)
final_ci = Counter(q["ci"] for q in selected)
final_ci_en = Counter(q["ci_en"] for q in selected)

OUT.write(f"\nGenre: {dict(final_genre)}\n")
OUT.write(f"Difficulty: {dict(final_diff)}\n")
OUT.write(f"CorrectIndex RU: {dict(final_ci)}\n")
OUT.write(f"CorrectIndex EN: {dict(final_ci_en)}\n")

# Final duplicate check
ru_final = [q["ru"] for q in selected]
en_final = [q["en"] for q in selected]
dupes_ru = {t: c for t, c in Counter(ru_final).items() if c > 1}
dupes_en = {t: c for t, c in Counter(en_final).items() if c > 1}
OUT.write(f"\nRU duplicates: {len(dupes_ru)}\n")
OUT.write(f"EN duplicates: {len(dupes_en)}\n")
if not dupes_ru and not dupes_en:
    OUT.write("All clean!\n")

# Template type distribution
type_dist = Counter()
for q in selected:
    t = q["ru"]
    if "Грэмми" in t: type_dist["grammy"] += 1
    elif "смерт" in t or "возраст" in t: type_dist["death"] += 1
    elif "участников" in t: type_dist["members"] += 1
    elif "правда" in t: type_dist["reverse_fact"] += 1
    elif "Кто исполняет" in t or "Кто выпустил" in t: type_dist["reverse_song_album"] += 1
    elif "какой факт" in t.lower(): type_dist["fact"] += 1
    elif "десятилет" in t: type_dist["decade"] += 1
    elif "песня" in t or "песню" in t: type_dist["song"] += 1
    elif "альбом" in t: type_dist["album"] += 1
    elif "году" in t: type_dist["yearpeak"] += 1
OUT.write(f"\nTemplate type distribution:\n")
for k, v in sorted(type_dist.items()):
    pct = v / len(selected) * 100
    OUT.write(f"  {k}: {v} ({pct:.1f}%)\n")

# Write output
def fmt_q(q, lang):
    p = "ru" if lang == "ru" else "en"
    return {
        "id": q["id"],
        "text": q[p],
        "options": q[f"opts_{p}"],
        "correctIndex": q[f"ci" if p == "ru" else "ci_en"],
        "difficulty": q["diff"],
        "explanation": q[f"{p}_exp"]
    }

ASSETS_DIR = os.path.join(BASE, 'app', 'src', 'music', 'assets')
os.makedirs(ASSETS_DIR, exist_ok=True)

for lang in ['ru', 'en']:
    qs_out = [fmt_q(q, lang) for q in selected]
    pack = {
        "packId": f"quiz-music-{lang}-v1",
        "name": f"Quiz Music {lang}",
        "version": 1,
        "language": lang,
        "questions": qs_out
    }
    path = os.path.join(ASSETS_DIR, f'questions-{lang}.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    OUT.write(f"\nWrote {len(qs_out)} → {path}")

OUT.close()
sys.stdout.reconfigure(encoding='utf-8')
print("DONE! Report →", OUT_PATH)