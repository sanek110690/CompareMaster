import json

RU = r'''
[
{"id":"q2271","text":"Какой альбом Мадонна выпустила в 1984 году?","options":["Ray of Light","Like a Virgin","Music","Bedtime Stories"],"correctIndex":1,"difficulty":1,"genre":"pop","explanation":"Like a Virgin — второй студийный альбом Мадонны, выпущенный в 1984 году."},
{"id":"q2272","text":"Какой альбом помог Slayer прославиться в 1986 году?","options":["Show No Mercy","Seasons in the Abyss","Reign in Blood","South of Heaven"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"Reign in Blood считается одним из важнейших альбомов трэш-метала и укрепил репутацию Slayer."},
{"id":"q2273","text":"Какую песню исполняет Ludacris?","options":["Moanin'","The Drapery Falls","Move Bitch","You Really Got Me"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Move Bitch — хит Ludacris с альбома Word of Mouf."},
{"id":"q2274","text":"В каком году образовалась группа Lamb of God?","options":["2005","1991","1994","2007"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"Группа образовалась в 1994 году под названием Burn the Priest, а позднее стала известна как Lamb of God."},
{"id":"q2275","text":"Какой альбом Arch Enemy выпустили в 2003 году?","options":["Black Earth","Wages of Sin","Doomsday Machine","Anthems of Rebellion"],"correctIndex":3,"difficulty":2,"genre":"metal","explanation":"Anthems of Rebellion — пятый студийный альбом Arch Enemy, выпущенный в 2003 году."},
{"id":"q2276","text":"Кто записал альбом The Köln Concert?","options":["Thelonious Monk","Keith Jarrett","Chick Corea","Bill Evans"],"correctIndex":1,"difficulty":1,"genre":"jazz","explanation":"The Köln Concert — знаменитый сольный концертный альбом пианиста Кита Джарретта, записанный в 1975 году."},
{"id":"q2277","text":"Кто выпустил альбом Stripped?","options":["System of a Down","Chick Corea","Christina Aguilera","Muse"],"correctIndex":2,"difficulty":4,"genre":"pop","explanation":"Stripped — второй студийный альбом Кристины Агилеры, выпущенный в 2002 году."},
{"id":"q2278","text":"Какой альбом A Tribe Called Quest выпустили в 1993 году?","options":["Midnight Marauders","People's Instinctive Travels","The Low End Theory","Beats, Rhymes and Life"],"correctIndex":0,"difficulty":1,"genre":"hiphop","explanation":"Midnight Marauders — третий студийный альбом A Tribe Called Quest, выпущенный в 1993 году."},
{"id":"q2279","text":"Какой альбом Behemoth выпустили в 2014 году?","options":["Demigod","Evangelion","The Apostasy","The Satanist"],"correctIndex":3,"difficulty":2,"genre":"metal","explanation":"The Satanist вышел в 2014 году и стал одним из самых известных альбомов Behemoth."},
{"id":"q2280","text":"Какой альбом выпустила P!nk?","options":["Ellington at Newport","Hurry Up We're Dreaming","Funhouse","Fallen"],"correctIndex":2,"difficulty":2,"genre":"pop","explanation":"Funhouse — пятый студийный альбом P!nk, выпущенный в 2008 году."},
{"id":"q2281","text":"Из какой страны родом группа Lacuna Coil?","options":["Италия","Швеция","Германия","Финляндия"],"correctIndex":0,"difficulty":3,"genre":"metal","explanation":"Lacuna Coil — итальянская группа, известная сочетанием готик-метала и альтернативного метала."},
{"id":"q2282","text":"Какой альбом выпустил Sun Ra?","options":["Fallen","Ellington at Newport","Space Is the Place","Hurry Up We're Dreaming"],"correctIndex":2,"difficulty":2,"genre":"jazz","explanation":"Space Is the Place — альбом Sun Ra, выпущенный в 1973 году."},
{"id":"q2283","text":"Какой альбом записала группа Throbbing Gristle?","options":["Moanin'","Montero","Only Built 4 Cuban Linx...","20 Jazz Funk Greats"],"correctIndex":3,"difficulty":2,"genre":"electronic","explanation":"20 Jazz Funk Greats — экспериментальный альбом Throbbing Gristle, выпущенный в 1979 году."},
{"id":"q2284","text":"Кто выпустил альбом Tuesday Wonderland?","options":["Siouxsie and the Banshees","Esbjörn Svensson Trio","Diana Ross","Nelly"],"correctIndex":1,"difficulty":4,"genre":"jazz","explanation":"Tuesday Wonderland — альбом шведского джазового трио Esbjörn Svensson Trio, выпущенный в 2006 году."},
{"id":"q2285","text":"Какой альбом The Black Keys выпустили в 2010 году?","options":["Turn Blue","Brothers","El Camino","Let's Rock"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"Brothers вышел в 2010 году и стал важным коммерческим прорывом The Black Keys."},
{"id":"q2286","text":"Какая песня принадлежит Wu-Tang Clan?","options":["Balls to the Wall","Porcelain","C.R.E.A.M.","Dunkelheit"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"C.R.E.A.M. — одна из самых известных песен Wu-Tang Clan с дебютного альбома Enter the Wu-Tang (36 Chambers)."},
{"id":"q2287","text":"Какой альбом выпустил Van Morrison?","options":["Fallen","Moondance","Ellington at Newport","Hurry Up We're Dreaming"],"correctIndex":1,"difficulty":2,"genre":"rock","explanation":"Moondance — второй сольный студийный альбом Van Morrison, выпущенный в 1970 году."},
{"id":"q2288","text":"Какой альбом выпустил Pat Metheny?","options":["Hurry Up We're Dreaming","Fallen","Ellington at Newport","Bright Size Life"],"correctIndex":3,"difficulty":2,"genre":"jazz","explanation":"Bright Size Life — дебютный альбом Пэта Метини, выпущенный в 1976 году."},
{"id":"q2289","text":"Какой альбом Bone Thugs-n-Harmony выпустили в 1996 году?","options":["The Art of War","BTNHResurrection","Thug World Order","E. 1999 Eternal"],"correctIndex":0,"difficulty":1,"genre":"hiphop","explanation":"The Art of War — двойной альбом Bone Thugs-n-Harmony, выпущенный в 1997 году."},
{"id":"q2290","text":"Из какой страны родом Dimmu Borgir?","options":["Норвегия","Швеция","Финляндия","Исландия"],"correctIndex":0,"difficulty":3,"genre":"metal","explanation":"Dimmu Borgir — норвежская группа, известная симфоническим блэк-металом."},
{"id":"q2291","text":"Сколько премий «Грэмми» получил Bruno Mars?","options":["14","16","10","11"],"correctIndex":1,"difficulty":2,"genre":"pop","explanation":"По состоянию на 2026 год Bruno Mars получил 16 премий «Грэмми»."},
{"id":"q2292","text":"В каком году образовалась группа Tool?","options":["1991","2007","2005","1990"],"correctIndex":3,"difficulty":2,"genre":"metal","explanation":"Tool образовалась в 1990 году в Лос-Анджелесе."},
{"id":"q2293","text":"В каком году началась музыкальная карьера Snoop Dogg?","options":["1981","1995","1992","1997"],"correctIndex":2,"difficulty":2,"genre":"hiphop","explanation":"Snoop Dogg дебютировал на записи Deep Cover вместе с Dr. Dre в 1992 году."},
{"id":"q2294","text":"Кто записывает студийную музыку проекта Tame Impala?","options":["Джей Рок","Кевин Паркер","Дэйв Грол","Джек Уайт"],"correctIndex":1,"difficulty":3,"genre":"rock","explanation":"Tame Impala — студийный проект Кевина Паркера, который сам записывает и исполняет большинство партий."},
{"id":"q2295","text":"Какую песню исполняет Slayer?","options":["The Drapery Falls","Raining Blood","Moanin'","You Really Got Me"],"correctIndex":1,"difficulty":1,"genre":"metal","explanation":"Raining Blood — знаменитая песня Slayer с альбома Reign in Blood."},
{"id":"q2296","text":"Сколько лет было Шер, когда она получила «Оскар»?","options":["30","41","50","60"],"correctIndex":1,"difficulty":3,"genre":"pop","explanation":"Шер получила «Оскар» за роль в фильме «Власть луны» в 1988 году, когда ей был 41 год."},
{"id":"q2297","text":"В каком десятилетии Earth, Wind & Fire выпустили альбом That's the Way of the World?","options":["1980-е","1970-е","1990-е","1960-е"],"correctIndex":1,"difficulty":1,"genre":"pop","explanation":"Альбом That's the Way of the World вышел в 1975 году."},
{"id":"q2298","text":"Какая песня принадлежит The Black Keys?","options":["Porcelain","Dunkelheit","Lonely Boy","Balls to the Wall"],"correctIndex":2,"difficulty":1,"genre":"rock","explanation":"Lonely Boy — хит The Black Keys с альбома El Camino."},
{"id":"q2299","text":"Какой альбом выпустила Fleetwood Mac?","options":["Moanin'","Only Built 4 Cuban Linx...","Rumours","Montero"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"Rumours — один из самых успешных альбомов Fleetwood Mac, выпущенный в 1977 году."},
{"id":"q2300","text":"Сколько премий «Грэмми» получила группа Foo Fighters?","options":["10","6","15","18"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"По состоянию на 2026 год Foo Fighters получили 15 премий «Грэмми»."}
]
'''

