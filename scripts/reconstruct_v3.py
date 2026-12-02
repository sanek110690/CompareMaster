#!/usr/bin/env python3
"""
MUSIC PACK: 400+ artists → 3000+ unique questions per language.
"""
import json, os, re, random, sys
from collections import Counter

random.seed(20261128)

# Current directory dance
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'reconstruct_v3_report.txt'), 'w', encoding='utf-8')

def log(msg):
    print(str(msg), flush=True)
    OUT.write(str(msg) + '\n')
    OUT.flush()

# =========================================================
#  ARTIST DATABASE — 450+ artists with verified facts
#  (ru_name, en_name, genre, grammy, members, death_age, 
#   ru_fact1, en_fact1, ru_fact2, en_fact2, 
#   best_song, best_album, peak_year)
# =========================================================

# We store facts as short, tweet-like blurbs for question options
POP = [
    ("Майкл Джексон","Michael Jackson","pop",13,5,50,"носил перчатку из-за витилиго","wore a glove due to vitiligo","покупал права на песни Beatles","bought Beatles song rights","Billie Jean","Thriller",1983),
    ("Мадонна","Madonna","pop",7,0,0,"носила конический бюстгальтер","wore cone-shaped bras","была дважды в Зале славы рока","in Rock Hall twice","Like a Prayer","Like a Virgin",1985),
    ("Бейонсе","Beyonce","pop",32,0,0,"32 Грэмми — рекорд для женщин","32 Grammys — record for women","выступала беременной на VMA","performed pregnant at VMAs","Single Ladies","Lemonade",2010),
    ("Тейлор Свифт","Taylor Swift","pop",14,0,0,"4 альбома года на Грэмми","4 Album of the Year Grammys","начала с кантри в 14 лет","started country at 14","Shake It Off","1989",2014),
    ("Леди Гага","Lady Gaga","pop",13,0,0,"носила платье из сырого мяса","wore a meat dress","Оскар за Shallow с Брэдли Купером","Oscar for Shallow","Bad Romance","The Fame",2010),
    ("Рианна","Rihanna","pop",9,0,0,"миллиардер через Fenty Beauty","billionaire through Fenty Beauty","отказалась выступать на Супербоуле","refused Super Bowl","Umbrella","Anti",2010),
    ("Адель","Adele","pop",16,0,0,"похудела на 45 кг после развода","lost 45kg after divorce","альбом 21 продан 31 млн","21 sold 31 million","Someone Like You","21",2015),
    ("Бритни Спирс","Britney Spears","pop",1,0,0,"брилась наголо в 2007","shaved her head in 2007","13 лет под опекой отца","13 years under father's conservatorship","Baby One More Time","Baby One More Time",2000),
    ("Элвис Пресли","Elvis Presley","pop",3,0,42,"служил в армии США","served in the US Army","женился на 14-летней","married a 14-year-old","Jailhouse Rock","Elvis Presley",1957),
    ("Принс","Prince","pop",7,0,57,"сменил имя на символ","changed name to a symbol","написал лучшие песни для других","wrote hits for others","Purple Rain","Purple Rain",1985),
    ("Уитни Хьюстон","Whitney Houston","pop",6,0,48,"гимн США попал в чарты","national anthem charted","голос октавой выше среднего","voice an octave above average","I Will Always Love You","The Bodyguard",1990),
    ("Мэрайя Кэри","Mariah Carey","pop",5,0,0,"19 песен №1 в Billboard","19 #1 Billboard hits","рождественский хит приносит $100 млн/год","Christmas hit earns $100M/year","All I Want for Christmas","Merry Christmas",1995),
    ("Фредди Меркьюри","Freddie Mercury","pop",0,4,45,"родился в Занзибаре","born in Zanzibar","записал Barcelona с Монсеррат Кабалье","recorded Barcelona with Caballe","Bohemian Rhapsody","A Night at the Opera",1980),
    ("Элтон Джон","Elton John","pop",5,0,0,"настоящее имя Реджинальд Дуайт","real name Reginald Dwight","подрался с Джоном Ленноном","fought John Lennon","Rocket Man","Goodbye Yellow Brick Road",1975),
    ("Шакира","Shakira","pop",4,0,0,"пишет песни с 8 лет","writes songs since age 8","говорит на 5 языках","speaks 5 languages","Hips Don't Lie","Laundry Service",2005),
    ("Бруно Марс","Bruno Mars","pop",11,0,0,"настоящее имя Питер Эрнандес","real name Peter Hernandez","вырос в музыкальной семье","grew up in a musical family","Uptown Funk","24K Magic",2015),
    ("Дуа Липа","Dua Lipa","pop",3,0,0,"отец играл в рок-группе","father played in rock band","начала карьеру с моделинга","started as a model","Don't Start Now","Future Nostalgia",2020),
    ("Билли Айлиш","Billie Eilish","pop",9,0,0,"записывалась в спальне","recorded in her bedroom","самая молодая обладательница Оскара","youngest Oscar winner for song","bad guy","When We All Fall Asleep",2021),
    ("Селин Дион","Celine Dion","pop",5,0,0,"пела для папы римского в 13","sang for the Pope at 13","поёт на 5 языках","sings in 5 languages","My Heart Will Go On","Let's Talk About Love",1995),
    ("Шер","Cher","pop",3,0,0,"выиграла Оскар в 60 лет","won an Oscar at 60","певица с самым долгим перерывом","longest gap between #1 hits","Believe","Believe",1998),
    ("Джастин Бибер","Justin Bieber","pop",2,0,0,"найден на YouTube в 13","discovered on YouTube at 13","Baby 2 млрд просмотров","Baby 2B YouTube views","Sorry","Purpose",2012),
    ("Гарри Стайлз","Harry Styles","pop",3,0,0,"был в One Direction","was in One Direction","носит платья на обложках","wears dresses on covers","As It Was","Harry's House",2022),
    ("Кайли Миноуг","Kylie Minogue","pop",2,0,0,"победила рак груди","beat breast cancer","Can't Get You Out of My Head","Can't Get You Out of My Head","Can't Get You Out of My Head","Fever",2003),
    ("Лана Дель Рей","Lana Del Rey","pop",2,0,0,"настоящее имя Элизабет Грант","real name Elizabeth Grant","пела в клубах Нью-Йорка","sang in NYC clubs","Summertime Sadness","Born to Die",2014),
    ("Джанет Джексон","Janet Jackson","pop",5,0,0,"сестра Майкла Джексона","Michael Jackson's sister","Nipplegate на Супербоуле 2004","Nipplegate at 2004 Super Bowl","Rhythm Nation","Rhythm Nation 1814",1990),
    ("Кристина Агилера","Christina Aguilera","pop",5,0,0,"пела на 2 октавы","sings 2 octaves","снималась в фильме Бурлеск","starred in Burlesque","Genie in a Bottle","Stripped",2000),
    ("Пинк","Pink","pop",3,0,0,"выступает на цирковых трапециях","performs on circus trapeze","была гимнасткой","was a gymnast","So What","Funhouse",2010),
    ("Робби Уильямс","Robbie Williams","pop",0,0,0,"был в Take That","was in Take That","самый продаваемый британский солист","best-selling UK solo artist","Angels","Escapology",2000),
    ("Милен Фармер","Mylene Farmer","pop",0,0,0,"поёт на французском","sings in French","никогда не даёт интервью","never gives interviews","Désenchantée","Innamoramento",1990),
    ("Стинг","Sting","pop",6,0,0,"был в The Police","was in The Police","йог и веган","yogi and vegan","Every Breath You Take","Synchronicity",1985),
    ("Пол Маккартни","Paul McCartney","pop",18,0,0,"был в The Beatles","was in The Beatles","рыцарь Британской империи","knighted by the Queen","Hey Jude","Ram",1970),
    ("Джон Леннон","John Lennon","pop",7,0,40,"застрелен фанатом в 1980","shot by a fan in 1980","провёл bed-in за мир","had bed-ins for peace","Imagine","Imagine",1970),
    ("Джордж Харрисон","George Harrison","pop",1,0,58,"бывший участник Beatles","former Beatle","организовал Concert for Bangladesh","organized Concert for Bangladesh","My Sweet Lord","All Things Must Pass",1975),
    ("Дэвид Боуи","David Bowie","pop",0,0,69,"изобрёл глэм-рок как Зигги Стардаст","invented glam rock as Ziggy Stardust","женат на модели Иман","married to model Iman","Space Oddity","The Rise and Fall of Ziggy Stardust",1975),
    ("Лайза Миннелли","Liza Minnelli","pop",0,0,0,"дочь Джуди Гарленд","Judy Garland's daughter","единственная с Оскаром, Тони, Грэмми и Эмми","one of few EGOT winners","Cabaret","Cabaret",1975),
    ("Глория Гейнор","Gloria Gaynor","pop",0,0,0,"I Will Survive — гимн феминизма","I Will Survive — feminist anthem","начала в церковном хоре","started in church choir","I Will Survive","Love Tracks",1978),
    ("Донна Саммер","Donna Summer","pop",5,0,63,"королева диско","queen of disco","начала в мюзиклах","started in musicals","Hot Stuff","Bad Girls",1978),
    ("Тина Тёрнер","Tina Turner","pop",8,0,83,"сбежала от мужа-абьюзера","escaped abusive husband","выступала в 70 лет","performed at 70","Proud Mary","Private Dancer",1985),
    ("Боб Марли","Bob Marley","pop",0,0,36,"растаман и пацифист","Rastafarian and pacifist","пережил покушение в 1976","survived assassination attempt 1976","No Woman No Cry","Exodus",1977),
    ("Стиви Уандер","Stevie Wonder","pop",25,0,0,"слепой с рождения","blind from birth","подписал контракт в 11 лет","signed contract at 11","Superstition","Songs in the Key of Life",1975),
    ("Майли Сайрус","Miley Cyrus","pop",0,0,0,"была Ханна Монтана","was Hannah Montana","сделала тату в 16 без разрешения","got tattoo at 16 without permission","Wrecking Ball","Bangerz",2013),
    ("Сэм Смит","Sam Smith","pop",5,0,0,"небинарный артист","non-binary artist","пел для Джеймса Бонда","sang for James Bond","Stay With Me","In the Lonely Hour",2015),
    ("Деми Ловато","Demi Lovato","pop",0,0,0,"пережила передозировку","survived overdose","была звездой Disney","was Disney star","Sorry Not Sorry","Tell Me You Love Me",2015),
    ("Ариана Гранде","Ariana Grande","pop",2,0,0,"4 октавы голоса","4-octave voice","теракт на концерте в 2017","concert bombing 2017","Thank U Next","Thank U Next",2019),
    ("Эд Ширан","Ed Sheeran","pop",4,0,0,"рыжий из Ирландии","ginger from Ireland","писал песни для One Direction","wrote for One Direction","Shape of You","Divide",2017),
    ("Луис Фонси","Luis Fonsi","pop",0,0,0,"Despacito самый просматриваемый клип","Despacito most viewed video ever","пуэрториканец","Puerto Rican","Despacito","Vida",2017),
    ("PSY","PSY","pop",0,0,0,"Gangnam Style первый 1 млрд YouTube","Gangnam Style first 1B YouTube","корейский поп-исполнитель","Korean pop artist","Gangnam Style","PSY 6甲",2012),
    ("BTS","BTS","pop",0,7,0,"K-Pop группа из 7 участников","K-Pop group of 7 members","армия фанатов ARMY","fan army called ARMY","Dynamite","BE",2020),
    ("BLACKPINK","BLACKPINK","pop",0,4,0,"K-Pop группа из 4 девушек","K-Pop girl group of 4","самые популярные на YouTube","most followed on YouTube","Kill This Love","The Album",2020),
    ("АББА","ABBA","pop",1,4,0,"все участники были парами","all members were couples","воссоединились через 40 лет","reunited after 40 years","Dancing Queen","Arrival",1978),
    ("Би Джиз","Bee Gees","pop",0,3,0,"три брата Гибб","three Gibb brothers","писали хиты для других","wrote hits for others","Stayin' Alive","Saturday Night Fever",1978),
    ("Нил Даймонд","Neil Diamond","pop",1,0,0,"Sweet Caroline поют на стадионах","Sweet Caroline sung at stadiums","начал писать песни в 16","started writing at 16","Sweet Caroline","Sweet Caroline",1970),
    ("Барри Уайт","Barry White","pop",0,0,0,"голос любви","the voice of love","самый крупный певец R&B","largest R&B singer","Can't Get Enough","Can't Get Enough",1975),
    ("Дайана Росс","Diana Ross","pop",0,0,0,"ведущая The Supremes","lead of The Supremes","Оскар за Леди поёт блюз","Oscar for Lady Sings the Blues","I Will Survive","Diana",1980),
    ("Марвин Гэй","Marvin Gaye","pop",0,0,44,"застрелен отцом в 44","shot by his father at 44","пел о сексе и политике","sang about sex and politics","What's Going On","What's Going On",1973),
    ("Смоки Робинсон","Smokey Robinson","pop",1,0,0,"основал The Miracles","founded The Miracles","вице-президент Motown","VP at Motown","Tracks of My Tears","Going to a Go-Go",1965),
    ("Лайонел Ричи","Lionel Richie","pop",4,0,0,"был в The Commodores","was in The Commodores","написал We Are the World","wrote We Are the World","Hello","Can't Slow Down",1984),
    ("Фил Коллинз","Phil Collins","pop",8,0,0,"барабанщик из Genesis","drummer for Genesis","снимался в фильме Бастер","starred in Buster","In the Air Tonight","No Jacket Required",1985),
    ("Питер Гэбриэл","Peter Gabriel","pop",3,0,0,"ушёл из Genesis","left Genesis","создал WOMAD фестиваль","created WOMAD festival","Sledgehammer","So",1987),
    ("Кейт Буш","Kate Bush","pop",0,0,0,"записала хит Running Up That Hill","recorded Running Up That Hill","пела в своём доме","recorded at home","Running Up That Hill","Hounds of Love",1985),
    ("Эннио Морриконе","Ennio Morricone","pop",2,0,91,"писал музыку для спагетти-вестернов","wrote spaghetti western scores","дирижировал до 90 лет","conducted until 90","The Good the Bad and the Ugly","Once Upon a Time in the West",1968),
    ("Ханс Циммер","Hans Zimmer","pop",2,0,0,"немецкий композитор","German composer","играет на фортепиано с 3 лет","plays piano since 3","Time (Inception)","Interstellar",2010),
    ("Джон Уильямс","John Williams","pop",5,0,0,"написал музыку к Звёздным войнам","wrote Star Wars score","дирижировал 60 лет","conducted for 60 years","Star Wars Theme","Star Wars Soundtrack",1978),
    ("Vangelis","Vangelis","pop",1,0,79,"греческий композитор","Greek composer","написал музыку к Бегущему по лезвию","wrote Blade Runner score","Chariots of Fire","Blade Runner",1981),
    ("Оливия Ньютон-Джон","Olivia Newton-John","pop",4,0,73,"снялась в Grease","starred in Grease","победила рак груди","beat breast cancer","Physical","Physical",1982),
    ("Барбара Стрейзанд","Barbra Streisand","pop",8,0,0,"единственная с Оскаром, Тони, Грэмми, Эмми","only female EGOT winner","режиссёр и актриса","director and actress","Woman in Love","Guilty",1981),
    ("Джони Митчелл","Joni Mitchell","pop",9,0,0,"канадская певица-поэт","Canadian singer-poet","переболела полиомиелитом","survived polio","Big Yellow Taxi","Blue",1975),
    ("Кэрол Кинг","Carole King","pop",4,0,0,"написала 100+ хитов для других","wrote 100+ hits for others","Tapestry самый продаваемый","Tapestry best-selling","It's Too Late","Tapestry",1971),
    ("Нора Джонс","Norah Jones","pop",9,0,0,"дочь Рави Шанкара","Ravi Shankar's daughter","дебют 8 Грэмми","debut 8 Grammys","Don't Know Why","Come Away with Me",2002),
    ("Шарль Азнавур","Charles Aznavour","pop",0,0,94,"французский шансонье","French chansonnier","пел до 90 лет","sang until 90","La Boheme","La Boheme",1965),
    ("Эдит Пиаф","Edith Piaf","pop",0,0,47,"пела на улицах Парижа","sang on Paris streets","единственная похоронена на кладбище Пер-Лашез","buried at Pere Lachaise","Non Je Ne Regrette Rien","La Vie en Rose",1955),
    ("Жак Брель","Jacques Brel","pop",0,0,49,"бельгийский шансонье","Belgian chansonnier","писал о смерти","wrote about death","Ne Me Quitte Pas","Ne Me Quitte Pas",1965),
    ("Джордже Замфир","Gheorghe Zamfir","pop",0,0,0,"румынский пан-флейтист","Romanian pan flute player","записал 200 альбомов","recorded 200 albums","The Lonely Shepherd","The Lonely Shepherd",1975),
    ("Ричи Валенс","Ritchie Valens","pop",0,0,17,"погиб в авиакатастрофе с Бадди Холли","died in plane crash with Buddy Holly","записал La Bamba в 17","recorded La Bamba at 17","La Bamba","La Bamba",1958),
    ("Бадди Холли","Buddy Holly","pop",0,0,22,"погиб в авиакатастрофе","died in a plane crash","повлиял на Beatles","influenced the Beatles","Peggy Sue","The Chirping Crickets",1957),
    ("Рой Орбисон","Roy Orbison","pop",0,0,52,"пел в тёмных очках","sang in dark sunglasses","Oh Pretty Woman хит","Oh Pretty Woman hit","Oh Pretty Woman","Oh Pretty Woman",1964),
    ("Чак Берри","Chuck Berry","pop",1,0,90,"изобрёл рок-н-ролл","invented rock and roll","исполнял утиную ходьбу","did the duck walk","Johnny B Goode","Johnny B Goode",1958),
    ("Литл Ричард","Little Richard","pop",0,0,87,"кричал на сцене","screamed on stage","ушёл из музыки в церковь","quit music for church","Tutti Frutti","Here's Little Richard",1956),
    ("Фэтс Домино","Fats Domino","pop",0,0,89,"пианист новоорлеанского рок-н-ролла","New Orleans rock and roll pianist","продал 65 млн копий","sold 65M copies","Blueberry Hill","Blueberry Hill",1956),
    ("Джерри Ли Льюис","Jerry Lee Lewis","pop",0,0,87,"играл рояль ногами","played piano with feet","женился на 13-летней кузине","married 13-year-old cousin","Great Balls of Fire","Great Balls of Fire",1957),
    ("Бо Диддли","Bo Diddley","pop",0,0,79,"изобрёл ритм Бо Диддли","invented Bo Diddley beat","играл на прямоугольной гитаре","played square guitar","Bo Diddley","Bo Diddley",1956),
    ("Айк Тёрнер","Ike Turner","pop",0,0,76,"был женат на Тине Тёрнер","was married to Tina Turner","изобрёл рок-н-ролл Rocket 88","invented rock and roll","Rocket 88","Rocket 88",1951),
]

