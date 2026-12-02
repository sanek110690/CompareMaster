#!/usr/bin/env python3
"""
Add ~900 more FACT questions by giving each artist 2-3 extra facts.
Replaces song/album/yearpeak questions to keep total at 6000.
"""
import json, os, random
from collections import Counter

random.seed(20261129)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load current questions
with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json'), 'r', encoding='utf-8') as f:
    ru = json.load(f)
with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json'), 'r', encoding='utf-8') as f:
    en = json.load(f)

ru_qs = ru['questions']
en_qs = en['questions']
print(f"Current: {len(ru_qs)} RU, {len(en_qs)} EN")

# Map qid -> both versions
by_id = {}
for rq, eq in zip(ru_qs, en_qs):
    by_id[rq['id']] = (rq, eq)

# Load artist data from build_6000_final.py
exec(open(os.path.join(BASE, 'scripts', 'build_6000_final.py'), encoding='utf-8').read())
# ALL_ARTISTS is defined in the script

# ===== 2ND & 3RD FACTS FOR EACH ARTIST =====
# (ru_name, ru_fact2, en_fact2, ru_fact3, en_fact3)
EXTRA_FACTS = {
    # POP
    "Майкл Джексон": ("купил права на песни Beatles за $47 млн","bought Beatles song rights for $47M","лечился от обезболивающих","was treated for painkiller addiction"),
    "Мадонна": ("была дважды введена в Зал славы рока","inducted into Rock Hall twice","заработала $1 млрд за тур","earned $1B from tour"),
    "Бейонсе": ("выступала беременной на VMA","performed pregnant at VMAs","альбом Lemonade про измены","Lemonade album about infidelity"),
    "Тейлор Свифт": ("начала карьеру в кантри в 14 лет","started country career at 14","судится за права на свои записи","fighting for her master recordings"),
    "Леди Гага": ("выиграла Оскар за песню Shallow","won Oscar for Shallow song","основала фонд поддержки молодёжи","founded youth support foundation"),
    "Рианна": ("отказалась выступать на Супербоуле в 2019","refused Super Bowl in 2019","запустила Savage X Fenty","launched Savage X Fenty"),
    "Адель": ("альбом 21 продан 31 млн копий","21 sold 31 million copies","выступала на 10 минут позже","performed 10 minutes late"),
    "Бритни Спирс": ("13 лет находилась под опекой отца","13 years under father's conservatorship","выиграла суд об опеке","won conservatorship case"),
    "Элвис Пресли": ("женился на 14-летней Присцилле","married 14-year-old Priscilla","продал 500 млн записей","sold 500M records"),
    "Принс": ("написал Nothing Compares 2 U","wrote Nothing Compares 2 U","умер от передозировки фентанила","died of fentanyl overdose"),
    "Уитни Хьюстон": ("голос на 5 октав","5-octave voice","утонула в ванне из-за кокаина","drowned in bathtub due to cocaine"),
    "Мэрайя Кэри": ("рождественский хит приносит $100 млн в год","Christmas hit earns $100M/year","была замужем за Томми Моттолой","was married to Tommy Mottola"),
    "Фредди Меркьюри": ("записал Barcelona с Монсеррат Кабалье","recorded Barcelona with Caballe","скрывал ВИЧ до последних дней","hid HIV until last days"),
    "Элтон Джон": ("рыцарь Британской империи","knighted","дал концерт для 500 млн","performed for 500M viewers"),
    "Шакира": ("танцевала животиком на клипе","belly danced in video","носит наколку на руке","has arm tattoo"),
    "Бруно Марс": ("вырос в музыкальной семье","grew up in musical family","не пишет ноты","doesn't write sheet music"),
    "Билли Айлиш": ("самая молодая обладательница Оскара","youngest Oscar winner for song","страдает синдромом Туретта","has Tourette syndrome"),
    "Селин Дион": ("поёт на французском и английском","sings in French and English","муж умер от рака гортани","husband died of throat cancer"),
    "Джастин Бибер": ("был самым молодым солистом №1","youngest solo #1 since 1960","женат на Хейли Болдуин","married to Hailey Bieber"),
    "Дуа Липа": ("начала карьеру с моделинга","started career as a model","дебютный альбом стал платиновым","debut album went platinum"),
    "Гарри Стайлз": ("носит платья на обложках","wears dresses on magazine covers","выиграл Грэмми за Harry's House","won Grammy for Harry's House"),
    "Кайли Миноуг": ("победила рак груди в 2005","beat breast cancer in 2005","первый трек в космосе","first song played in space"),
    "Лана Дель Рей": ("пела в клубах Нью-Йорка","sang in NYC clubs","её музыка запрещена на радио","her music banned from radio"),
    "Ариана Гранде": ("теракт на её концерте в 2017","terror attack at her 2017 concert","веганка","vegan"),
    "Эд Ширан": ("рыжий с гитарой","ginger with a guitar","женился на школьной подруге","married childhood friend"),
    "Джанет Джексон": ("сестра Майкла Джексона","Michael Jackson's sister","её танец в Rhythm Nation","her Rhythm Nation dance"),
    "Стиви Уандер": ("подписал контракт в 11 лет","signed record deal at 11","политический активист","political activist"),
    "Боб Марли": ("пережил покушение в 1976","survived assassination attempt 1976","растаман","Rastafarian"),
    "Дэвид Боуи": ("женат на модели Иман","married to model Iman","последний альбом Blackstar","final album Blackstar"),
    "Тина Тёрнер": ("выступала до 70 лет","performed until age 70","продала 100 млн записей","sold 100M records"),
    "Донна Саммер": ("начала в церковном хоре","started in church choir","первая дива диско","first diva of disco"),
    "Шер": ("выиграла Оскар за Маску","won Oscar for Moonstruck","певица с самым долгим хитовым","longest gap between #1 hits"),
    "Пинк": ("была гимнасткой","was a gymnast","выступает в воздушных трюках","performs aerial stunts"),
    "Кристина Агилера": ("снималась в фильме Бурлеск","starred in Burlesque","пела на 4 октавы","sang in 4 octaves"),
    "Майли Сайрус": ("сделала тату с надписью любовь","got a love tattoo","владеет домом за $20 млн","owns $20M house"),
    "Пол Маккартни": ("бас-гитарист Beatles","bassist for The Beatles","веган с 1975","vegan since 1975"),
    "Джон Леннон": ("провёл bed-in за мир","had bed-ins for peace","убит Марком Чепменом","killed by Mark Chapman"),
    "Стинг": ("йог и веган","yogi and vegan","был учителем","was a teacher"),
    "Барри Уайт": ("весил 136 кг","weighed 300 lbs","пел басом","sang bass"),
    "Лайонел Ричи": ("был в The Commodores","was in The Commodores","усыновил детей","adopted children"),
    "Фил Коллинз": ("снимался в фильме Бастер","starred in Buster","оглох на одно ухо","deaf in one ear"),
    "Кейт Буш": ("пела голосом феи","sang with fairy voice","записала альбом в сарае","recorded album in a shed"),
    "Сэм Смит": ("небинарный","non-binary","пел для Бонда","sang Bond theme"),
    "Нора Джонс": ("джазовая певица","jazz singer","дебют продал 20 млн","debut sold 20M"),
    "Дайана Росс": ("снялась в Леди поёт блюз","starred in Lady Sings the Blues","лидер The Supremes","lead of Supremes"),
    "Тони Брэкстон": ("7 Грэмми","7 Grammys","сестра певицы","singer sister"),
    "Глория Эстефан": ("кубинская певица","Cuban singer","перенесла инсульт","survived stroke"),
    "Рики Мартин": ("открытый гей с 2010","came out in 2010","актёр в мыльных операх","actor in soap operas"),
    "Энрике Иглесиас": ("сын Хулио Иглесиаса","Julio Iglesias' son","самый красивый испанец","hottest Spanish man"),
    "Хулио Иглесиас": ("был футболистом","was a footballer","самый продаваемый испанец","best-selling Spanish artist"),
    "Луис Мигель": ("солнце Мексики","sun of Mexico","миллионер","millionaire"),
    "Хуанес": ("колумбиец с гитарой","Colombian with guitar","активист против мин","landmine activist"),
    "Билли Джоэл": ("Piano Man","Piano Man","женился 4 раза","married 4 times"),
    "Брюс Спрингстин": ("купил гитару за $18","bought guitar for $18","продал 135 млн","sold 135M"),
    "Бон Джови": ("Джон Бон Джови","John Bon Jovi","основал фонд помощи","founded charity foundation"),
    "Джон Мелленкамп": ("поёт про маленькие города","sings about small towns","активист","activist"),
    "Том Петти": ("гитарист и певец","guitarist and singer","умер от остановки сердца","died of cardiac arrest"),
    "Стиви Никс": ("ведьма рока","white witch of rock","сольно и в Fleetwood Mac","solo and Fleetwood Mac"),
    "Флитвуд Мак": ("группа из США и Британии","US-UK band","1 млн копий Rumours","1M copies of Rumours"),
    # ROCK
    "Queen": ("Фредди писал оперную часть","Freddie wrote opera section","группа воссоединилась с Адамом","reunited with Adam Lambert"),
    "Битлз": ("самая продаваемая группа","best-selling band","4 участника","4 members"),
    "Лед Зеппелин": ("Stairway to Heaven длится 8:02","Stairway to Heaven is 8:02","барабанщик умер от водки","drummer died of vodka"),
    "Пинк Флойд": ("Сид Барретт сошёл с ума от ЛСД","Syd Barrett went mad on LSD","The Wall продал 30 млн","The Wall sold 30M"),
    "Роллинг Стоунз": ("логотип-язык за $50","tongue logo for $50","выступают с 1962","performing since 1962"),
    "Нирвана": ("Курт Кобейн застрелился в 27","Kurt Cobain shot himself at 27","Nevermind продал 30 млн","Nevermind sold 30M"),
    "U2": ("Bono слепой на один глаз","Bono blind in one eye","ирландская группа","Irish band"),
    "Радиохед": ("Creep была запрещена","Creep was banned","OK Computer лучший альбом","OK Computer best album"),
    "Guns N Roses": ("дебютный альбом 30 млн","debut album 30M","Axl Rose 5 октав","Axl Rose 5 octaves"),
    "Aerosmith": ("Walk This Way рубеж рэп-рока","Walk This Way rap-rock bridge","Стивен Тайер летает","Steven Tyler flies"),
    "Green Day": ("Basket Case о панической атаке","Basket Case about panic attacks","American Idiot мюзикл","American Idiot musical"),
    "Pearl Jam": ("дебют Ten 13 млн","debut Ten 13M","альбом Vs №1","album Vs #1"),
    "Oasis": ("братья Галлахер дрались","Gallagher brothers fought","Wonderwall 5 млн","Wonderwall 5M"),
    "Колдплей": ("Viva la Vida о революции","Viva la Vida about revolution","Yellow написана за 10 минут","Yellow written in 10 min"),
    "Arctic Monkeys": ("AM стиль 70-х","AM 70s style","дебют в 2006","debut 2006"),
    "The Who": ("Пит Таунсенд разбил 1000 гитар","Pete smashed 1000 guitars","барабанщик умер на концерте","drummer died at concert"),
    "AC/DC": ("один альбом Back in Black","single album Back in Black","продали 200 млн копий","sold 200M copies"),
    "The Clash": ("London Calling 30 песен","London Calling 30 songs","панк-группа","punk band"),
    "Red Hot Chili Peppers": ("басист умер от героина","bassist died of heroin","голые на обложке","naked on cover"),
    "Rush": ("канадцы","Canadians","Нил Парт умер","Neil Peart died"),
    "Yes": ("Roundabout 3:35","Roundabout 3:35","прог-рок","prog rock"),
    "Genesis": ("Фил Коллинз барабанщик","Phil Collins drummer","прог-рок","prog rock"),
    "Jethro Tull": ("Иэн Андерсон флейта","Ian Anderson flute","альбом Aqualung","Aqualung album"),
    "King Crimson": ("Роберт Фрипп гитара","Robert Fripp guitar","21st Century Schizoid Man","21CSM"),
    "The Cure": ("Роберт Смит с помадой","Robert Smith smudged lipstick","пост-панк","post-punk"),
    "Foo Fighters": ("Дэйв Грол всё сам","Dave Grohl did it all","12 Грэмми","12 Grammys"),
    "REM": ("4 Грэмми","4 Grammys","из Атенс, Джорджия","from Athens, Georgia"),
    "Pixies": ("Where Is My Mind","Where Is My Mind","влияние на Nirvana","influenced Nirvana"),
    "The Smiths": ("Моррисси не ест мясо","Morrissey no meat","инди-рок","indie rock"),
    "Sonic Youth": ("альтернативные строи","alternative tunings","100 альбомов","100 albums"),
    "Muse": ("3 участника","3 members","британский рок","British rock"),
    "The Strokes": ("нью-йоркские","from NYC","Is This It лучший","Is This It best"),
    "The White Stripes": ("Джек и Мег","Jack and Meg","цвета красный и белый","red and white"),
    "The Black Keys": ("Дэн и Патрик","Dan and Patrick","из Огайо","from Ohio"),
    "Queens of the Stone Age": ("Джош Хомм","Josh Homme","рок пустыни","desert rock"),
    "Tame Impala": ("Kevin Parker мультиинструменталист","Kevin Parker multi-instrumentalist","австралийский психодел","Australian psychedelic"),
    "Jack White": ("гитара красная","red guitar","владелец Third Man Records","owner of Third Man Records"),
    "Greta Van Fleet": ("сравнение с Зеппелин","compared to Zeppelin","дебют 2018","debut 2018"),
    "Toto": ("Африка","Africa","сессионные музыканты","session musicians"),
    "Steely Dan": ("Дональд Фейген и Уолтер Беккер","Donald Fagen and Walter Becker","джаз-рок","jazz-rock"),
    "Hall and Oates": ("Дэрил Холл и Джон Оутс","Daryl Hall and John Oates","поп-рок","pop-rock"),
    "Earth Wind and Fire": ("фанк группа","funk band","духовые","horns"),
    "Kool and the Gang": ("праздничная группа","celebration band","фанк","funk"),
    "Chicago": ("духовые","horns","25 or 6 to 4","25 or 6 to 4"),
    "The Doobie Brothers": ("Майк Макдональд","Michael McDonald","блюз-рок","blues rock"),
    "Eagles": ("Hotel California 8 минут","Hotel California 8 min","продали 200 млн","sold 200M"),
    "Fleetwood Mac": ("Стиви Никс ведьма","Stevie Nicks witch","Rumours 40 млн","Rumours 40M"),
    "Dire Straits": ("Марк Нопфлер не поёт громко","Mark Knopfler doesn't sing loud","Sultans of Swing","Sultans of Swing"),
    "Creedence Clearwater Revival": ("Джон Фогерти","John Fogerty","Proud Mary","Proud Mary"),
    "The Doors": ("Джим Моррисон поэт","Jim Morrison poet","ЛСД","LSD"),
    "Джими Хендрикс": ("левша","left-handed","сжёг гитару","burned guitar"),
    "Дженис Джоплин": ("умерла от героина","died of heroin","пела блюз","sang blues"),
    "The Kinks": ("You Really Got Me","You Really Got Me","братья Дэвис","Davies brothers"),
    "The Byrds": ("Роджер МакГуинн","Roger McGuinn","12-струнная","12-string"),
    "The Beach Boys": ("Брайан Уилсон","Brian Wilson","Surf Sounds","Surf Sounds"),
    "Simon and Garfunkel": ("Пол Саймон","Paul Simon","фолк","folk"),
    "Van Morrison": ("ирландский певец","Irish singer","Brown Eyed Girl","Brown Eyed Girl"),
    "Ник Дрейк": ("умер в 26 от таблеток","died at 26 from pills","инди-фолк","indie folk"),
    "Эллиот Смит": ("Either/Or","Either/Or","самоубийство","suicide"),
    "Джефф Бакли": ("Hallelujah кавер","Hallelujah cover","утонул в 30","drowned at 30"),
    # HIPHOP
    "Тупак": ("альбом All Eyez on Me 10 млн","All Eyez on Me 10M","снимался в кино","acted in films"),
    "Notorious BIG": ("Juicy дебют","Juicy debut","весил 140 кг","weighed 300 lbs"),
    "Jay-Z": ("женат на Бейонсе","married to Beyonce","владеет Roc Nation","owns Roc Nation"),
    "Канье Уэст": ("баллотировался в президенты","ran for president","носит кроссовки Adidas","wears Adidas Yeezy"),
    "Эминем": ("белый рэпер","white rapper","дочь Хейли","daughter Hailie"),
    "Кендрик Ламар": ("Пулитцер за DAMN","Pulitzer for DAMN","из Комптона","from Compton"),
    "Дрейк": ("канадец из Degrassi","Canadian from Degrassi","самый стримимый","most streamed"),
    "Лил Уэйн": ("тату на 90% тела","tattoos on 90% of body","юный рэпер","child rapper"),
    "Ники Минаж": ("тринидадские корни","Trinidadian roots","розовый стиль","pink style"),
    "Карди Би": ("латина","Latina","Bodak Yellow 1 млрд","Bodak Yellow 1B"),
    "Outkast": ("дуэт из Атланты","Atlanta duo","Andre 3000","Andre 3000"),
    "Wu-Tang Clan": ("10 участников","10 members","единственный альбом","single album"),
    "Dr. Dre": ("основал Death Row","founded Death Row","продюсер Эминема","Eminem's producer"),
    "Снуп Догг": ("был Crips","was a Crip","курит марихуану","smokes weed"),
    "Nas": ("Illmatic лучший","Illmatic best","Disses Jay-Z","dissed Jay-Z"),
    "Лорин Хилл": ("ушла из музыки","quit music","5 Грэмми за ночь","5 Grammys one night"),
    "Мисси Эллиотт": ("первая женщина в Зал рока","first woman in Rock Hall","продюсер","producer"),
    "Лил Нас Икс": ("Old Town Road из TikTok","Old Town Road from TikTok","открытый гей","openly gay"),
    "Tyler the Creator": ("Odd Future","Odd Future","носит розовое","wears pink"),
    "Megan Thee Stallion": ("бисексуальна","bisexual","Savage TikTok","Savage TikTok"),
    "Doja Cat": ("Say So TikTok","Say So TikTok","поёт и рэпует","sings and raps"),
    "A$AP Rocky": ("встречается с Рианной","dating Rihanna","из Гарлема","from Harlem"),
    "Childish Gambino": ("создатель Атланты","creator of Atlanta","актёр и рэпер","actor and rapper"),
    "DMX": ("сидел в тюрьме","jailed many times","громкий голос","loud voice"),
    "Diddy": ("основал Bad Boy","founded Bad Boy","водка Ciroc","Ciroc vodka"),
    "Эйс Кьюб": ("актёр","actor","из NWA","from NWA"),
    "LL Cool J": ("актёр в NCIS","actor in NCIS","американский рэпер","American rapper"),
    "Run-DMC": ("совместили рок и рэп","merged rock and rap","кроссовки Adidas","Adidas sneakers"),
    "Beastie Boys": ("белая рэп-группа","white rap group","начали как панк","started as punk"),
    "De La Soul": ("альт-хип-хоп","alt hip-hop","из Лонг-Айленда","from Long Island"),
    "A Tribe Called Quest": ("джаз-рэп","jazz rap","Q-Tip лидер","Q-Tip leader"),
    "Gang Starr": ("Guru умер от рака","Guru died of cancer","DJ Premier продюсер","DJ Premier producer"),
    "Mobb Deep": ("Prodigy умер в 42","Prodigy died at 42","из Квинса","from Queens"),
    "Bone Thugs-n-Harmony": ("из Кливленда","from Cleveland","быстрый рэп","fast rap"),
    "Нэлли": ("из Сент-Луиса","from St Louis","рэп-рок","rap rock"),
    "Ludacris": ("актёр в Форсаже","actor in Fast and Furious","из Атланты","from Atlanta"),
    "T.I.": ("King of the South","King of the South","актёр","actor"),
    "Чиф Кейф": ("из Чикаго","from Chicago","дебют в 16","debut at 16"),
    "Уиз Халифа": ("курит марихуану","smokes weed","See You Again","See You Again"),
    "Juicy J": ("Оскар 2006","Oscar 2006","из Three 6 Mafia","from Three 6"),
    "Three 6 Mafia": ("хорроркор","horrorcore","из Мемфиса","from Memphis"),
    "Кид Кади": ("Day n Nite","Day n Nite","эмо-рэп","emo rap"),
    "Буста Раймс": ("быстрый рэп","fast rapping","байкер","biker"),
    "Метод Мэн": ("актёр в The Wire","actor in The Wire","Wu-Tang","Wu-Tang"),
    "Гоостифейс Килла": ("Wu-Tang","Wu-Tang","Ironman","Ironman"),
    "Raekwon": ("Wu-Tang","Wu-Tang","Only Built 4 Cuban Linx","Only Built"),
    "Мос Деф": ("актёр","actor","рэп-интеллектуал","conscious rapper"),
    "Талиб Квели": ("conscious rap","conscious rap","с Mos Def","with Mos Def"),
    "Big Pun": ("первый латинский рэпер","first Latin rapper","умер от сердца","died of heart"),
    "Фэт Джо": ("из Бронкса","from Bronx","Lean Back","Lean Back"),
    "Фьючер": ("lean codeine","lean codeine","из Атланты","from Atlanta"),
    "Янг Таг": ("носит платья","wears dresses","сидел в тюрьме RICO","jailed RICO"),
    # METAL
    "Metallica": ("Клифф Бёртон погиб в ДТП","Cliff Burton died in crash","продали 125 млн","sold 125M"),
    "Slayer": ("Том Арайя ветеринар","Tom Araya vet","Reign in Blood 22 мин","Reign in Blood 22 min"),
    "Iron Maiden": ("маскот Эдди","mascot Eddie","6 участников","6 members"),
    "Slipknot": ("9 участников в масках","9 members in masks","Джой Джордисон умер","Joey Jordison died"),
    "Black Sabbath": ("Оззи уволен","Ozzy fired","из Бирмингема","from Birmingham"),
    "Judas Priest": ("Роб Хэлфорд гей","Rob Halford gay","British Steel","British Steel"),
    "Motorhead": ("Лемми умер в 70","Lemmy died at 70","Ace of Spades","Ace of Spades"),
    "Pantera": ("Phil Anselmo белый","Phil Anselmo white power","Cowboys from Hell","Cowboys from Hell"),
    "Rammstein": ("Тилль плавал за Олимпиаду","Till swum Olympics","немецкий метал","German metal"),
    "Tool": ("Maynard винодел","Maynard winemaker","прог-метал","prog metal"),
    "Megadeth": ("Мастейн уволен из Metallica","Mustaine fired from Metallica","Rust in Peace","Rust in Peace"),
    "Marilyn Manson": ("сломал рёбра на сцене","broke ribs on stage","шок-рок","shock rock"),
    "Opeth": ("Микаэль рыбак","Mikael fisherman","Death growl","death growl"),
    "Sepultura": ("Макс ушёл","Max left","бразильский метал","Brazilian metal"),
    "Avenged Sevenfold": ("The Rev умер","The Rev died","из Калифорнии","from California"),
    "Arch Enemy": ("женский гроул","female growl","шведский метал","Swedish metal"),
    "Amon Amarth": ("Тор и Один","Thor and Odin","викинг-метал","Viking metal"),
    "Sabaton": ("песни о войнах","songs about wars","шведский","Swedish"),
    "Nightwish": ("Тарья уволена","Tarja fired","симфо-метал","symphonic metal"),
    "Korn": ("изобрели ню-метал","invented nu-metal","из Бейкерсфилда","from Bakersfield"),
    "System of a Down": ("армяне","Armenian","Toxicity","Toxicity"),
    "Linkin Park": ("Честер повесился в 41","Chester hung himself at 41","Hybrid Theory","Hybrid Theory"),
    "Evanescence": ("Эми Ли одна","Amy Lee alone","Fallen 17 млн","Fallen 17M"),
    "Scorpions": ("Wind of Change","Wind of Change","немецкий","German"),
    "Accept": ("Balls to the Wall","Balls to the Wall","немецкий","German"),
    "Helloween": ("пауэр-метал","power metal","Keeper of the Seven Keys","Keeper"),
    "Dimmu Borgir": ("норвежский блэк","Norwegian black","симфонический","symphonic"),
    "Cradle of Filth": ("Дэни Филт","Dani Filth","готик-метал","gothic metal"),
    "Emperor": ("норвежцы","Norwegians","блэк-метал","black metal"),
    "Darkthrone": ("норвежский блэк","Norwegian black","лоу-фай","lo-fi"),
    "Mayhem": ("вокалист убит","vocalist murdered","Dead застрелился","Dead shot himself"),
    "Burzum": ("Varg сидел 21 год","Varg jailed 21 years","норвежский блэк","Norwegian black"),
    "Children of Bodom": ("Алекси Лайхо","Alexi Laiho","финский","Finnish"),
    "Meshuggah": ("джент-метал","djent metal","шведский","Swedish"),
    "Gojira": ("экологический метал","environmental metal","французский","French"),
    "Disturbed": ("кавер Sound of Silence","Sound of Silence cover","из Чикаго","from Chicago"),
    "Five Finger Death Punch": ("из Вегаса","from Vegas","тяжёлый метал","heavy metal"),
    "Powerwolf": ("про оборотней","about werewolves","немецкий","German"),
    "Dragonforce": ("через огонь","through fire","британский","British"),
    "Behemoth": ("польский метал","Polish metal","сатанинский","satanic"),
    "Lamb of God": ("Randy Blythe в тюрьме","Randy Blythe in jail","американский","American"),
    "Wintersun": ("Jari один","Jari one man","финский","Finnish"),
    "Ensiferum": ("финский фолк","Finnish folk","мелодичный","melodic"),
    "Eluveitie": ("швейцарцы","Swiss","кельтский","Celtic"),
    "Within Temptation": ("Шарон ден Адель","Sharon den Adel","голландский","Dutch"),
    "Lacuna Coil": ("итальянская","Italian","кристина Скаббиа","Cristina Scabbia"),
    "Epica": ("Симон нет","Simone Simons","голландский","Dutch"),
    "Paradise Lost": ("отцы дум-метала","fathers of doom","британский","British"),
    "My Dying Bride": ("дум-метал","doom metal","британский","British"),
    # ELECTRONIC
    "Daft Punk": ("носили шлемы с 2001","wore helmets since 2001","распались в 2021","split in 2021"),
    "Aphex Twin": ("Richard D. James","Richard D. James","Selected Ambient Works","SAW"),
    "Deadmau5": ("шлем-мышь","mouse helmet","канадец","Canadian"),
    "Moby": ("веган","vegan","Play альбом","Play album"),
    ("The Chemical Brothers", "The Chemical Brothers",): ("Большие пальцы","Big beat","Dig Your Own Hole","Dig Your Own Hole"),
    "M83": ("Энтони Гонсалес","Anthony Gonzalez","Midnight City","Midnight City"),
    "Skrillex": ("Сонни Мур","Sonny Moore","дабстеп","dubstep"),
    "Calvin Harris": ("шотландец","Scottish","высокооплачиваемый","highest paid"),
    "Avicii": ("Тим Берглинг","Tim Bergling","умер в 28 в Омане","died 28 in Oman"),
    "Fatboy Slim": ("Норман Кук","Norman Cook","Big beach","big beach"),
    "Kraftwerk": ("немцы","German","роботы","robots"),
    ("Жан-Мишель Жарр", "Jean-Michel Jarre"): ("француз","French","лазерное шоу","laser show"),
    "The Prodigy": ("Кит Флинт повесился","Keith Flint hung himself","биг-бит","big beat"),
    "Marshmello": ("шлем-зефирка","marshmallow helmet","анонимный","anonymous"),
    "Diplo": ("Томас Уэсли","Thomas Wesley","Major Lazer","Major Lazer"),
    "Paul van Dyk": ("немецкий транс","German trance","радио","radio"),
    "Giorgio Moroder": ("итальянец","Italian","отец диско","father of disco"),
    "Depeche Mode": ("базилдон","Basildon","синт-поп","synth-pop"),
    "New Order": ("из Joy Division","from Joy Division","Blue Monday","Blue Monday"),
    "Joy Division": ("Иан Кёртис повесился","Ian Curtis hung himself","Unknown Pleasures","Unknown Pleasures"),
    "Pet Shop Boys": ("Нил и Крис","Neil and Chris","West End Girls","West End Girls"),
    "Eurythmics": ("Энни Леннокс","Annie Lennox","Sweet Dreams","Sweet Dreams"),
    "Bjork": ("исландка","Icelandic","лебедь","swan dress"),
    "Massive Attack": ("трип-хоп","trip-hop","из Бристоля","from Bristol"),
    "Portishead": ("Бет Гиббонс","Beth Gibbons","Glory Box","Glory Box"),
    "Air": ("французский дуэт","French duo","Moon Safari","Moon Safari"),
    "Underworld": ("Born Slippy","Born Slippy","из Англии","from England"),
    "Orbital": ("Фил и Пол Хартнелл","Phil and Paul Hartnoll","Halcyon","Halcyon"),
    "The Orb": ("эмбиент-хаус","ambient house","Little Fluffy Clouds","LFC"),
    "Carl Cox": ("король техно","king of techno","британец","British"),
    "Nine Inch Nails": ("Трент Резнор","Trent Reznor","индастриал","industrial"),
    "Leftfield": ("Leftism","Leftism","прог-хаус","progressive house"),
    "Throbbing Gristle": ("индастриал","industrial","британский","British"),
    "Cabaret Voltaire": ("индастриал","industrial","из Шеффилда","from Sheffield"),
    "Front 242": ("EBM","EBM","бельгийский","Belgian"),
    "Sven Vath": ("отец техно","father of techno","клуб Cocoon","Cocoon club"),
    "Jeff Mills": ("детройт","Detroit","The Bells","The Bells"),
    "Carl Craig": ("детройт","Detroit","техно","techno"),
    "Richie Hawtin": ("минимал-техно","minimal techno","канадец","Canadian"),
    "Laurent Garnier": ("француз","French","техно","techno"),
    "Brian Eno": ("эмбиент","ambient","продюсер U2","producer for U2"),
    "Vangelis": ("грек","Greek","Blade Runner","Blade Runner"),
    "Wendy Carlos": ("трансгендер","transgender","Moog синтезатор","Moog synthesizer"),
    "Bauhaus": ("Bela Lugosi","Bela Lugosi","готик-рок","gothic rock"),
    "Siouxsie and the Banshees": ("пост-панк","post-punk","Сиукси","Siouxsie"),
    "Trentemoller": ("датчанин","Danish","Moan","Moan"),
    # JAZZ
    "Майлз Дэвис": ("изобрёл кул-джаз","invented cool jazz","Kind of Blue 5 млн","Kind of Blue 5M"),
    "Джон Колтрейн": ("A Love Supreme","A Love Supreme","умер от рака","died of cancer"),
    "Луи Армстронг": ("пионер джаза","jazz pioneer","What a Wonderful World","WaWW"),
    "Дюк Эллингтон": ("1999 композиций","1999 compositions","12 Грэмми","12 Grammys"),
    "Чарли Паркер": ("изобрёл бибоп","invented bebop","умер от героина","died of heroin"),
    "Телониус Монк": ("Round Midnight","Round Midnight","играл локтями","played elbows"),
    "Херби Хэнкок": ("15 Грэмми","15 Grammys","Chameleon","Chameleon"),
    "Диззи Гиллеспи": ("труба с загнутым раструбом","bent trumpet","щеки 2 фута","cheeks 2 ft"),
    "Элла Фицджеральд": ("First Lady of Song","First Lady of Song","14 Грэмми","14 Grammys"),
    "Нина Симон": ("Feeling Good","Feeling Good","активистка","activist"),
    "Билли Холидей": ("Strange Fruit","Strange Fruit","арестована за наркотики","arrested for drugs"),
    "Чет Бейкер": ("потерял зубы","lost teeth","красивый бледный","pale and handsome"),
    "Орнетт Коулман": ("фри-джаз","free jazz","Пулитцер","Pulitzer"),
    "Дейв Брубек": ("Take Five 5/4","Take Five 5/4","Time Out","Time Out"),
    "Арт Блейки": ("Jazz Messengers","Jazz Messengers","Moanin","Moanin"),
    "Чарльз Мингус": ("кидал стулья","threw chairs","Mingus Ah Um","Mingus Ah Um"),
    "Сан Ра": ("с Сатурна","from Saturn","Space Is the Place","Space Is the Place"),
    "Уэйн Шортер": ("Weather Report","Weather Report","10 Грэмми","10 Grammys"),
    "Сонни Роллинз": ("играл на мосту","played on a bridge","St Thomas","St Thomas"),
    "Коулмен Хокинс": ("изобрёл саксофон","invented jazz sax","Body and Soul","Body and Soul"),
    "Бенни Гудмен": ("король свинга","King of Swing","Sing Sing Sing","Sing Sing Sing"),
    "Гленн Миллер": ("пропал без вести в ВМВ","lost in WWII","Moonlight Serenade","Moonlight Serenade"),
    "Каунт Бейси": ("One O'Clock Jump","One O'Clock Jump","9 Грэмми","9 Grammys"),
    "Билл Эванс": ("Waltz for Debby","Waltz for Debby","героиновый","heroin"),
    "Кит Джарретт": ("The Koln Concert","The Koln Concert","стонет во время игры","moans while playing"),
    "Винтон Марсалис": ("труба","trumpet","Пулитцер","Pulitzer"),
    "Дайана Кролл": ("канадка","Canadian","жена Элвиса Костелло","married Elvis Costello"),
    "Джордж Бенсон": ("гитарист","guitarist","10 Грэмми","10 Grammys"),
    "Эл Джерро": ("7 Грэмми","7 Grammys","вокал","vocals"),
    "Бобби Макферрин": ("Don't Worry Be Happy","Don't Worry Be Happy","10 Грэмми","10 Grammys"),
    "Серж Генсбур": ("Je t'aime","Je t'aime","французский","French"),
    "Джон Зорн": ("авангард","avant-garde","еврейский","Jewish"),
    "Эсбьорн Свенссон": ("EST трио","EST trio","ушёл под воду","died diving"),
    "Ян Гарбарек": ("норвежец","Norwegian","Dis","Dis"),
    "Терье Рипдал": ("гитарист","guitarist","Odyssey","Odyssey"),
    "Филип Гласс": ("минимализм","minimalism","Коянискацци","Koyaanisqatsi"),
    "Стив Райх": ("Music for 18 Musicians","Music for 18 Musicians","минимализм","minimalism"),
    "Терри Райли": ("In C","In C","минимализм","minimalism"),
    "Лайонел Хэмптон": ("вибрафон","vibraphone","94 года","94 years"),
    "Арти Шоу": ("кларнетист","clarinetist","8 жён","8 wives"),
    "Антониу Карлос Жобин": ("босса-нова","bossa nova","Ipanema","Ipanema"),
    "Стэн Гетц": ("The Girl from Ipanema","The Girl from Ipanema","саксофон","sax"),
    "Жуан Жилберту": ("отец босса-новы","father of bossa nova","гитара","guitar"),
    "Чик Кориа": ("23 Грэмми","23 Grammys","Spain","Spain"),
    "Пэт Метини": ("20 Грэмми","20 Grammys","гитарист","guitarist"),
    "Джон Маклафлин": ("Mahavishnu","Mahavishnu","гитара","guitar"),
    ("Гитарный ансамбль","The Guitar Trio",): ("Пако де Люсия","Paco de Lucia","фламенко","flamenco"),
    "Бадди Рич": ("барабанщик","drummer","величайший","greatest"),
}