EN = r'''
[
{"id":"q2271","text":"Which Madonna album was released in 1984?","options":["Ray of Light","Like a Virgin","Music","Bedtime Stories"],"correctIndex":1,"difficulty":1,"genre":"pop","explanation":"Like a Virgin is Madonna's second studio album, released in 1984."},
{"id":"q2272","text":"Which 1986 album helped Slayer become famous?","options":["Show No Mercy","Seasons in the Abyss","Reign in Blood","South of Heaven"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"Reign in Blood is considered one of the most important thrash metal albums and cemented Slayer's reputation."},
{"id":"q2273","text":"Which song is performed by Ludacris?","options":["Moanin'","The Drapery Falls","Move Bitch","You Really Got Me"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Move Bitch is a Ludacris hit from the album Word of Mouf."},
{"id":"q2274","text":"In what year was Lamb of God formed?","options":["2005","1991","1994","2007"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"The band formed in 1994 as Burn the Priest and later became known as Lamb of God."},
{"id":"q2275","text":"Which album did Arch Enemy release in 2003?","options":["Black Earth","Wages of Sin","Doomsday Machine","Anthems of Rebellion"],"correctIndex":3,"difficulty":2,"genre":"metal","explanation":"Anthems of Rebellion is Arch Enemy's fifth studio album, released in 2003."},
{"id":"q2276","text":"Who recorded the album The Köln Concert?","options":["Thelonious Monk","Keith Jarrett","Chick Corea","Bill Evans"],"correctIndex":1,"difficulty":1,"genre":"jazz","explanation":"The Köln Concert is a famous solo live album by pianist Keith Jarrett, recorded in 1975."},
{"id":"q2277","text":"Who released the album Stripped?","options":["System of a Down","Chick Corea","Christina Aguilera","Muse"],"correctIndex":2,"difficulty":4,"genre":"pop","explanation":"Stripped is Christina Aguilera's second studio album, released in 2002."},
{"id":"q2278","text":"Which album did A Tribe Called Quest release in 1993?","options":["Midnight Marauders","People's Instinctive Travels","The Low End Theory","Beats, Rhymes and Life"],"correctIndex":0,"difficulty":1,"genre":"hiphop","explanation":"Midnight Marauders is A Tribe Called Quest's third studio album, released in 1993."},
{"id":"q2279","text":"Which album did Behemoth release in 2014?","options":["Demigod","Evangelion","The Apostasy","The Satanist"],"correctIndex":3,"difficulty":2,"genre":"metal","explanation":"The Satanist was released in 2014 and became one of Behemoth's best-known albums."},
{"id":"q2280","text":"Which album was released by P!nk?","options":["Ellington at Newport","Hurry Up We're Dreaming","Funhouse","Fallen"],"correctIndex":2,"difficulty":2,"genre":"pop","explanation":"Funhouse is P!nk's fifth studio album, released in 2008."},
{"id":"q2281","text":"Which country is Lacuna Coil from?","options":["Italy","Sweden","Germany","Finland"],"correctIndex":0,"difficulty":3,"genre":"metal","explanation":"Lacuna Coil is an Italian band known for its blend of gothic and alternative metal."},
{"id":"q2282","text":"Which album was released by Sun Ra?","options":["Fallen","Ellington at Newport","Space Is the Place","Hurry Up We're Dreaming"],"correctIndex":2,"difficulty":2,"genre":"jazz","explanation":"Space Is the Place is a Sun Ra album released in 1973."},
{"id":"q2283","text":"Which album was recorded by Throbbing Gristle?","options":["Moanin'","Montero","Only Built 4 Cuban Linx...","20 Jazz Funk Greats"],"correctIndex":3,"difficulty":2,"genre":"electronic","explanation":"20 Jazz Funk Greats is an experimental album by Throbbing Gristle, released in 1979."},
{"id":"q2284","text":"Who released the album Tuesday Wonderland?","options":["Siouxsie and the Banshees","Esbjörn Svensson Trio","Diana Ross","Nelly"],"correctIndex":1,"difficulty":4,"genre":"jazz","explanation":"Tuesday Wonderland is an album by Swedish jazz trio Esbjörn Svensson Trio, released in 2006."},
{"id":"q2285","text":"Which album did The Black Keys release in 2010?","options":["Turn Blue","Brothers","El Camino","Let's Rock"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"Brothers was released in 2010 and became an important commercial breakthrough for The Black Keys."},
{"id":"q2286","text":"Which song belongs to Wu-Tang Clan?","options":["Balls to the Wall","Porcelain","C.R.E.A.M.","Dunkelheit"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"C.R.E.A.M. is one of Wu-Tang Clan's best-known songs, from their debut album Enter the Wu-Tang (36 Chambers)."},
{"id":"q2287","text":"Which album was released by Van Morrison?","options":["Fallen","Moondance","Ellington at Newport","Hurry Up We're Dreaming"],"correctIndex":1,"difficulty":2,"genre":"rock","explanation":"Moondance is Van Morrison's second solo studio album, released in 1970."},
{"id":"q2288","text":"Which album was released by Pat Metheny?","options":["Hurry Up We're Dreaming","Fallen","Ellington at Newport","Bright Size Life"],"correctIndex":3,"difficulty":2,"genre":"jazz","explanation":"Bright Size Life is Pat Metheny's debut album, released in 1976."},
{"id":"q2289","text":"Which album helped Bone Thugs-n-Harmony become famous?","options":["E. 1999 Eternal","BTNHResurrection","Thug World Order","The Art of War"],"correctIndex":0,"difficulty":1,"genre":"hiphop","explanation":"E. 1999 Eternal was released in 1995 and brought Bone Thugs-n-Harmony major commercial success."},
{"id":"q2290","text":"Which country is Dimmu Borgir from?","options":["Norway","Sweden","Finland","Iceland"],"correctIndex":0,"difficulty":3,"genre":"metal","explanation":"Dimmu Borgir is a Norwegian band known for symphonic black metal."},
{"id":"q2291","text":"How many Grammy Awards has Bruno Mars won?","options":["14","16","10","11"],"correctIndex":1,"difficulty":2,"genre":"pop","explanation":"Bruno Mars has won 16 Grammy Awards as of 2026."},
{"id":"q2292","text":"In what year was Tool formed?","options":["1991","2007","2005","1990"],"correctIndex":3,"difficulty":2,"genre":"metal","explanation":"Tool was formed in Los Angeles in 1990."},
{"id":"q2293","text":"In what year did Snoop Dogg's music career begin?","options":["1981","1995","1992","1997"],"correctIndex":2,"difficulty":2,"genre":"hiphop","explanation":"Snoop Dogg made his recording debut on Deep Cover with Dr. Dre in 1992."},
{"id":"q2294","text":"Who records the studio music for Tame Impala?","options":["Jay Rock","Kevin Parker","Dave Grohl","Jack White"],"correctIndex":1,"difficulty":3,"genre":"rock","explanation":"Tame Impala is Kevin Parker's studio project; he records and performs most of the parts himself."},
{"id":"q2295","text":"Which song is performed by Slayer?","options":["The Drapery Falls","Raining Blood","Moanin'","You Really Got Me"],"correctIndex":1,"difficulty":1,"genre":"metal","explanation":"Raining Blood is a famous Slayer song from the album Reign in Blood."},
{"id":"q2296","text":"How old was Cher when she won an Oscar?","options":["30","41","50","60"],"correctIndex":1,"difficulty":3,"genre":"pop","explanation":"Cher won the Academy Award for Moonstruck in 1988, at the age of 41."},
{"id":"q2297","text":"In which decade did Earth, Wind & Fire release That's the Way of the World?","options":["1980s","1970s","1990s","1960s"],"correctIndex":1,"difficulty":1,"genre":"pop","explanation":"That's the Way of the World was released in 1975."},
{"id":"q2298","text":"Which song belongs to The Black Keys?","options":["Porcelain","Dunkelheit","Lonely Boy","Balls to the Wall"],"correctIndex":2,"difficulty":1,"genre":"rock","explanation":"Lonely Boy is a hit by The Black Keys from their album El Camino."},
{"id":"q2299","text":"Which album was released by Fleetwood Mac?","options":["Moanin'","Only Built 4 Cuban Linx...","Rumours","Montero"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"Rumours is one of Fleetwood Mac's most successful albums, released in 1977."},
{"id":"q2300","text":"How many Grammy Awards has Foo Fighters won?","options":["10","6","15","18"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"Foo Fighters have won 15 Grammy Awards as of 2026."}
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


apply('app/src/music/assets/questions-ru.json', RU, 'RU q2271-2300')
apply('app/src/music/assets/questions-en.json', EN, 'EN q2271-2300')