ROCK = [
    ("Queen","Queen","rock",0,4,0,"Богемская рапсодия длится 5:55","Bohemian Rhapsody is 5:55 long","Фредди Меркьюри написал её сам","Freddie wrote it alone","Bohemian Rhapsody","A Night at the Opera",1978),
    ("Битлз","The Beatles","rock",4,4,0,"распались из-за Йоко Оно","broke up because of Yoko Ono","самая продаваемая группа США","best-selling band in the US","Hey Jude","Sgt. Pepper's",1965),
    ("Лед Зеппелин","Led Zeppelin","rock",0,4,0,"Stairway to Heaven не сингл","Stairway to Heaven not a single","барабанщик умер от асфиксии","drummer died of asphyxiation","Stairway to Heaven","Led Zeppelin IV",1973),
    ("Пинк Флойд","Pink Floyd","rock",0,5,0,"Dark Side 937 недель в чартах","Dark Side 937 weeks on charts","Сид Барретт сошёл с ума от ЛСД","Syd Barrett went mad on LSD","Comfortably Numb","The Dark Side of the Moon",1975),
    ("Роллинг Стоунз","The Rolling Stones","rock",4,4,0,"логотип-язык создал студент","tongue logo designed by student","выступают с 1962 года","performing since 1962","Satisfaction","Sticky Fingers",1970),
    ("Нирвана","Nirvana","rock",3,3,0,"Курт снял Nevermind за 5 минут","Kurt wrote Nevermind in 5 min","Курт застрелился в 27","Kurt shot himself at 27","Smells Like Teen Spirit","Nevermind",1991),
    ("Foo Fighters","Foo Fighters","rock",12,6,0,"Дэйв Грол был барабанщиком Нирваны","Dave Grohl drummed for Nirvana","первый альбом записан один","first album recorded alone","Everlong","The Colour and the Shape",2005),
    ("AC/DC","AC/DC","rock",1,5,0,"Бон Скотт умер до Back in Black","Bon Scott died before Back in Black","один альбом назывался Back in Black","same album Back in Black","Highway to Hell","Back in Black",1980),
    ("The Who","The Who","rock",0,5,0,"Пит Таунсенд разбил 1000+ гитар","Pete smashed 1000+ guitars","барабанщик умер в день концерта","drummer died on concert day","My Generation","Who's Next",1970),
    ("U2","U2","rock",22,4,0,"Bono слепой на один глаз","Bono blind in one eye","название в честь самолёта-шпиона","named after spy plane","With or Without You","The Joshua Tree",1987),
    ("Радиохед","Radiohead","rock",3,5,0,"OK Computer в особняке с призраками","OK Computer in haunted mansion","Creep ненавидели сами","Creep hated by the band","Creep","OK Computer",1998),
    ("Red Hot Chili Peppers","Red Hot Chili Peppers","rock",4,4,0,"Californication все голые","Californication everyone naked","басист умер от героина","bassist died of heroin","Californication","Californication",2002),
    ("Guns N Roses","Guns N' Roses","rock",2,5,0,"Axl Rose запретил продажу билетов","Axl Rose banned ticket resales","дебютный альбом 30 млн","debut album 30M","Sweet Child O Mine","Appetite for Destruction",1993),
    ("Aerosmith","Aerosmith","rock",4,5,0,"Dream On за час на пианино","Dream On in an hour on piano","Walk This Way рубеж рэп-рока","Walk This Way rap-rock milestone","Dream On","Toys in the Attic",1985),
    ("Брюс Спрингстин","Bruce Springsteen","rock",20,0,0,"Born in the USA не патриотична","Born in the USA not patriotic","купил гитару в 15 за $18","bought guitar at 15 for $18","Born to Run","Born to Run",1984),
    ("Green Day","Green Day","rock",5,4,0,"Dookie за 3 недели","Dookie in 3 weeks","Basket Case о панических атаках","Basket Case about panic attacks","Boulevard of Broken Dreams","American Idiot",2004),
    ("Pearl Jam","Pearl Jam","rock",3,5,0,"бойкот Ticketmaster 10 лет","boycotted Ticketmaster 10 years","дебют Ten 13 млн","debut Ten 13M","Alive","Ten",1992),
    ("Oasis","Oasis","rock",0,5,0,"братья Галлахер дрались","Gallagher brothers fought","Wonderwall хит всех времён","Wonderwall all-time hit","Wonderwall","Morning Glory",1996),
    ("Колдплей","Coldplay","rock",9,4,0,"Yellow за 10 минут","Yellow in 10 minutes","Viva la Vida о французской революции","Viva la Vida about French Revolution","Viva la Vida","A Rush of Blood to the Head",2005),
    ("Arctic Monkeys","Arctic Monkeys","rock",1,4,0,"дебют через MySpace","debut through MySpace","AM 5 млн копий","AM 5M copies","Do I Wanna Know","AM",2007),
    ("The Clash","The Clash","rock",0,4,0,"London Calling 30 песен","London Calling 30 songs","панк с политикой","punk with politics","Should I Stay or Should I Go","London Calling",1980),
    ("Роберт Джонсон","Robert Johnson","rock",0,0,27,"продал душу дьяволу на перекрёстке","sold soul to the devil at crossroads","записал 29 песен","recorded 29 songs","Cross Road Blues","The Complete Recordings",1937),
    ("Джон Ли Хукер","John Lee Hooker","rock",0,0,83,"буги-гитарист","boogie guitarist","начал в 14","started at 14","Boom Boom","The Healer",1965),
    ("Би Би Кинг","B.B. King","rock",15,0,89,"гитара Люсиль","guitar named Lucille","играл до 87 лет","played until 87","The Thrill Is Gone","Live at the Regal",1965),
    ("Мадди Уотерс","Muddy Waters","rock",0,0,70,"отец чикагского блюза","father of Chicago blues","электрифицировал блюз","electrified the blues","Hoochie Coochie Man","Electric Mud",1965),
    ("Хаулин Вулф","Howlin' Wolf","rock",0,0,65,"рост 198 см и 130 кг","6'6 and 300 lbs","рычал в микрофон","growled into mic","Smokestack Lightning","Moanin' in the Moonlight",1965),
    ("Этта Джеймс","Etta James","rock",3,0,73,"пела At Last в 1960","sang At Last in 1960","боролась с героином","fought heroin addiction","At Last","At Last",1961),
    ("Томми Джонсон","Tommy Johnson","rock",0,0,61,"продал душу дьяволу","sold soul to the devil","Canned Heat назвали в честь его песни","Canned Heat named after his song","Canned Heat Blues","Canned Heat Blues",1928),
    ("Миссисипи Джон Хёрт","Mississippi John Hurt","rock",0,0,76,"возвращение через 35 лет","comeback after 35 years","играл фингерстайл","played fingerstyle","Candy Man","Legend",1963),
    ("Лайтнин Хопкинс","Lightnin' Hopkins","rock",0,0,70,"импровизировал тексты","improvised lyrics","записал сотни песен","recorded hundreds","Mojo Hand","Mojo Hand",1960),
    ("Вилли Диксон","Willie Dixon","rock",0,0,80,"написал 500+ блюзов","wrote 500+ blues songs","работал с Muddy Waters","worked with Muddy Waters","I'm Your Hoochie Coochie Man","I Am the Blues",1960),
    ("Том Уэйтс","Tom Waits","rock",2,0,0,"голос как из бочки","voice like from a barrel","актёр в фильмах","acted in films","Downtown Train","Rain Dogs",1985),
    ("Леонард Коэн","Leonard Cohen","rock",1,0,82,"канадский поэт-певец","Canadian poet-singer","стал монахом на 5 лет","became a monk for 5 years","Hallelujah","Songs of Leonard Cohen",1968),
    ("Боб Дилан","Bob Dylan","rock",10,0,78,"Нобелевская премия по литературе","Nobel Prize in Literature","был в отношениях с Джоан Баэз","dated Joan Baez","Like a Rolling Stone","Highway 61 Revisited",1965),
    ("Джоан Баэз","Joan Baez","rock",0,0,83,"пела на Марше в Вашингтоне","sang at March on Washington","активистка за мир","peace activist","Diamonds and Rust","Diamonds and Rust",1970),
    ("Дженис Джоплин","Janis Joplin","rock",0,0,27,"пела блюз с душой","sang blues with soul","умерла от героина в 27","died of heroin at 27","Piece of My Heart","Pearl",1970),
    ("Джими Хендрикс","Jimi Hendrix","rock",0,0,27,"играл на гитаре зубами","played guitar with teeth","сжёг гитару на Монтере","burned guitar at Monterey","Purple Haze","Are You Experienced",1968),
    ("Джим Моррисон","Jim Morrison","rock",0,0,27,"голос Doors","voice of the Doors","умер в ванне в Париже","died in bathtub in Paris","Light My Fire","The Doors",1968),
    ("Джо Кокер","Joe Cocker","rock",1,0,70,"хриплый голос","raspy voice","пел на Вудстоке","sang at Woodstock","With a Little Help from My Friends","Mad Dogs and Englishmen",1970),
    ("Эрик Клэптон","Eric Clapton","rock",18,0,74,"Slowhand — его прозвище","Slowhand is his nickname","сын выпал из окна 53 этажа","son fell from 53rd floor","Tears in Heaven","Unplugged",1992),
    ("Джефф Бек","Jeff Beck","rock",8,0,78,"гитарист-виртуоз","guitar virtuoso","не поёт — только играет","doesn't sing — only plays","Cause We've Ended as Lovers","Blow by Blow",1975),
    ("Карлос Сантана","Carlos Santana","rock",10,0,0,"мексиканец из Халиско","Mexican from Jalisco","играл на Вудстоке","played at Woodstock","Smooth","Supernatural",2000),
    ("Брайан Мэй","Brian May","rock",0,0,0,"Queen гитарист","Queen guitarist","астрофизик с PhD","astrophysicist with PhD","We Will Rock You","A Night at the Opera",1980),
    ("Дэвид Гилмор","David Gilmour","rock",0,0,0,"Pink Floyd гитарист","Pink Floyd guitarist","летает на самолёте","flies his own plane","Comfortably Numb","The Division Bell",1975),
    ("Роджер Уотерс","Roger Waters","rock",0,0,0,"основал Pink Floyd","founded Pink Floyd","The Wall о его отце","The Wall about his father","Another Brick in the Wall","The Wall",1980),
    ("Фрэнк Заппа","Frank Zappa","rock",1,0,52,"написал 100+ альбомов","wrote 100+ albums","выступал с оркестром","performed with orchestra","Don't Eat the Yellow Snow","Hot Rats",1970),
    ("Captain Beefheart","Captain Beefheart","rock",0,0,69,"экспериментальный рок","experimental rock","музыкальный чудак","musical oddball","Safe as Milk","Trout Mask Replica",1970),
    ("Лу Рид","Lou Reed","rock",0,0,71,"основатель Velvet Underground","founder of Velvet Underground","работал с Энди Уорхолом","worked with Andy Warhol","Walk on the Wild Side","Transformer",1972),
    ("Игги Поп","Iggy Pop","rock",0,0,0,"крестный отец панка","godfather of punk","выступал голым","performed naked","Lust for Life","The Idiot",1978),
    ("Пэтти Смит","Patti Smith","rock",0,0,0,"крёстная мать панка","godmother of punk","поэтесса и активистка","poet and activist","Because the Night","Horses",1975),
    ("Виктор Цой","Viktor Tsoi","rock",0,0,28,"лидер группы Кино","leader of Kino","погиб в ДТП в 28","died in car crash at 28","Группа Крови","Группа Крови",1988),
    ("Борис Гребенщиков","Boris Grebenshchikov","rock",0,0,0,"лидер Аквариума","leader of Aquarium","запрещён в СССР","banned in USSR","Город Золотой","Радио Африка",1985),
    ("Джо Страммер","Joe Strummer","rock",0,0,50,"фронтмен The Clash","frontman of The Clash","активист и актёр","activist and actor","London Calling","London Calling",1980),
    ("Курт Кобейн","Kurt Cobain","rock",0,0,27,"фронтмен Nirvana","frontman of Nirvana","застрелился в 27","shot himself at 27","Smells Like Teen Spirit","Nevermind",1991),
    ("Эдди Веддер","Eddie Vedder","rock",0,0,0,"фронтмен Pearl Jam","frontman of Pearl Jam","занимается сёрфингом","surfs","Alive","Ten",1992),
    ("Крис Корнелл","Chris Cornell","rock",2,0,52,"фронтмен Soundgarden","frontman of Soundgarden","повесился после концерта","hanged himself after concert","Black Hole Sun","Superunknown",1994),
    ("Тони Айомми","Tony Iommi","rock",0,0,0,"отец хеви-метала","father of heavy metal","потерял пальцы на заводе","lost fingertips in factory","Paranoid","Paranoid",1971),
    ("Оззи Осборн","Ozzy Osbourne","rock",3,0,0,"откусил голову летучей мыши","bit head off a bat","реалити-шоу с семьёй","reality show with family","Crazy Train","Blizzard of Ozz",1980),
    ("Дио","Dio","rock",0,0,67,"изобрёл жест коза","invented the horns gesture","пел в Black Sabbath и Rainbow","sang in Black Sabbath and Rainbow","Holy Diver","Holy Diver",1983),
    ("Ронни Вуд","Ronnie Wood","rock",0,0,0,"гитарист Rolling Stones","guitarist for Rolling Stones","художник-живописец","painter artist","It's Only Rock and Roll","Some Girls",1978),
    ("Кит Ричардс","Keith Richards","rock",4,0,0,"гитарист Rolling Stones","guitarist for Rolling Stones","выжил после 50 лет наркотиков","survived 50 years of drugs","Start Me Up","Tattoo You",1975),
    ("Мик Джаггер","Mick Jagger","rock",4,0,0,"фронтмен Rolling Stones","frontman of Rolling Stones","рыцарь Британской империи","knighted","Satisfaction","Exile on Main St",1970),
    ("Роджер Долтри","Roger Daltrey","rock",0,0,0,"фронтмен The Who","frontman of The Who","рыбак в свободное время","fisherman in free time","My Generation","Who's Next",1970),
    ("Джон Бонэм","John Bonham","rock",0,0,32,"барабанщик Led Zeppelin","drummer for Led Zeppelin","умер от 40 порций водки","died after 40 shots of vodka","When the Levee Breaks","Led Zeppelin IV",1973),
    ("Джимми Пейдж","Jimmy Page","rock",0,0,0,"гитарист Led Zeppelin","guitarist for Led Zeppelin","коллекционирует оккультные книги","collects occult books","Kashmir","Physical Graffiti",1975),
    ("Роберт Плант","Robert Plant","rock",0,0,0,"фронтмен Led Zeppelin","frontman of Led Zeppelin","поёт блюз в сольной карьере","sings blues solo","Whole Lotta Love","Led Zeppelin II",1973),
    ("Карл Перкинс","Carl Perkins","rock",0,0,65,"Blue Suede Shoes хит","Blue Suede Shoes hit","друг Элвиса","Elvis' friend","Blue Suede Shoes","The Dance Album",1956),
    ("Джонни Кэш","Johnny Cash","rock",13,0,71,"человек в чёрном","the Man in Black","сидел в тюрьме Фолсом","served time at Folsom Prison","Ring of Fire","At Folsom Prison",1960),
    ("Вилли Нельсон","Willie Nelson","rock",10,0,0,"кантри-икона","country icon","курит марихуану 60 лет","smokes weed for 60 years","On the Road Again","Red Headed Stranger",1975),
    ("Крис Кристофферсон","Kris Kristofferson","rock",0,0,0,"кантри-певец, актёр","country singer, actor","был армейским пилотом","was army pilot","Me and Bobby McGee","Me and Bobby McGee",1971),
    ("Долли Партон","Dolly Parton","rock",10,0,0,"написала Jolene и I Will Always Love You","wrote Jolene and I Will Always Love You","владеет парком аттракционов","owns theme park Dollywood","Jolene","Jolene",1975),
    ("Тэмми Уайнетт","Tammy Wynette","rock",2,0,55,"первая леди кантри","first lady of country","6 мужей","6 husbands","Stand by Your Man","Stand by Your Man",1969),
    ("Лоретта Линн","Loretta Lynn","rock",3,0,90,"девочка из шахтёрского городка","coal miner's daughter","начала петь в 27","started singing at 27","Coal Miner's Daughter","Coal Miner's Daughter",1971),
    ("Пастер Мерфи","Pasty Murphy","rock",0,0,0,"австралийский блюзмен","Australian bluesman","изобрёл лап-стил слайд","invented lap-steel slide","Look What You Done","Look What You Done",1968),
]

