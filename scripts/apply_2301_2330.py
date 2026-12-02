import json

RU = r'''
[
{"id":"q2301","text":"Какая песня принесла Рики Мартину мировую известность в 1999 году?","options":["Livin' la Vida Loca","La Bamba","Bailamos","Hero"],"correctIndex":0,"difficulty":1,"genre":"pop","explanation":"Livin' la Vida Loca стала международным хитом и вывела Рики Мартина на вершину мировой поп-сцены."},
{"id":"q2302","text":"В каком году образовался дуэт Orbital?","options":["1997","1995","1981","1989"],"correctIndex":3,"difficulty":2,"genre":"electronic","explanation":"Братья Фил и Пол Хартнолл создали Orbital в 1989 году."},
{"id":"q2303","text":"Какую песню исполняет Billy Joel?","options":["You Really Got Me","The Drapery Falls","Moanin'","Piano Man"],"correctIndex":3,"difficulty":1,"genre":"pop","explanation":"Piano Man — одна из самых известных песен Billy Joel, выпущенная в 1973 году."},
{"id":"q2304","text":"О чём рассказывает песня Strange Fruit в исполнении Billie Holiday?","options":["О войне","О любви","О линчевании","О свободе"],"correctIndex":2,"difficulty":3,"genre":"jazz","explanation":"Strange Fruit — протестная песня, осуждающая расистские линчевания афроамериканцев в США."},
{"id":"q2305","text":"Какая из этих песен принадлежит Massive Attack?","options":["Old Town Road","Teardrop","Leftism","Superstition"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Teardrop — песня Massive Attack с альбома Mezzanine."},
{"id":"q2306","text":"Какой альбом Al Jarreau выпустил в 1981 году?","options":["Breakin' Away","Glow","Jarreau","Heaven and Earth"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"Breakin' Away вышел в 1981 году и стал одним из самых успешных альбомов Al Jarreau."},
{"id":"q2307","text":"Какую группу основал гитарист John McLaughlin?","options":["Mahavishnu Orchestra","Weather Report","Return to Forever","Soft Machine"],"correctIndex":0,"difficulty":3,"genre":"jazz","explanation":"John McLaughlin основал Mahavishnu Orchestra в 1971 году."},
{"id":"q2308","text":"Какой альбом U2 выпустили в 1987 году?","options":["War","The Joshua Tree","Achtung Baby","Pop"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"The Joshua Tree вышел в 1987 году и стал одним из самых успешных альбомов U2."},
{"id":"q2309","text":"Какую песню Bob Dylan прославила в исполнении The Byrds?","options":["Turn! Turn! Turn!","Mr. Tambourine Man","California Dreamin'","Eight Miles High"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"The Byrds записали знаменитую рок-версию песни Mr. Tambourine Man в 1965 году."},
{"id":"q2310","text":"Какой альбом принёс Iron Maiden международную известность в 1982 году?","options":["Powerslave","Piece of Mind","The Number of the Beast","Seventh Son of a Seventh Son"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"The Number of the Beast стал важным прорывом Iron Maiden и первым альбомом группы, возглавившим британский чарт."},
{"id":"q2311","text":"Какой альбом LL Cool J выпустил в 1985 году?","options":["Mama Said Knock You Out","Mr. Smith","Radio","Bigger and Deffer"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Radio — дебютный альбом LL Cool J, выпущенный в 1985 году."},
{"id":"q2312","text":"Какой альбом Underworld выпустили в 1994 году?","options":["Second Toughest in the Infants","Dubnobasswithmyheadman","Beaucoup Fish","Oblivion with Bells"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Dubnobasswithmyheadman вышел в 1994 году и стал важной работой в развитии электронной музыки."},
{"id":"q2313","text":"Какая песня принадлежит The Cure?","options":["Balls to the Wall","Porcelain","Boys Don't Cry","Dunkelheit"],"correctIndex":2,"difficulty":1,"genre":"rock","explanation":"Boys Don't Cry — одна из ранних известных песен The Cure, выпущенная в 1979 году."},
{"id":"q2314","text":"Где саксофонист Sonny Rollins практиковался во время творческого перерыва?","options":["На мосту Williamsburg Bridge","В метро","В аэропорту","На стадионе"],"correctIndex":0,"difficulty":3,"genre":"jazz","explanation":"В 1959–1961 годах Rollins регулярно играл на саксофоне на Williamsburg Bridge в Нью-Йорке."},
{"id":"q2315","text":"Сколько премий «Грэмми» получил Phil Collins?","options":["4","8","12","6"],"correctIndex":1,"difficulty":2,"genre":"pop","explanation":"Phil Collins получил 8 премий «Грэмми» за сольную карьеру."},
{"id":"q2316","text":"Как зовут Childish Gambino в обычной жизни?","options":["Donald Glover","Kendrick Lamar","Donald Faison","Tyler Okonma"],"correctIndex":0,"difficulty":3,"genre":"hiphop","explanation":"Childish Gambino — музыкальный псевдоним актёра и музыканта Donald Glover."},
{"id":"q2317","text":"Какой альбом Ludacris выпустил в 2003 году?","options":["The Red Light District","Release Therapy","Chicken-n-Beer","Theater of the Mind"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Chicken-n-Beer — третий студийный альбом Ludacris, выпущенный в 2003 году."},
{"id":"q2318","text":"Какую песню записали The Doobie Brothers?","options":["Long Train Runnin'","What a Fool Believes","Africa","Piano Man"],"correctIndex":1,"difficulty":3,"genre":"rock","explanation":"What a Fool Believes стала хитом The Doobie Brothers и получила премию «Грэмми» за запись года."},
{"id":"q2319","text":"Какой альбом The Prodigy выпустили в 1997 году?","options":["The Fat of the Land","Music for the Jilted Generation","Always Outnumbered, Never Outgunned","Invaders Must Die"],"correctIndex":0,"difficulty":1,"genre":"electronic","explanation":"The Fat of the Land вышел в 1997 году и возглавил чарты во многих странах."},
{"id":"q2320","text":"Кто исполняет песню Old Town Road?","options":["Lil Nas X","Barry White","Miles Davis","Eagles"],"correctIndex":0,"difficulty":4,"genre":"hiphop","explanation":"Old Town Road — хит Lil Nas X, ставший мировым феноменом в 2019 году."},
{"id":"q2321","text":"Сколько участников сейчас в Depeche Mode?","options":["9","2","7","4"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"После смерти Энди Флетчера в 2022 году в составе Depeche Mode остались Dave Gahan и Martin Gore."},
{"id":"q2322","text":"Сколько премий «Грэмми» получил John Lennon?","options":["7","17","4","10"],"correctIndex":0,"difficulty":2,"genre":"rock","explanation":"По данным Recording Academy, John Lennon получил 7 премий «Грэмми», включая награды в составе The Beatles."},
{"id":"q2323","text":"Какой альбом Céline Dion выпустила в 1995 году?","options":["Falling into You","Let's Talk About Love","Unison","D'eux"],"correctIndex":3,"difficulty":2,"genre":"pop","explanation":"D'eux вышел в 1995 году и стал самым продаваемым франкоязычным альбомом в истории."},
{"id":"q2324","text":"Сколько премий «Грэмми» получила Megan Thee Stallion?","options":["8","3","2","4"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"Megan Thee Stallion получила 3 премии «Грэмми»."},
{"id":"q2325","text":"Сколько премий «Грэмми» получил Al Jarreau?","options":["4","7","6","10"],"correctIndex":2,"difficulty":3,"genre":"jazz","explanation":"В профиле Recording Academy у Al Jarreau указано 6 побед."},
{"id":"q2326","text":"Какая из этих песен принадлежит Iron Maiden?","options":["Superstition","Leftism","The Trooper","Old Town Road"],"correctIndex":2,"difficulty":1,"genre":"metal","explanation":"The Trooper — известная песня Iron Maiden с альбома Piece of Mind."},
{"id":"q2327","text":"Какая песня Toto возглавила Billboard Hot 100 в 1983 году?","options":["Rosanna","Hold the Line","I'll Be Over You","Africa"],"correctIndex":3,"difficulty":3,"genre":"rock","explanation":"Africa стала первым и единственным синглом Toto, возглавившим Billboard Hot 100."},
{"id":"q2328","text":"В каком возрасте погиб The Notorious B.I.G.?","options":["16","24","31","12"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"The Notorious B.I.G. погиб в 1997 году в возрасте 24 лет."},
{"id":"q2329","text":"В каком году Shakira совершила международный прорыв на англоязычном рынке?","options":["2001","2015","2008","2000"],"correctIndex":0,"difficulty":2,"genre":"pop","explanation":"Альбом Laundry Service вышел в 2001 году и помог Shakira добиться большого успеха на англоязычном рынке."},
{"id":"q2330","text":"Какой альбом выпустила Queens of the Stone Age?","options":["Red Mecca","Time Out","Purpose","Songs for the Deaf"],"correctIndex":3,"difficulty":2,"genre":"rock","explanation":"Songs for the Deaf — третий студийный альбом Queens of the Stone Age, выпущенный в 2002 году."}
]
'''

