import json

RU = r'''
[
{"id":"q2331","text":"Какой альбом AC/DC выпустили в 1980 году?","options":["Highway to Hell","Back in Black","Let There Be Rock","Powerage"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"Back in Black вышел в 1980 году и стал одним из самых продаваемых альбомов в истории рок-музыки."},
{"id":"q2332","text":"Кто написал и исполнил джазовую композицию St. Thomas?","options":["Megadeth","Sonny Rollins","P!nk","Daft Punk"],"correctIndex":1,"difficulty":4,"genre":"jazz","explanation":"Sonny Rollins написал St. Thomas и записал её для альбома Saxophone Colossus в 1956 году."},
{"id":"q2333","text":"Кто исполняет песню So What?","options":["P!nk","Wiz Khalifa","Behemoth","Donna Summer"],"correctIndex":0,"difficulty":4,"genre":"pop","explanation":"So What — хит P!nk, выпущенный в 2008 году на альбоме Funhouse."},
{"id":"q2334","text":"Какая группа играет прогрессивный метал?","options":["Lil Nas X","Bruno Mars","Paradise Lost","Fates Warning"],"correctIndex":3,"difficulty":4,"genre":"metal","explanation":"Fates Warning — одна из групп, стоявших у истоков американского прогрессивного метала."},
{"id":"q2335","text":"Какую песню исполняет Tom Petty?","options":["Free Fallin'","You Really Got Me","Moanin'","The Drapery Falls"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Free Fallin' — одна из самых известных сольных песен Tom Petty, выпущенная в 1989 году."},
{"id":"q2336","text":"Какую роль Diana Ross играла в группе The Supremes?","options":["Басистка","Барабанщица","Ведущая вокалистка","Клавишница"],"correctIndex":2,"difficulty":3,"genre":"pop","explanation":"Diana Ross была ведущей вокалисткой The Supremes до начала сольной карьеры."},
{"id":"q2337","text":"Какой альбом Gojira выпустила в 2016 году?","options":["Terra Incognita","The Way of All Flesh","Magma","Fortitude"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"Magma вышел в 2016 году и принёс Gojira первые номинации на премию «Грэмми»."},
{"id":"q2338","text":"Какой саундтрек Vangelis выпустил в 1981 году?","options":["Blade Runner","Chariots of Fire","1492: Conquest of Paradise","Antarctica"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Vangelis написал музыку к фильму Chariots of Fire, за которую получил премию «Оскар»."},
{"id":"q2339","text":"Какая песня принадлежит Iron Maiden?","options":["Porcelain","Balls to the Wall","Dunkelheit","The Trooper"],"correctIndex":3,"difficulty":1,"genre":"metal","explanation":"The Trooper — известная песня Iron Maiden с альбома Piece of Mind."},
{"id":"q2340","text":"Какая из этих песен принадлежит AC/DC?","options":["Highway to Hell","Leftism","Old Town Road","Superstition"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Highway to Hell — заглавная песня альбома AC/DC, выпущенного в 1979 году."},
{"id":"q2341","text":"За сколько минут Chris Martin написал песню Yellow?","options":["За 10 минут","За час","За день","За неделю"],"correctIndex":0,"difficulty":3,"genre":"rock","explanation":"По словам Chris Martin, он написал Yellow примерно за 10 минут."},
{"id":"q2342","text":"Какую песню исполняет Ricky Martin?","options":["The Drapery Falls","You Really Got Me","Livin' la Vida Loca","Moanin'"],"correctIndex":2,"difficulty":1,"genre":"pop","explanation":"Livin' la Vida Loca стала одним из крупнейших международных хитов Ricky Martin в 1999 году."},
{"id":"q2343","text":"Какую песню Run-D.M.C. записали вместе с Aerosmith?","options":["Superstition","Leftism","Walk This Way","Old Town Road"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Run-D.M.C. записали рэп-рок-версию Walk This Way вместе с Aerosmith в 1986 году."},
{"id":"q2344","text":"Какой альбом выпустил Lionel Richie в 1983 году?","options":["Time Out","Red Mecca","Can't Slow Down","Purpose"],"correctIndex":2,"difficulty":2,"genre":"pop","explanation":"Can't Slow Down стал одним из самых успешных альбомов Lionel Richie и получил премию «Грэмми» за альбом года."},
{"id":"q2345","text":"Какую песню записала группа Kool & the Gang?","options":["September","Super Freak","Celebration","Stayin' Alive"],"correctIndex":2,"difficulty":3,"genre":"pop","explanation":"Celebration — один из главных хитов Kool & the Gang, выпущенный в 1980 году."},
{"id":"q2346","text":"Какой альбом Run-D.M.C. выпустили в 1986 году?","options":["Ellington at Newport","Raising Hell","Hurry Up, We're Dreaming","Fallen"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"Raising Hell стал одним из важнейших альбомов в истории хип-хопа."},
{"id":"q2347","text":"Какую песню исполняет The White Stripes?","options":["The Drapery Falls","Seven Nation Army","Moanin'","You Really Got Me"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"Seven Nation Army — знаменитая песня The White Stripes с альбома Elephant."},
{"id":"q2348","text":"В какой одежде Young Thug появился на обложке альбома Jeffery?","options":["В кожаной куртке","В спортивном костюме","В смокинге","В платье"],"correctIndex":3,"difficulty":3,"genre":"hiphop","explanation":"На обложке микстейпа Jeffery 2016 года Young Thug позирует в длинном платье дизайнера Alessandro Trincone."},
{"id":"q2349","text":"Какой альбом Wendy Carlos выпустила в 1968 году?","options":["The Well-Tempered Synthesizer","Switched-On Bach","Sonic Seasonings","Beauty in the Beast"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Switched-On Bach стал новаторским альбомом электронной музыки, записанным на синтезаторе Moog."},
{"id":"q2350","text":"В каком году вокалист Judas Priest Rob Halford публично рассказал о своей ориентации?","options":["1985","1998","2005","2012"],"correctIndex":1,"difficulty":3,"genre":"metal","explanation":"Rob Halford публично рассказал о своей гомосексуальности во время интервью на MTV в 1998 году."},
{"id":"q2351","text":"Кто выпустил альбом Led Zeppelin IV?","options":["João Gilberto","Led Zeppelin","Carl Cox","The Rolling Stones"],"correctIndex":1,"difficulty":4,"genre":"rock","explanation":"Led Zeppelin IV — четвёртый студийный альбом британской рок-группы Led Zeppelin, выпущенный в 1971 году."},
{"id":"q2352","text":"Какой альбом Jay-Z выпустил в 2001 году?","options":["MONTERO","Moanin'","Only Built 4 Cuban Linx...","The Blueprint"],"correctIndex":3,"difficulty":2,"genre":"hiphop","explanation":"The Blueprint вышел в 2001 году и считается одной из главных работ Jay-Z."},
{"id":"q2353","text":"Какое настоящее имя рэпера Future?","options":["Nayvadius DeMun Cash","Aubrey Graham","Donald Glover","Jermaine Cole"],"correctIndex":0,"difficulty":3,"genre":"hiphop","explanation":"Настоящее имя Future — Nayvadius DeMun Cash."},
{"id":"q2354","text":"Какую песню исполняет Bobby McFerrin?","options":["Don't Worry, Be Happy","You Really Got Me","Moanin'","The Drapery Falls"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"Don't Worry, Be Happy стала мировым хитом в 1988 году и получила три премии «Грэмми»."},
{"id":"q2355","text":"Как погиб John Lennon?","options":["В авиакатастрофе","В автокатастрофе","От болезни","Был застрелен поклонником"],"correctIndex":3,"difficulty":3,"genre":"rock","explanation":"John Lennon был застрелен Mark David Chapman возле своего дома в Нью-Йорке 8 декабря 1980 года."},
{"id":"q2356","text":"В каком году Calvin Harris выпустил дебютный альбом?","options":["2014","2013","1999","2007"],"correctIndex":3,"difficulty":2,"genre":"electronic","explanation":"Дебютный альбом Calvin Harris, I Created Disco, вышел в 2007 году."},
{"id":"q2357","text":"В каком году Lil Nas X прославился благодаря Old Town Road?","options":["2027","2019","2005","2020"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"Old Town Road стал вирусным хитом в 2019 году и надолго возглавил Billboard Hot 100."},
{"id":"q2358","text":"Сколько премий «Грэмми» получила группа Yes?","options":["8","1","6","2"],"correctIndex":1,"difficulty":2,"genre":"rock","explanation":"Yes получила одну премию «Грэмми» — за инструментальную композицию Cinema в 1985 году."},
{"id":"q2359","text":"Где был застрелен Tupac Shakur?","options":["В Нью-Йорке","В Лос-Анджелесе","В Чикаго","В Лас-Вегасе"],"correctIndex":3,"difficulty":3,"genre":"hiphop","explanation":"Tupac был застрелен в Лас-Вегасе в сентябре 1996 года, когда ему было 25 лет."},
{"id":"q2360","text":"Какую песню исполняет Sepultura?","options":["Roots Bloody Roots","You Really Got Me","The Drapery Falls","Moanin'"],"correctIndex":0,"difficulty":1,"genre":"metal","explanation":"Roots Bloody Roots — один из самых известных треков Sepultura с альбома Roots."}
]
'''