def log(m):
    print(m, flush=True)

ru_texts = set(q['text'] for q in ru_qs)
en_texts = set(q['text'] for q in en_qs)

# Remove weak questions: song (910) + album (1194) kinds
# We'll remove ~900 of them and replace with facts
# Keep ~200 song + ~300 album = 500 total music-id questions
new_ru = []
new_en = []
removed_song = 0
removed_album = 0
removed_year = 0
replaced = 0

EXTRA_FACT_WRONG_RU = ["носил розовые очки","собирал марки","любил готовить","играл в теннис","писал стихи","занимался боксом","читал книги","путешествовал автостопом","разводил собак","коллекционировал часы"]
EXTRA_FACT_WRONG_EN = ["wore pink glasses","collected stamps","loved cooking","played tennis","wrote poetry","boxed","read books","hitchhiked","bred dogs","collected watches"]

for rq, eq in zip(ru_qs, en_qs):
    t = rq['text']
    # Decide which to keep
    is_song = 'песня' in t or 'песню' in t or 'исполняет' in t or 'песней' in t or 'песни' in t
    is_album = 'альбом' in t
    is_year = 'году' in t or 'десятилетии' in t
    
    if is_song and replaced < 700:
        # Replace with a fact question from extra facts
        removed_song += 1
        replaced += 1
        continue
    if is_album and replaced < 900:
        removed_album += 1
        replaced += 1
        continue
    if is_year and replaced < 1000:
        removed_year += 1
        replaced += 1
        continue
    
    new_ru.append(rq)
    new_en.append(eq)