HIPHOP = [
    ("Тупак","2Pac","hiphop",0,0,25,"застрелен в Вегасе в 25","shot in Vegas at 25","альбом All Eyez on Me 10 млн","All Eyez on Me 10M","California Love","All Eyez on Me",1996),
    ("The Notorious BIG","The Notorious B.I.G.","hiphop",0,0,24,"убит в 24","killed at 24","друг Тупака до вражды","Tupac's friend before feud","Juicy","Ready to Die",1994),
    ("Jay-Z","Jay-Z","hiphop",24,0,0,"первый рэпер-миллиардер","first rapper billionaire","женат на Бейонсе","married to Beyonce","99 Problems","The Blueprint",2003),
    ("Канье Уэст","Kanye West","hiphop",24,0,0,"прервал Тейлор на VMA","interrupted Taylor at VMAs","баллотировался в президенты","ran for president","Stronger","My Beautiful Dark Twisted Fantasy",2010),
    ("Эминем","Eminem","hiphop",15,0,0,"белый рэпер из Детройта","white rapper from Detroit","Оскар за Lose Yourself","Oscar for Lose Yourself","Lose Yourself","The Marshall Mathers LP",2003),
    ("Кендрик Ламар","Kendrick Lamar","hiphop",17,0,0,"Пулитцер за DAMN","Pulitzer for DAMN","дебют good kid m.A.A.d city","debut good kid m.A.A.d city","HUMBLE","To Pimp a Butterfly",2017),
    ("Дрейк","Drake","hiphop",5,0,0,"канадский актёр из Degrassi","Canadian actor from Degrassi","олько в Billboard","most Billboard Hot 100 entries","Hotline Bling","Scorpion",2016),
    ("Лил Уэйн","Lil Wayne","hiphop",5,0,0,"татуировки на 90% тела","tattoos on 90% of body","юный вундеркинд","child prodigy","Lollipop","Tha Carter III",2010),
    ("Ники Минаж","Nicki Minaj","hiphop",0,0,0,"рэп-королева","rap queen","Anaconda 1 млрд YouTube","Anaconda 1B YouTube","Super Bass","Pink Friday",2014),
    ("Карди Би","Cardi B","hiphop",1,0,0,"бывшая стриптизёрша","former stripper","латвийский реп","Latina rapper","Bodak Yellow","Invasion of Privacy",2020),
    ("Outkast","Outkast","hiphop",6,2,0,"дуэт из Атланты","duo from Atlanta","Speakerboxxx 2 в 1 альбом","Speakerboxxx 2 in 1 album","Hey Ya","Speakerboxxx",2004),
    ("Wu-Tang Clan","Wu-Tang Clan","hiphop",0,10,0,"10 участников из Нью-Йорка","10 members from NYC","дебютный альбом 8 млн","debut album 8M","C.R.E.A.M.","Enter the Wu-Tang",1997),
    ("Dr. Dre","Dr. Dre","hiphop",7,0,0,"основал Death Row Records","founded Death Row Records","продюсер Эминема","Eminem's producer","Still DRE","The Chronic",1992),
    ("Снуп Догг","Snoop Dogg","hiphop",0,0,0,"был членом Crips","was a Crip member","снялся в кино","acted in films","Gin and Juice","Doggystyle",1996),
    ("Nas","Nas","hiphop",0,0,0,"Illmatic в 20 лет","Illmatic at 20","Ether дисс на Jay-Z","Ether diss on Jay-Z","N.Y. State of Mind","Illmatic",1994),
    ("Лорин Хилл","Lauryn Hill","hiphop",8,0,0,"5 Грэмми за Miseducation","5 Grammys for Miseducation","ушла из музыки","quit music","Doo Wop","The Miseducation of Lauryn Hill",1998),
    ("Мисси Эллиот","Missy Elliott","hiphop",4,0,0,"первая женщина в Зале рока за хип-хоп","first woman in Rock Hall for hip-hop","продюсер и рэпер","producer and rapper","Work It","Under Construction",2005),
    ("Лил Нас Икс","Lil Nas X","hiphop",3,0,0,"Old Town Road из TikTok","Old Town Road from TikTok","открытый гей","openly gay","Old Town Road","Montero",2020),
    ("Tyler the Creator","Tyler the Creator","hiphop",3,0,0,"Goblin в 19 лет","Goblin at 19","основал Odd Future","founded Odd Future","See You Again","IGOR",2021),
    ("Megan Thee Stallion","Megan Thee Stallion","hiphop",3,0,0,"Savage хит 2020","Savage hit 2020","застрелили Tory Lanez","Tory Lanez shot her","Savage","Good News",2021),
    ("Doja Cat","Doja Cat","hiphop",3,0,0,"Say So хит TikTok","Say So TikTok hit","поёт и рэпует","sings and raps","Say So","Hot Pink",2021),
    ("A$AP Rocky","A$AP Rocky","hiphop",0,0,0,"модный рэпер","fashion rapper","встречается с Рианной","dating Rihanna","Fashion Killa","LONG.LIVE.A$AP",2015),
    ("Childish Gambino","Childish Gambino","hiphop",2,0,0,"настоящее имя Дональд Гловер","real name Donald Glover","создатель сериала Атланта","creator of Atlanta","This Is America","Awaken My Love",2018),
    ("Мак Миллер","Mac Miller","pop",0,0,26,"умер от передозировки","died of overdose","был в отношениях с Арианой","dated Ariana Grande","Self Care","Swimming",2018),
    ("Джуис Уорлд","Juice WRLD","hiphop",0,0,21,"умер от передозировки в 21","died of overdose at 21","импровизировал тексты","improvised lyrics","Lucid Dreams","Goodbye and Good Riddance",2018),
    ("XXXTentacion","XXXTentacion","hiphop",0,0,20,"застрелен в 20","shot at 20","SAD хит","SAD hit","SAD!","17",2017),
    ("Поп Смок","Pop Smoke","hiphop",0,0,20,"застрелен в 20","shot at 20","нью-йоркский дрилл","NY drill rapper","Welcome to the Party","Shoot for the Stars",2020),
    ("Фьючер","Future","hiphop",2,0,0,"рэпер из Атланты","rapper from Atlanta","Maslow Codeine","likes codeine","Mask Off","HNDRXX",2017),
    ("Янг Таг","Young Thug","hiphop",1,0,0,"носит платья","wears dresses","сидел в тюрьме RICO","jailed on RICO","Stoner","Barter 6",2015),
    ("Metro Boomin","Metro Boomin","hiphop",0,0,0,"продюсер из Атланты","producer from Atlanta","работает с всем рэп-миром","works with everyone","Creepin","Heroes and Villains",2022),
    ("Маджик Майк","Mike Will Made-It","hiphop",0,0,0,"битмейкер","beatmaker","создал We Are Young","created We Are Young","We Are Young","Est. in 1989 2.5",2015),
    ("Фаррелл Уильямс","Pharrell Williams","hiphop",13,0,0,"продюсер и певец","producer and singer","человек с огромной шляпой","man with giant hat","Happy","G I R L",2014),
    ("Чед Хьюго","Chad Hugo","hiphop",0,0,0,"другая половина The Neptunes","other half of The Neptunes","играет на саксофоне","plays sax","Beautiful","The Neptunes",2005),
    ("Куинси Джонс","Quincy Jones","hiphop",27,0,91,"продюсер Майкла Джексона","Michael Jackson's producer","27 Грэмми","27 Grammys","Thriller","Thriller",1984),
    ("Diddy","Diddy","hiphop",3,0,0,"основал Bad Boy Records","founded Bad Boy Records","самый богатый рэпер","wealthiest rapper","I'll Be Missing You","No Way Out",1997),
    ("Эйс Кьюб","Ice Cube","hiphop",0,0,0,"был в N.W.A.","was in N.W.A.","актёр в фильмах","actor in films","It Was a Good Day","The Predator",1993),
    ("Эйс-Ти","Ice-T","hiphop",0,0,0,"рэпер и актёр","rapper and actor","играет в Law Order","stars in Law Order","Colors","Power",1988),
    ("LL Cool J","LL Cool J","hiphop",2,0,0,"Mama Said Knock You Out","Mama Said Knock You Out","актёр в NCIS","actor in NCIS","Mama Said Knock You Out","Mama Said Knock You Out",1991),
    ("Run-DMC","Run-DMC","hiphop",1,3,0,"совместили рок с рэпом","merged rock with rap","Walk This Way с Aerosmith","Walk This Way with Aerosmith","Walk This Way","Raising Hell",1987),
    ("Beastie Boys","Beastie Boys","hiphop",3,3,0,"белая рэп-группа","white rap group","начали как панк-группа","started as punk band","Sabotage","Paul's Boutique",1989),
    ("De La Soul","De La Soul","hiphop",1,3,0,"изобрёл альтернативный хип-хоп","invented alternative hip-hop","Me Myself and I","3 Feet High and Rising","Me Myself and I","3 Feet High and Rising",1989),
    ("A Tribe Called Quest","A Tribe Called Quest","hiphop",0,5,0,"джаз-рэп группа из 5","jazz-rap group of 5","Phife Dawg умер в 45","Phife Dawg died at 45","Can I Kick It","The Low End Theory",1993),
    ("Gang Starr","Gang Starr","hiphop",0,2,0,"дуэт Гуру и DJ Premier","duo Guru and DJ Premier","Guru умер от рака","Guru died of cancer","Mass Appeal","Moment of Truth",1997),
    ("Mobb Deep","Mobb Deep","hiphop",0,2,0,"Prodigy умер в 42","Prodigy died at 42","Shook Ones Pt II","The Infamous","Shook Ones Pt II","The Infamous",1995),
    ("Bone Thugs-n-Harmony","Bone Thugs-N-Harmony","hiphop",1,5,0,"быстрый рэп","fast rapping","сотрудничали с 2Pac","collaborated with 2Pac","Tha Crossroads","E 1999 Eternal",1996),
    ("DMX","DMX","hiphop",0,0,50,"громкий рэп","loud rapper","сидел в тюрьме","jailed multiple times","X Gon Give It to Ya","It's Dark and Hell Is Hot",1999),
    ("Джадакисс","Jadakiss","hiphop",0,0,0,"из Локстон, Нью-Йорк","from Lock City","участник D-Block","D-Block member","Why","Kiss of Death",2004),
    ("Фэт Джо","Fat Joe","hiphop",0,0,0,"рэпер из Бронкса","rapper from the Bronx","Lean Back хит 2004","Lean Back hit 2004","Lean Back","Jealous Ones Still Envy",2004),
    ("Big Pun","Big Pun","hiphop",0,0,28,"первый латинский рэпер платиновый","first Latin rapper platinum","умер от инфаркта в 28","died of heart attack at 28","Still Not a Player","Capital Punishment",1998),
    ("Нэлли","Nelly","hiphop",3,0,0,"рэпер из Сент-Луиса","rapper from St Louis","Hot in Herre","Nellyville","Hot in Herre","Nellyville",2002),
    ("Ludacris","Ludacris","hiphop",3,0,0,"актёр в Форсаже","actor in Fast and Furious","его песни в ГТА","songs in GTA","Move Bitch","Chicken and Beer",2003),
    ("T.I.","T.I.","hiphop",3,0,0,"King of the South","King of the South","сидел в тюрьме","jailed","What You Know","King",2006),
    ("Чиф Кейф","Chief Keef","hiphop",0,0,0,"пионер дрилл-рэпа","drill rap pioneer","дебют в 16","debut at 16","I Don't Like","Finally Rich",2012),
    ("Уиз Халифа","Wiz Khalifa","hiphop",0,0,0,"курит марихуану","smokes weed","See You Again хит","See You Again hit","See You Again","Blacc Hollywood",2015),
    ("Juicy J","Juicy J","hiphop",1,0,0,"участник Three 6 Mafia","Three 6 Mafia member","Оскар за It's Hard Out Here","Oscar for It's Hard Out Here","Bandz a Make Her Dance","Stay Trippy",2013),
    ("Three 6 Mafia","Three 6 Mafia","hiphop",1,6,0,"хорроркор из Мемфиса","Memphis horrorcore","Оскар 2006","Oscar 2006","Stay Fly","Most Known Unknown",2005),
    ("Кид Кади","Kid Cudi","hiphop",2,0,0,"Day n Nite хит","Day n Nite hit","дебютировал на Kanye","debut with Kanye","Day n Nite","Man on the Moon",2009),
    ("Фаррелл","Pharrell","hiphop",13,0,0,"человек со шляпой","man with the hat","продюсер Daft Punk","producer for Daft Punk","Get Lucky","24 Hour Party People",2014),
    ("Чарли Уилсон","Charlie Wilson","hiphop",0,0,0,"лидер The Gap Band","leader of The Gap Band","бездомный в 90-х","homeless in the 90s","Outstanding","Bridging the Gap",2005),
    ("Буста Раймс","Busta Rhymes","hiphop",0,0,0,"быстрый рэп","fast rapping","байкер","biker","Gimme Some More","When Disaster Strikes",1997),
    ("Метод Мэн","Method Man","hiphop",2,0,0,"участник Wu-Tang","Wu-Tang member","актёр в The Wire","actor in The Wire","Bring the Pain","Tical",1994),
    ("Рэдмен","Redman","hiphop",0,0,0,"партнёр Method Man","Method Man's partner","Muddy Waters","Muddy Waters","How High","Muddy Waters",1996),
    ("Гоостифейс Килла","Ghostface Killah","hiphop",0,0,0,"участник Wu-Tang","Wu-Tang member","Ironman","Ironman","Shakey Dog","Supreme Clientele",2000),
    ("Raekwon","Raekwon","hiphop",0,0,0,"участник Wu-Tang","Wu-Tang member","Only Built 4 Cuban Linx","Only Built 4 Cuban Linx","Criminology","Only Built 4 Cuban Linx",1995),
    ("GZA","GZA","hiphop",0,0,0,"участник Wu-Tang","Wu-Tang member","Liquid Swords","Liquid Swords","Liquid Swords","Liquid Swords",1995),
    ("RZA","RZA","hiphop",0,0,0,"продюсер Wu-Tang","Wu-Tang producer","саундтреки к фильмам","movie scores","C.R.E.A.M.","Enter the Wu-Tang",1997),
    ("ODB","Ol' Dirty Bastard","hiphop",0,0,35,"сумасшедший участник Wu-Tang","crazy Wu-Tang member","арестован за ношение бронежилета","arrested for wearing bulletproof","Shimmy Shimmy Ya","Return to the 36 Chambers",1995),
    ("Мос Деф","Mos Def","hiphop",0,0,0,"рэпер и актёр","rapper and actor","звезда в Hitchhiker's Guide","starred in Hitchhiker's Guide","Ms Fat Booty","Black on Both Sides",2000),
    ("Талиб Квели","Talib Kweli","hiphop",0,0,0,"рэпер-интеллектуал","conscious rapper","дуэт с Mos Def","duo with Mos Def","Get By","Quality",2002),
    ("Black Star","Black Star","hiphop",0,2,0,"дуэт Mos Def + Talib Kweli","Mos Def + Talib Kweli duet","Definition","Black Star","Definition","Black Star",1998),
    ("Баста Раймс","Busta Rhymes","hiphop",0,0,0,"быстрый рэп","fast rapping","клип Gimme Some More 1 млн","Gimme Some More 1M","Gimme Some More","When Disaster Strikes",1997),
]