EN = r'''
[
{"id":"q2301","text":"Which song brought Ricky Martin worldwide fame in 1999?","options":["Livin' la Vida Loca","La Bamba","Bailamos","Hero"],"correctIndex":0,"difficulty":1,"genre":"pop","explanation":"Livin' la Vida Loca became an international hit and made Ricky Martin a global pop star."},
{"id":"q2302","text":"In what year was the duo Orbital formed?","options":["1997","1995","1981","1989"],"correctIndex":3,"difficulty":2,"genre":"electronic","explanation":"Brothers Phil and Paul Hartnoll formed Orbital in 1989."},
{"id":"q2303","text":"Which song is performed by Billy Joel?","options":["You Really Got Me","The Drapery Falls","Moanin'","Piano Man"],"correctIndex":3,"difficulty":1,"genre":"pop","explanation":"Piano Man is one of Billy Joel's best-known songs, released in 1973."},
{"id":"q2304","text":"What is Billie Holiday's song Strange Fruit about?","options":["War","Love","Lynching","Freedom"],"correctIndex":2,"difficulty":3,"genre":"jazz","explanation":"Strange Fruit is a protest song condemning the racist lynching of African Americans in the United States."},
{"id":"q2305","text":"Which of these songs belongs to Massive Attack?","options":["Old Town Road","Teardrop","Leftism","Superstition"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Teardrop is a Massive Attack song from the album Mezzanine."},
{"id":"q2306","text":"Which album did Al Jarreau release in 1981?","options":["Breakin' Away","Glow","Jarreau","Heaven and Earth"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"Breakin' Away was released in 1981 and became one of Al Jarreau's most successful albums."},
{"id":"q2307","text":"Which band was founded by guitarist John McLaughlin?","options":["Mahavishnu Orchestra","Weather Report","Return to Forever","Soft Machine"],"correctIndex":0,"difficulty":3,"genre":"jazz","explanation":"John McLaughlin founded Mahavishnu Orchestra in 1971."},
{"id":"q2308","text":"Which album did U2 release in 1987?","options":["War","The Joshua Tree","Achtung Baby","Pop"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"The Joshua Tree was released in 1987 and became one of U2's most successful albums."},
{"id":"q2309","text":"Which Bob Dylan song became famous in The Byrds' version?","options":["Turn! Turn! Turn!","Mr. Tambourine Man","California Dreamin'","Eight Miles High"],"correctIndex":1,"difficulty":1,"genre":"rock","explanation":"The Byrds recorded their famous rock version of Mr. Tambourine Man in 1965."},
{"id":"q2310","text":"Which 1982 album brought Iron Maiden international recognition?","options":["Powerslave","Piece of Mind","The Number of the Beast","Seventh Son of a Seventh Son"],"correctIndex":2,"difficulty":2,"genre":"metal","explanation":"The Number of the Beast was a major breakthrough for Iron Maiden and their first album to top the UK chart."},
{"id":"q2311","text":"Which album did LL Cool J release in 1985?","options":["Mama Said Knock You Out","Mr. Smith","Radio","Bigger and Deffer"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Radio is LL Cool J's debut album, released in 1985."},
{"id":"q2312","text":"Which album did Underworld release in 1994?","options":["Second Toughest in the Infants","Dubnobasswithmyheadman","Beaucoup Fish","Oblivion with Bells"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Dubnobasswithmyheadman was released in 1994 and became an influential work in electronic music."},
{"id":"q2313","text":"Which song belongs to The Cure?","options":["Balls to the Wall","Porcelain","Boys Don't Cry","Dunkelheit"],"correctIndex":2,"difficulty":1,"genre":"rock","explanation":"Boys Don't Cry is one of The Cure's early well-known songs, released in 1979."},
{"id":"q2314","text":"Where did saxophonist Sonny Rollins practice during his musical hiatus?","options":["Williamsburg Bridge","A subway station","An airport","A stadium"],"correctIndex":0,"difficulty":3,"genre":"jazz","explanation":"From 1959 to 1961, Rollins regularly practiced saxophone on New York City's Williamsburg Bridge."},
{"id":"q2315","text":"How many Grammy Awards has Phil Collins won?","options":["4","8","12","6"],"correctIndex":1,"difficulty":2,"genre":"pop","explanation":"Phil Collins has won eight Grammy Awards during his solo career."},
{"id":"q2316","text":"What is Childish Gambino's real name?","options":["Donald Glover","Kendrick Lamar","Donald Faison","Tyler Okonma"],"correctIndex":0,"difficulty":3,"genre":"hiphop","explanation":"Childish Gambino is the musical stage name of actor and musician Donald Glover."},
{"id":"q2317","text":"Which album did Ludacris release in 2003?","options":["The Red Light District","Release Therapy","Chicken-n-Beer","Theater of the Mind"],"correctIndex":2,"difficulty":1,"genre":"hiphop","explanation":"Chicken-n-Beer is Ludacris's third studio album, released in 2003."},
{"id":"q2318","text":"Which song was recorded by The Doobie Brothers?","options":["Long Train Runnin'","What a Fool Believes","Africa","Piano Man"],"correctIndex":1,"difficulty":3,"genre":"rock","explanation":"What a Fool Believes became a hit for The Doobie Brothers and won the Grammy for Record of the Year."},
{"id":"q2319","text":"Which album did The Prodigy release in 1997?","options":["The Fat of the Land","Music for the Jilted Generation","Always Outnumbered, Never Outgunned","Invaders Must Die"],"correctIndex":0,"difficulty":1,"genre":"electronic","explanation":"The Fat of the Land was released in 1997 and topped charts in many countries."},
{"id":"q2320","text":"Who performs Old Town Road?","options":["Lil Nas X","Barry White","Miles Davis","Eagles"],"correctIndex":0,"difficulty":4,"genre":"hiphop","explanation":"Old Town Road is a hit by Lil Nas X that became a global phenomenon in 2019."},
{"id":"q2321","text":"How many members are currently in Depeche Mode?","options":["9","2","7","4"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"After Andy Fletcher's death in 2022, Depeche Mode continued as a duo with Dave Gahan and Martin Gore."},
{"id":"q2322","text":"How many Grammy Awards has John Lennon won?","options":["7","17","4","10"],"correctIndex":0,"difficulty":2,"genre":"rock","explanation":"According to the Recording Academy, John Lennon has won seven Grammy Awards, including awards with The Beatles."},
{"id":"q2323","text":"Which album did Céline Dion release in 1995?","options":["Falling into You","Let's Talk About Love","Unison","D'eux"],"correctIndex":3,"difficulty":2,"genre":"pop","explanation":"D'eux was released in 1995 and became the best-selling French-language album in history."},
{"id":"q2324","text":"How many Grammy Awards has Megan Thee Stallion won?","options":["8","3","2","4"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"Megan Thee Stallion has won three Grammy Awards."},
{"id":"q2325","text":"How many Grammy Awards has Al Jarreau won?","options":["4","7","6","10"],"correctIndex":2,"difficulty":3,"genre":"jazz","explanation":"The Recording Academy lists six Grammy wins for Al Jarreau."},
{"id":"q2326","text":"Which of these songs belongs to Iron Maiden?","options":["Superstition","Leftism","The Trooper","Old Town Road"],"correctIndex":2,"difficulty":1,"genre":"metal","explanation":"The Trooper is a famous Iron Maiden song from the album Piece of Mind."},
{"id":"q2327","text":"Which Toto song topped the Billboard Hot 100 in 1983?","options":["Rosanna","Hold the Line","I'll Be Over You","Africa"],"correctIndex":3,"difficulty":3,"genre":"rock","explanation":"Africa became Toto's first and only single to top the Billboard Hot 100."},
{"id":"q2328","text":"How old was The Notorious B.I.G. when he was killed?","options":["16","24","31","12"],"correctIndex":1,"difficulty":2,"genre":"hiphop","explanation":"The Notorious B.I.G. was killed in 1997 at the age of 24."},
{"id":"q2329","text":"In what year did Shakira break through in the English-language market?","options":["2001","2015","2008","2000"],"correctIndex":0,"difficulty":2,"genre":"pop","explanation":"The album Laundry Service was released in 2001 and helped Shakira achieve major success in the English-speaking market."},
{"id":"q2330","text":"Which album belongs to Queens of the Stone Age?","options":["Red Mecca","Time Out","Purpose","Songs for the Deaf"],"correctIndex":3,"difficulty":2,"genre":"rock","explanation":"Songs for the Deaf is the third studio album by Queens of the Stone Age, released in 2002."}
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


apply('app/src/music/assets/questions-ru.json', RU, 'RU q2301-2330')
apply('app/src/music/assets/questions-en.json', EN, 'EN q2301-2330')