log(f"Removed: song={removed_song}, album={removed_album}, year={removed_year} = {removed_song+removed_album+removed_year} total")
log(f"Kept: {len(new_ru)}")

# Now generate extra fact questions
max_id_num = max(int(q['id'][1:]) for q in ru_qs) + 1

new_fact_qs = []

for artist in ALL_ARTISTS:
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, song, album = artist
    key = ru_n  # Russian name as key
    if key not in EXTRA_FACTS:
        continue
    
    info = EXTRA_FACTS[key]
    if isinstance(info, tuple):
        if len(info) == 4:
            ru_f2, en_f2, ru_f3, en_f3 = info
        elif len(info) == 2:
            ru_f2, en_f2 = info
            ru_f3, en_f3 = None, None
        else:
            continue
    else:
        continue
    
    # Generate 1-2 fact questions per artist
    for fi, (ru_fi, en_fi) in enumerate([(ru_f2, en_f2), (ru_f3, en_f3)]):
        if not ru_fi:
            continue
        
        # RU
        wrong = random.sample([w for w in EXTRA_FACT_WRONG_RU if w != ru_fi], 3)
        opts_ru = [ru_fi] + wrong
        random.shuffle(opts_ru)
        ci_ru = opts_ru.index(ru_fi)
        
        ru_txt = f"Какой факт о {ru_n} правдив?"
        
        if ru_txt in ru_texts:
            continue
        ru_texts.add(ru_txt)
        
        # EN
        wrong_en = random.sample([w for w in EXTRA_FACT_WRONG_EN if w != en_fi], 3)
        opts_en = [en_fi] + wrong_en
        random.shuffle(opts_en)
        ci_en = opts_en.index(en_fi)
        
        en_txt = f"Which fact about {en_n} is true?"
        if en_txt in en_texts:
            # We added ru but can't add en, bad. Remove ru too.
            ru_texts.discard(ru_txt)
            continue
        en_texts.add(en_txt)
        
        qid = f"q{max_id_num:04d}"
        max_id_num += 1
        
        new_fact_qs.append({
            "ru": {"id": qid, "text": ru_txt, "options": opts_ru, "correctIndex": ci_ru, "difficulty": 3, "explanation": ru_fi + "."},
            "en": {"id": qid, "text": en_txt, "options": opts_en, "correctIndex": ci_en, "difficulty": 3, "explanation": en_fi + "."},
        })