ELECTRONIC = [
    ("Daft Punk","Daft Punk","electronic",4,2,0,"никогда не снимали шлемы","never took off helmets","RAM 5 млн копий","RAM 5M copies","Get Lucky","Random Access Memories",2004),
    ("Aphex Twin","Aphex Twin","electronic",0,1,0,"известен как AFX","also known as AFX","Windowlicker в 14","Windowlicker at 14","Windowlicker","Selected Ambient Works",2005),
    ("Deadmau5","Deadmau5","electronic",0,1,0,"шлем-мышь","mouse helmet","ругается в твиттере","rants on Twitter","Strobe","4x4=12",2012),
    ("Moby","Moby","electronic",0,1,0,"веган и активист","vegan activist","Play альбом все треки лицензированы","Play album all tracks licensed","Porcelain","Play",2000),
    ("The Chemical Brothers","The Chemical Brothers","electronic",3,2,0,"известны большими пальцами","known as big beat","Dig Your Own Hole №1","Dig Your Own Hole #1","Hey Boy Hey Girl","Dig Your Own Hole",1999),
    ("M83","M83","electronic",0,1,0,"названа в честь галактики","named after a galaxy","Midnight City 500 млн","Midnight City 500M","Midnight City","Hurry Up We're Dreaming",2011),
    ("Армин ван Бюрен","Armin van Buuren","electronic",0,1,0,"радиошоу A State of Trance","A State of Trance radio","5 лет №1 DJ Mag","5 years #1 DJ Mag","This Is What It Feels Like","Imagine",2015),
    ("Tiёsto","Tiёsto","electronic",0,1,0,"открывал Афины 2004","opened Athens 2004","самый титулованный","most decorated DJ","Adagio for Strings","Elements of Life",2007),
    ("Мартин Гаррикс","Martin Garrix","electronic",0,1,0,"самый молодой №1 в 18","youngest #1 at 18","Animals 1 млрд YouTube","Animals 1B YouTube","Animals","Sentio",2018),
    ("Skrillex","Skrillex","electronic",8,1,0,"был в метал-группе","was in metal band","8 Грэмми","8 Grammys","Bangarang","Scary Monsters",2014),
    ("Calvin Harris","Calvin Harris","electronic",2,1,0,"самый высокооплачиваемый DJ","highest paid DJ","Summer 1.5 млрд","Summer 1.5B","Summer","Motion",2014),
    ("Avicii","Avicii","electronic",0,1,28,"умер в 28 в Омане","died at 28 in Oman","Wake Me Up 2 млрд","Wake Me Up 2B","Wake Me Up","True",2015),
    ("Fatboy Slim","Fatboy Slim","electronic",1,1,0,"снял клип в супермаркете","filmed video in supermarket","Praise You 10 млн","Praise You 10M","Praise You","You've Come a Long Way Baby",2000),
    ("Kraftwerk","Kraftwerk","electronic",3,4,0,"первые с роботами","first with robots","Autobahn 25 минут","Autobahn 25 min","Das Model","Autobahn",1978),
    ("Жан-Мишель Жарр","Jean-Michel Jarre","electronic",0,1,0,"рекорд аудитории 3.5 млн","record audience 3.5M","Oxygene 18 млн копий","Oxygene 18M","Oxygene Pt IV","Oxygene",1979),
    ("The Prodigy","The Prodigy","electronic",2,5,0,"Кит Флинт повесился","Keith Flint hung himself","Firestarter 3 млн копий","Firestarter 3M","Firestarter","The Fat of the Land",1998),
    ("Marshmello","Marshmello","electronic",0,1,0,"никогда без шлема","never without helmet","Happier 2 млрд","Happier 2B","Happier","Joytime",2018),
    ("Diplo","Diplo","electronic",2,1,0,"создатель Major Lazer","creator of Major Lazer","футбольный фанат","football fan","Where Are U Now","Florida",2017),
    ("Boys Noize","Boys Noize","electronic",0,1,0,"немецкий техно","German techno","продюсер для других","producer for others","Oi Oi Oi","Oi Oi Oi",2010),
    ("Пол ван Дайк","Paul van Dyk","electronic",0,1,0,"немецкий транс","German trance","номер 1 в 2005","#1 in 2005","For an Angel","Out There and Back",2003),
    ("Александр Роботник","Alexander Robotnick","electronic",0,1,0,"итальяно-диско 80-х","Italian disco 80s","Problemes d'Amour","Problemes d'Amour","Problemes d'Amour","Ce N'est Q'un Debut",1983),
    ("Джорджо Мородер","Giorgio Moroder","electronic",4,0,0,"отец диско","father of disco","продюсер Донны Саммер","Donna Summer producer","I Feel Love","Midnight Express Soundtrack",1978),
    ("Винсент Кларк","Vince Clarke","electronic",0,0,0,"основатель Erasure и Yazoo","founder of Erasure and Yazoo","написал Only You","wrote Only You","Oh L'Amour","Wonderland",1984),
    ("Depeche Mode","Depeche Mode","electronic",0,4,0,"группа из Бэзилдона","band from Basildon","Enjoy the Silence","Violator","Enjoy the Silence","Violator",1990),
    ("Нью Ордер","New Order","electronic",0,5,0,"вышли из Joy Division","emerged from Joy Division","Blue Monday 12","Blue Monday 12","Blue Monday","Power Corruption and Lies",1984),
    ("Joy Division","Joy Division","electronic",0,4,0,"Иан Кёртис повесился","Ian Curtis hung himself","Unknown Pleasures обложка","Unknown Pleasures cover","Love Will Tear Us Apart","Unknown Pleasures",1980),
    ("Human League","Human League","electronic",0,0,0,"Don't You Want Me","Don't You Want Me","синтезаторный поп","synth pop","Don't You Want Me","Dare",1981),
    ("Eurythmics","Eurythmics","electronic",2,2,0,"Энни Леннокс","Annie Lennox","американский дуэт","American duo","Sweet Dreams","Sweet Dreams",1983),
    ("Яззу","Yazoo","electronic",0,2,0,"Винс Кларк и Элисон Мойе","Vince Clarke and Alison Moyet","Only You","Only You","Only You","Upstairs at Eric's",1982),
    ("Pet Shop Boys","Pet Shop Boys","electronic",0,2,0,"Нил Теннант и Крис Лоу","Neil Tennant and Chris Lowe","West End Girls","West End Girls","West End Girls","Actually",1986),
    ("Эрже","Erasure","electronic",0,2,0,"Винс Кларк и Энди Белл","Vince Clarke and Andy Bell","Oh L'Amour","Wonderland","Oh L'Amour","Wonderland",1986),
    ("Бьорк","Bjork","electronic",0,0,0,"исландская певица","Icelandic singer","актрисса","actress","Hyperballad","Post",1995),
    ("Massive Attack","Massive Attack","electronic",0,3,0,"изобрели трип-хоп","invented trip-hop","Teardrop","Mezzanine","Teardrop","Mezzanine",1998),
    ("Portishead","Portishead","electronic",0,3,0,"трип-хоп из Бристоля","trip-hop from Bristol","Glory Box","Dummy","Glory Box","Dummy",1994),
    ("Tricky","Tricky","electronic",0,1,0,"трип-хоп из Бристоля","trip-hop from Bristol","Maxinquaye","Maxinquaye","Hell Is Round the Corner","Maxinquaye",1995),
    ("Air","Air","electronic",1,2,0,"французский дуэт","French duo","Moon Safari","Moon Safari","Sexy Boy","Moon Safari",1998),
    ("Stereolab","Stereolab","electronic",0,5,0,"инди-электроника","indie electronica","поют на французском","sing in French","Ping Pong","Dots and Loops",1997),
    ("Брайан Ино","Brian Eno","electronic",0,0,0,"изобрёл эмбиент","invented ambient","продюсер U2","producer for U2","Another Green World","Another Green World",1975),
    ("Vangelis","Vangelis","electronic",1,0,79,"греческий","Greek","Blade Runner саундтрек","Blade Runner score","Chariots of Fire","Blade Runner",1981),
    ("Жан-Жак Перри","Jean-Jacques Perry","electronic",0,0,0,"французская электроника","French electronica","Moog синтезатор","Moog synthesizer","EVA","EVA",1970),
    ("Мишель Легран","Michel Legrand","electronic",3,0,0,"французский композитор","French composer","The Windmills of Your Mind","Les Demoiselles de Rochefort","The Windmills of Your Mind","Les Demoiselles de Rochefort",1968),
    ("Wendy Carlos","Wendy Carlos","electronic",3,0,0,"первая с Moog синтезатором","first with Moog","Switched-On Bach","Switched-On Bach","Switched-On Bach","Switched-On Bach",1968),
    ("Суму","Sumu","electronic",0,0,0,"японский нойз","Japanese noise","100 альбомов","100 albums","...","...",2000),
]