EN = r'''
[
{"id":"q2331","text":"Which album did AC/DC release in 1980?","options":["Highway to Hell","Back in Black","Let There Be Rock","Powerage"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"Back in Black was released in 1980 and became one of the best-selling albums in rock history."},
{"id":"q2332","text":"Who wrote and performed the jazz standard St. Thomas?","options":["Megadeth","Sonny Rollins","P!nk","Daft Punk"],"correctIndex":1,"difficulty":4,"genre":"jazz","explanation":"Sonny Rollins wrote St. Thomas and recorded it for his 1956 album Saxophone Colossus."},
{"id":"q2333","text":"Who performs the song So What?","options":["P!nk","Wiz Khalifa","Behemoth","Donna Summer"],"correctIndex":0,"difficulty":4,"genre":"pop","explanation":"So What is a P!nk hit released on her 2008 album Funhouse."},
{"id":"q2334","text":"Which band plays progressive metal?","options":["Lil Nas X","Bruno Mars","Paradise Lost","Fates Warning"],"correctIndex":3,"difficulty":4,"genre":"metal","explanation":"Fates Warning were among the pioneering bands of American progressive metal."},
{"id":"q2335","text":"Which song is performed by Tom Petty?","options":["Free Fallin'","You Really Got Me","Moanin'","The Drapery Falls"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Free Fallin' is one of Tom Petty's best-known solo songs, released in 1989."},
{"id":"q2336","text":"What role did Diana Ross have in The Supremes?","options":["Bassist","Drummer","Lead vocalist","Keyboardist"],"correctIndex":2,"difficulty":3,"genre":"pop","explanation":"Diana Ross was the lead vocalist of The Supremes before launching her solo career."},
{"id":"q2337","text":"Which album did Gojira release in 2016?","options":["Terra Incognita","The Way of All Flesh","Magma","Fortitude"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"Magma was released in 2016 and earned Gojira their first Grammy nominations."},
{"id":"q2338","text":"Which soundtrack did Vangelis release in 1981?","options":["Blade Runner","Chariots of Fire","1492: Conquest of Paradise","Antarctica"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Vangelis composed the score for Chariots of Fire, which earned him an Academy Award."},
{"id":"q2339","text":"Which song belongs to Iron Maiden?","options":["Porcelain","Balls to the Wall","Dunkelheit","The Trooper"],"correctIndex":3,"difficulty":1,"genre":"metal","explanation":"The Trooper is a famous Iron Maiden song from the album Piece of Mind."},
{"id":"q2340","text":"Which of these songs belongs to AC/DC?","options":["Highway to Hell","Leftism","Old Town Road","Superstition"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Highway to Hell is the title track of AC/DC's 1979 album."},
{"id":"q2341","text":"How long did Chris Martin take to write Yellow?","options":["10 minutes","One hour","One day","One week"],"correctIndex":0,"difficulty":3,"genre":"rock","explanation":"According to Chris Martin, he wrote Yellow in about 10 minutes."},
{"id":"q2342","text":"Which song is performed by Ricky Martin?","options":["The Drapery Falls","You Really Got Me","Livin' la Vida Loca","Moanin'"],"correctIndex":2,"difficulty":1,"genre":"pop","explanation":"Livin' la Vida Loca became one of Ricky Martin's biggest international hits in 1999."},
{"id":"q2343","text":"Which song did Run-D.M.C. record with Aerosmith?","options":["Superstition","Leftism","Walk This Way","Old Town Road"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Run-D.M.C. recorded a rap-rock version of Walk This Way with Aerosmith in 1986."},
{"id":"q2344","text":"Which album did Lionel Richie release in 1983?","options":["Time Out","Red Mecca","Can't Slow Down","Purpose"],"correctIndex":2,"difficulty":2,"genre":"pop","explanation":"Can't Slow Down became one of Lionel Richie's most successful albums and won the Grammy for Album of the Year."},
{"id":"q2345","text":"Which song was recorded by Kool & the Gang?","options":["September","Super Freak","Celebration","Stayin' Alive"],"correctIndex":2,"difficulty":3,"genre":"pop","explanation":"Celebration is one of Kool & the Gang's biggest hits, released in 1980."},
{"id":"q2346","text":"Which album did Run-D.M.C. release in 1986?","options":["Ellington at Newport","Raising Hell","Hurry Up, We're Dreaming","Fallen"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"Raising Hell became one of the most important albums in hip-hop history."},
{"id":"q2347","text":"Which song is performed by The White Stripes?","options":["The Drapery Falls","Seven Nation Army","Moanin'","You Really Got Me"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"Seven Nation Army is a famous song by The White Stripes from their album Elephant."},
{"id":"q2348","text":"What did Young Thug wear on the cover of his album Jeffery?","options":["A leather jacket","A tracksuit","A tuxedo","A dress"],"correctIndex":3,"difficulty":3,"genre":"hiphop","explanation":"On the cover of his 2016 mixtape Jeffery, Young Thug poses in a long dress by designer Alessandro Trincone."},
{"id":"q2349","text":"Which album did Wendy Carlos release in 1968?","options":["The Well-Tempered Synthesizer","Switched-On Bach","Sonic Seasonings","Beauty in the Beast"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Switched-On Bach was a groundbreaking electronic music album recorded using a Moog synthesizer."},
{"id":"q2350","text":"In what year did Judas Priest vocalist Rob Halford publicly come out?","options":["1985","1998","2005","2012"],"correctIndex":1,"difficulty":3,"genre":"metal","explanation":"Rob Halford publicly came out during an MTV interview in 1998."},
{"id":"q2351","text":"Who released the album Led Zeppelin IV?","options":["João Gilberto","Led Zeppelin","Carl Cox","The Rolling Stones"],"correctIndex":1,"difficulty":4,"genre":"rock","explanation":"Led Zeppelin IV is the fourth studio album by the British rock band Led Zeppelin, released in 1971."},
{"id":"q2352","text":"Which album did Jay-Z release in 2001?","options":["MONTERO","Moanin'","Only Built 4 Cuban Linx...","The Blueprint"],"correctIndex":3,"difficulty":2,"genre":"hiphop","explanation":"The Blueprint was released in 2001 and is considered one of Jay-Z's most important works."},
{"id":"q2353","text":"What is rapper Future's real name?","options":["Nayvadius DeMun Cash","Aubrey Graham","Donald Glover","Jermaine Cole"],"correctIndex":0,"difficulty":3,"genre":"hiphop","explanation":"Future's real name is Nayvadius DeMun Cash."},
{"id":"q2354","text":"Which song is performed by Bobby McFerrin?","options":["Don't Worry, Be Happy","You Really Got Me","Moanin'","The Drapery Falls"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"Don't Worry, Be Happy became a worldwide hit in 1988 and won three Grammy Awards."},
{"id":"q2355","text":"How did John Lennon die?","options":["In a plane crash","In a car accident","From an illness","Shot by a fan"],"correctIndex":3,"difficulty":3,"genre":"rock","explanation":"John Lennon was shot by Mark David Chapman outside his New York home on December 8, 1980."},
{"id":"q2356","text":"In what year did Calvin Harris release his debut album?","options":["2014","2013","1999","2007"],"correctIndex":3,"difficulty":2,"genre":"electronic","explanation":"Calvin Harris's debut album, I Created Disco, was released in 2007."},
{"id":"q2357","text":"In what year did Lil Nas X become famous with Old Town Road?","options":["2027","2019","2005","2020"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"Old Town Road became a viral hit in 2019 and spent a record-breaking run at the top of the Billboard Hot 100."},
{"id":"q2358","text":"How many Grammy Awards has Yes won?","options":["8","1","6","2"],"correctIndex":1,"difficulty":2,"genre":"rock","explanation":"Yes won one Grammy Award for the instrumental track Cinema in 1985."},
{"id":"q2359","text":"Where was Tupac Shakur shot?","options":["New York","Los Angeles","Chicago","Las Vegas"],"correctIndex":3,"difficulty":3,"genre":"hiphop","explanation":"Tupac was shot in Las Vegas in September 1996, at the age of 25."},
{"id":"q2360","text":"Which song is performed by Sepultura?","options":["Roots Bloody Roots","You Really Got Me","The Drapery Falls","Moanin'"],"correctIndex":0,"difficulty":1,"genre":"metal","explanation":"Roots Bloody Roots is one of Sepultura's best-known tracks, from the album Roots."}
]
'''


def apply(path, data_str, label):
    items = json.loads(data_str)
    assert len(items) == 30, f'{label}: expected 30, got {len(items)}'
    by_id = {it['id']: it for it in items}
    assert len(by_id) == 30, f'{label}: duplicate ids'
    for it in items:
        assert len(it['options']) == 4, f"{label} {it['id']}: not 4 options"
        assert 0 <= it['correctIndex'] <= 3, f"{label} {it['id']}: bad ci"
    data = json.load(open(path, encoding='utf-8'))
    existing = {q.get('id') for q in data['questions']}
    missing = [qid for qid in by_id if qid not in existing]
    assert not missing, f'{label}: ids not found {missing}'
    replaced = 0
    for i, q in enumerate(data['questions']):
        if q.get('id') in by_id:
            data['questions'][i] = by_id[q['id']]
            replaced += 1
    assert replaced == 30, f'{label}: replaced {replaced}'
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'{label}: replaced {replaced}, total {len(data["questions"])}')


apply('app/src/music/assets/questions-ru.json', RU, 'RU q2331-2360')
apply('app/src/music/assets/questions-en.json', EN, 'EN q2331-2360')