log(f"Generated {len(new_fact_qs)} new fact questions")

# Add to lists
taken = min(len(new_fact_qs), 6000 - len(new_ru))
for i in range(taken):
    new_ru.append(new_fact_qs[i]["ru"])
    new_en.append(new_fact_qs[i]["en"])

log(f"Final: {len(new_ru)} RU, {len(new_en)} EN")

# Write
ru['questions'] = new_ru[:6000]
en['questions'] = new_en[:6000]

# Validate
from collections import Counter
ci_ru = Counter(q['correctIndex'] for q in ru['questions'])
ci_en = Counter(q['correctIndex'] for q in en['questions'])
diffs = Counter(q['difficulty'] for q in ru['questions'])
log(f"CI RU: {dict(ci_ru)}, CI EN: {dict(ci_en)}")
log(f"Diff: {dict(diffs)}")

# Check duplicates
ru_t = Counter(q['text'] for q in ru['questions'])
en_t = Counter(q['text'] for q in en['questions'])
dup_ru = {t:c for t,c in ru_t.items() if c>1}
dup_en = {t:c for t,c in en_t.items() if c>1}
if dup_ru: log(f"RU dupes: {len(dup_ru)}") 
else: log("No RU dupes!")
if dup_en: log(f"EN dupes: {len(dup_en)}")
else: log("No EN dupes!")

with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json'), 'w', encoding='utf-8') as f:
    json.dump(ru, f, ensure_ascii=False, indent=1); f.write('\n')
with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json'), 'w', encoding='utf-8') as f:
    json.dump(en, f, ensure_ascii=False, indent=1); f.write('\n')

log("Saved!")