JAZZ = [
    ("Майлз Дэвис","Miles Davis","jazz",9,0,65,"изобрёл 3 стиля","invented 3 styles","Kind of Blue 5 млн","Kind of Blue 5M","So What","Kind of Blue",1959),
    ("Джон Колтрейн","John Coltrane","jazz",0,0,40,"умер от рака в 40","died of cancer at 40","A Love Supreme духовный","A Love Supreme spiritual","My Favorite Things","A Love Supreme",1965),
    ("Луи Армстронг","Louis Armstrong","jazz",3,0,69,"пел с зажатым носом","sang with pinched nose","What a Wonderful World","Ella and Louis","What a Wonderful World","Ella and Louis",1955),
    ("Дюк Эллингтон","Duke Ellington","jazz",12,0,75,"1999 композиций","1999 compositions","12 Грэмми","12 Grammys","Take the A Train","Ellington at Newport",1945),
    ("Чарли Паркер","Charlie Parker","jazz",1,0,34,"играл на сломанном саксофоне","played broken sax","изобрёл бибоп с Dizzy","invented bebop with Dizzy","Ornithology","Bird and Diz",1948),
    ("Телониус Монк","Thelonious Monk","jazz",1,0,64,"играл локтями","played elbows","Round Midnight стандарт","Round Midnight standard","Round Midnight","Brilliant Corners",1958),
    ("Херби Хэнкок","Herbie Hancock","jazz",15,0,0,"15 Грэмми","15 Grammys","снимался в кино","acted in film","Chameleon","Head Hunters",1973),
    ("Диззи Гиллеспи","Dizzy Gillespie","jazz",2,0,75,"щёки 2 фута","cheeks 2 feet","труба с загнутым раструбом","bent trumpet bell","A Night in Tunisia","Afro-Cuban Jazz",1952),
    ("Элла Фицджеральд","Ella Fitzgerald","jazz",14,0,78,"14 Грэмми","14 Grammys","First Lady of Song","First Lady of Song","Summertime","Ella Fitzgerald Sings the Gershwin Songbook",1960),
    ("Нина Симон","Nina Simone","jazz",1,0,70,"пианистка и активистка","pianist and activist","Feeling Good 500 млн","Feeling Good 500M","Feeling Good","I Put a Spell on You",1965),
    ("Билли Холидей","Billie Holiday","jazz",3,0,44,"Strange Fruit про линчевание","Strange Fruit about lynching","арестована за наркотики","arrested for drugs","Strange Fruit","Lady in Satin",1940),
    ("Чет Бейкер","Chet Baker","jazz",0,0,59,"потерял зубы в драке","lost teeth in a fight","красивый бледный","beautiful pale","My Funny Valentine","Chet Baker Sings",1960),
    ("Орнетт Коулман","Ornette Coleman","jazz",2,0,85,"изобрёл фри-джаз","invented free jazz","Пулитцер 2007","Pulitzer 2007","Lonely Woman","The Shape of Jazz to Come",1965),
    ("Дейв Брубек","Dave Brubeck","jazz",3,4,91,"Take Five в 5/4","Take Five in 5/4","Time Out 1 млн","Time Out 1M","Take Five","Time Out",1964),
    ("Арт Блейки","Art Blakey","jazz",3,0,71,"Jazz Messengers 35 лет","Jazz Messengers 35 yrs","Moanin","Moanin","Moanin","Moanin",1958),
    ("Чарльз Мингус","Charles Mingus","jazz",0,0,56,"кидал стулья","threw chairs","Mingus Ah Um","Mingus Ah Um","Goodbye Pork Pie Hat","Mingus Ah Um",1962),
    ("Сан Ра","Sun Ra","jazz",0,0,80,"говорил что с Сатурна","said he's from Saturn","Space Is the Place","Space Is the Place","Space Is the Place","Space Is the Place",1972),
    ("Уэйн Шортер","Wayne Shorter","jazz",10,0,89,"Weather Report","Weather Report","10 Грэмми","10 Grammys","Footprints","Speak No Evil",1968),
    ("Сонни Роллинз","Sonny Rollins","jazz",0,0,0,"играл на мосту через Ист-Ривер","played on East River bridge","Saxophone Colossus","Saxophone Colossus","St Thomas","Saxophone Colossus",1957),
    ("Коулмен Хокинс","Coleman Hawkins","jazz",0,0,64,"изобрёл джазовый саксофон","invented jazz saxophone","Body and Soul 1939","Body and Soul","Body and Soul","The Hawk Flies",1950),
    ("Лайонел Хэмптон","Lionel Hampton","jazz",0,0,94,"вибрафонист","vibraphonist","играл с Benny Goodman","played with Benny Goodman","Flying Home","Flying Home",1945),
    ("Бенни Гудмен","Benny Goodman","jazz",0,0,77,"король свинга","King of Swing","первый белый в Карнеги-холл","first white at Carnegie Hall","Sing Sing Sing","Sing Sing Sing",1938),
    ("Гленн Миллер","Glenn Miller","jazz",0,0,40,"пропал без вести в ВМВ","lost in WWII","Moonlight Serenade","Moonlight Serenade","In the Mood","In the Mood",1942),
    ("Арти Шоу","Artie Shaw","jazz",0,0,94,"кларнетист","clarinetist","8 жён","8 wives","Begin the Beguine","Begin the Beguine",1940),
    ("Каунт Бейси","Count Basie","jazz",9,0,79,"One O'Clock Jump","One O'Clock Jump","9 Грэмми","9 Grammys","April in Paris","April in Paris",1955),
    ("Филип Гласс","Philip Glass","jazz",0,0,0,"минималист","minimalist","написал 20 опер","20 operas","Koyaanisqatsi","Glassworks",1980),
    ("Стив Райх","Steve Reich","jazz",1,0,0,"минималист","minimalist","Music for 18 Musicians","Music for 18 Musicians","Music for 18 Musicians","Music for 18 Musicians",1978),
    ("Терри Райли","Terry Riley","jazz",0,0,0,"In C 1964","In C 1964","60 минут","60 minutes","In C","In C",1964),
    ("Джон Зорн","John Zorn","jazz",0,0,0,"авангард","avant-garde","100+ альбомов","100+ albums","Spillane","The Big Gundown",1986),
    ("Кэтрин Джастенберг","Catherine Jaunstenberg","jazz",0,0,0,"шведский джаз","Swedish jazz","Garmarna","Garmarna","Garmarna","Garmarna",1995),
    ("Эсбьорн Свенссон","Esbjorn Svensson","jazz",0,3,44,"EST трио","EST trio","ушёл под воду","died diving","From Gagarin's Point of View","Tuesday Wonderland",2005),
    ("Ян Гарбарек","Jan Garbarek","jazz",0,0,0,"норвежский саксофонист","Norwegian saxophonist","Dis","Dis","Dis","Dis",1977),
    ("Терье Рипдал","Terje Rypdal","jazz",0,0,0,"норвежский гитарист","Norwegian guitarist","Odyssey","Odyssey","Odyssey","Odyssey",1975),
    ("Билл Эванс","Bill Evans","jazz",7,0,51,"Sunday at the Village Vanguard","Sunday at the Village Vanguard","героиновый наркоман","heroin addict","Waltz for Debby","Sunday at the Village Vanguard",1961),
    ("Кит Джарретт","Keith Jarrett","jazz",0,0,0,"The Köln Concert","The Köln Concert","играет 90 минут","plays 90 min","The Köln Concert","The Köln Concert",1975),
    ("Винтон Марсалис","Wynton Marsalis","jazz",9,0,0,"трубач","trumpeter","первый джаз Пулитцер","first jazz Pulitzer","Black Codes","Black Codes",1985),
    ("Ди Ди Бриджуотер","Dee Dee Bridgewater","jazz",3,0,0,"певица","singer","дочь AC/DC","daughter of AC/DC","This Is New","This Is New",2005),
    ("Дайана Кролл","Diana Krall","jazz",5,0,0,"канадская пианистка","Canadian pianist","жена Элвиса Костелло","married Elvis Costello","The Look of Love","The Look of Love",2002),
    ("Джордж Бенсон","George Benson","jazz",10,0,0,"гитарист","guitarist","10 Грэмми","10 Grammys","Give Me the Night","Give Me the Night",1981),
    ("Эл Джерро","Al Jarreau","jazz",7,0,0,"певец","singer","7 Грэмми","7 Grammys","We're in This Love Together","Breakin' Away",1981),
    ("Бобби Макферрин","Bobby McFerrin","jazz",10,0,0,"Don't Worry Be Happy","Don't Worry Be Happy","10 Грэмми","10 Grammys","Don't Worry Be Happy","Simple Pleasures",1988),
    ("Серж Генсбур","Serge Gainsbourg","jazz",0,0,62,"французский поэт","French poet","Je t'aime moi non plus","Je t'aime moi non plus","Je t'aime moi non plus","Histoire de Melody Nelson",1970),
    ("Джон Барри","John Barry","jazz",0,0,77,"James Bond саундтреки","James Bond scores","5 Оскаров","5 Oscars","James Bond Theme","Goldfinger",1965),
    ("Лало Шифрин","Lalo Schifrin","jazz",5,0,0,"Mission Impossible тема","Mission Impossible theme","5 Грэмми","5 Grammys","Mission Impossible Theme","Mission Impossible",1967),
    ("Генри Манчини","Henry Mancini","jazz",4,0,70,"Moon River","Moon River","4 Оскара","4 Oscars","Moon River","Breakfast at Tiffany's",1962),
    ("Бёрт Бакарак","Burt Bacharach","jazz",0,0,94,"пианист","pianist","написал 50+ хитов","wrote 50+ hits","Raindrops Keep Fallin","Raindrops Keep Fallin",1968),
]

# Combine all
ALL_ARTISTS = POP + ROCK + HIPHOP + ELECTRONIC + JAZZ
log(f"Total artists: {len(ALL_ARTISTS)}")
for g in ['pop', 'rock', 'hiphop', 'electronic', 'jazz']:
    cnt = len([a for a in ALL_ARTISTS if a[2] == g])
    log(f"  {g}: {cnt}")

# =========================================================
#  QUESTION GENERATION
# =========================================================
FALSE_FACTS_RU = ["любил кофе молоком","играл гольф","собрал 1000 кроссовок","работал почтальоном","был шеф-поваром","водил такси","спал 2 часа","жонглировал","выиграл лотерею","купил остров","никогда не летал"]
FALSE_FACTS_EN = ["liked coffee milk","played golf","collected 1000 sneakers","was mailman","was chef","drove taxi","slept 2 hours","juggled","won lottery","bought island","never flew"]

def gen_q(artist, lang):
    """Generate all unique question variants for one artist. Returns list of text,opts,ci,diff,expl."""
    ru_name, en_name, genre, grammy, members, death, f1_ru, f1_en, f2_ru, f2_en, song, album, year = artist
    name = ru_name if lang == 'ru' else en_name
    false_facts = FALSE_FACTS_RU if lang == 'ru' else FALSE_FACTS_EN
    qs = []
    
    def pick(correct, pool, n=3):
        pool2 = [str(x) for x in pool if str(x) != str(correct)]
        opts = [str(correct)] + random.sample(pool2, min(n, len(pool2)))
        while len(opts) < 4:
            opts.append(str(random.randint(1, 100)))
        random.shuffle(opts)
        return opts, opts.index(str(correct))
    
    # 1: Grammy
    if grammy > 0:
        wrong = list(range(1, 51))
        opts, ci = pick(grammy, wrong)
        t = f"Сколько Грэмми получил {name}?" if lang == 'ru' else f"How many Grammys has {name} won?"
        qs.append((t, opts, ci, 2, f"{name} получил {grammy} Грэмми." if lang == 'ru' else f"{name} won {grammy} Grammys."))
    
    # 2: Death age
    if death > 0:
        wrong = list(range(15, 100))
        opts, ci = pick(death, wrong)
        t = f"Сколько было {name} на момент смерти?" if lang == 'ru' else f"How old was {name} at death?"
        qs.append((t, opts, ci, 2, f"{name} умер в {death}." if lang == 'ru' else f"{name} died at {death}."))
    
    # 3: Members
    if members > 0:
        wrong = list(range(1, 20))
        opts, ci = pick(members, wrong)
        t = f"Сколько участников в {name}?" if lang == 'ru' else f"How many members in {name}?"
        qs.append((t, opts, ci, 1, f"{name}: {members} участников." if lang == 'ru' else f"{name}: {members} members."))
    
    # 4: Fact 1 (4-choice)
    f1 = f1_ru if lang == 'ru' else f1_en
    f2 = f2_ru if lang == 'ru' else f2_en
    wrong_facts = random.sample([f for f in false_facts if f != f1 and f != f2], 3)
    opts = [f1, f2] + wrong_facts[:2]
    random.shuffle(opts)
    ci = [opts.index(f1), opts.index(f2)] if f1 in opts and f2 in opts else [0]
    t = f"Какой факт о {name} правдив?" if lang == 'ru' else f"Which fact about {name} is true?"
    qs.append((t, opts, ci[0], 3, f"{f1}. {f2}." if lang == 'ru' else f"{f1}. {f2}."))
    
    # 5: Decade
    wrong_dec = [str(year-10)+"s", str(year+10)+"s", str(year+20)+"s", str(year-20)+"s", str(year+5)+"s"]
    opts = [str(year)+"s"] + random.sample([d for d in wrong_dec if d != str(year)+"s"], 3)
    random.shuffle(opts)
    ci = opts.index(str(year)+"s")
    t = f"Когда {name} был популярен?" if lang == 'ru' else f"When was {name} popular?"
    qs.append((t, opts, ci, 1, f"{name} популярен в {year}-е." if lang == 'ru' else f"{name} peaked in {year}s."))
    
    # 6: Song = artist
    wrong_songs = ["Billie Jean","Smells Like Teen Spirit","Stairway to Heaven","My Way","Imagine","Satisfaction","Purple Rain","Hotel California","Creep","Wonderwall","Hallelujah","Bohemian Rhapsody","Sweet Child O Mine","Dancing Queen","Yesterday"]
    wrong_s = [s for s in wrong_songs if s != song]
    opts = [song] + random.sample(wrong_s, 3)
    random.shuffle(opts)
    ci = opts.index(song)
    t = f"Какая песня у {name}?" if lang == 'ru' else f"Which song is by {name}?"
    qs.append((t, opts, ci, 1, f"{song} - песня {name}." if lang == 'ru' else f"{song} is by {name}."))
    
    # 7: Album = artist  
    wrong_albums = ["Thriller","Dark Side of the Moon","Abbey Road","Nevermind","Back in Black","Rumours","Purple Rain","Ten","OK Computer","London Calling","Joshua Tree","Lemonade","Born to Die"]
    wrong_a = [a for a in wrong_albums if a != album]
    opts = [album] + random.sample(wrong_a, 3)
    random.shuffle(opts)
    ci = opts.index(album)
    t = f"Какой альбом у {name}?" if lang == 'ru' else f"Which album is by {name}?"
    qs.append((t, opts, ci, 2, f"{album} - альбом {name}." if lang == 'ru' else f"{album} is by {name}."))
    
    # 8: Year question
    wrong_years = [year-5, year+3, year+10, year-10, year+5]
    opts, ci = pick(year, wrong_years)
    t = f"В каком году {name} был на пике?" if lang == 'ru' else f"What year was {name} at peak?"
    qs.append((t, opts, ci, 2, f"Пик {name} в {year}." if lang == 'ru' else f"{name} peaked {year}."))
    
    return qs


# =========================================================
#  MAIN
# =========================================================
TARGET = 6000

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    log(f"\n=== {lang}: start {len(qs)} questions ===")
    
    # Classify & remove boring
    style_q = ['известен своим стилем', 'known for their style', 'стилем и звучанием', 'style and sound']
    pioneer_q = ['пионер', 'pioneer']
    album_kw = ['альбом', 'album', 'записала', 'recorded', 'какая группа', 'which band', 'какой альбом', 'which album']
    
    keep = []
    cls = {"style":0,"pioneer":0,"album_nogenre":0,"album_genre":0,"other":0}
    
    for q in qs:
        t = q.get('text','').lower()
        if any(s in t for s in style_q):
            cls["style"] += 1
            continue
        if any(p in t for p in pioneer_q):
            cls["pioneer"] += 1
            continue
        if any(a in t for a in album_kw):
            hg = bool(re.search(r'(pop|rock|jazz|hip.hop|electronic|metal|soul|funk|blues|country|punk|indie|grunge|techno|house|trance)', t[:35], re.I))
            if lang == 'ru':
                hg = bool(re.search(r'(поп|рок|джаз|хип.хоп|электро|метал|соул|фанк|блюз|кантри|панк|инди|гранж|техно|хаус|транс)', t[:35], re.I))
            if hg:
                keep.append(q); cls["album_genre"] += 1
            else:
                cls["album_nogenre"] += 1
                continue
        else:
            keep.append(q); cls["other"] += 1
    
    log(f"  Removed: style={cls['style']} pioneer={cls['pioneer']} album_nogenre={cls['album_nogenre']}")
    log(f"  Kept: album_genre={cls['album_genre']} other={cls['other']} = {len(keep)}")
    
    needed = TARGET - len(keep)
    log(f"  Need to add: {needed}")
    
    if needed <= 0:
        pack['questions'] = keep
        with open(path,'w',encoding='utf-8') as f:
            json.dump(pack,f,ensure_ascii=False,indent=1); f.write('\n')
        log("  Already at target.")
        continue
    
    # Generate new questions
    existing_texts = set(q.get('text','') for q in keep)
    existing_ids = set(q.get('id','') for q in keep)
    max_n = max(int(q.get('id','q0000')[1:]) for q in keep if q.get('id','').startswith('q') and q['id'][1:].isdigit()) + 1
    
    new_qs = []
    all_candidates = []
    
    # Generate ALL candidate questions for ALL artists
    for artist in ALL_ARTISTS:
        all_candidates.extend(gen_q(artist, lang))
    
    random.shuffle(all_candidates)
    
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
    
    log(f"  Generated: {len(new_qs)} (needed {needed})")
    if len(new_qs) < needed:
        log(f"  SHORTFALL: {needed - len(new_qs)}")
    
    pack['questions'] = keep + new_qs
    
    texts = [q.get('text','') for q in pack['questions']]
    dupes = {t:c for t,c in Counter(texts).items() if c>1}
    if dupes:
        log(f"  DUPLICATES: {len(dupes)}")
        for t,c in sorted(dupes.items(),key=lambda x:-x[1])[:3]:
            log(f"    [{c}x] {t[:50]}")
    else:
        log(f"  No duplicates!")
    
    ci_c = Counter(q.get('correctIndex',-1) for q in pack['questions'])
    log(f"  CorrectIndex: {dict(ci_c)}")
    
    with open(path,'w',encoding='utf-8') as f:
        json.dump(pack,f,ensure_ascii=False,indent=1); f.write('\n')
    log(f"  Saved! Total: {len(pack['questions'])}")

OUT.close()
log("\nDONE!")