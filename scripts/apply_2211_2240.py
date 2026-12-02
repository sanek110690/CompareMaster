import json

RU = r'''
[
  {"id": "q2211", "text": "В каком возрасте умер Чарли Паркер?", "options": ["22 года", "35 лет", "32 года", "34 года"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "Чарли Паркер умер в возрасте 34 лет в 1955 году."},
  {"id": "q2212", "text": "Какой сольный альбом Стинга вышел в 1985 году?", "options": ["Ten Summoner's Tales", "Brand New Day", "The Dream of the Blue Turtles", "The Soul Cages"], "correctIndex": 2, "difficulty": 2, "genre": "rock", "explanation": "The Dream of the Blue Turtles — дебютный сольный альбом Стинга, выпущенный в 1985 году."},
  {"id": "q2213", "text": "Кто выпустил альбом Dig Your Own Hole?", "options": ["Ян Гарбарек", "The Chemical Brothers", "Orbital", "The Strokes"], "correctIndex": 1, "difficulty": 4, "genre": "electronic", "explanation": "Dig Your Own Hole — второй студийный альбом The Chemical Brothers, выпущенный в 1997 году."},
  {"id": "q2214", "text": "Какую композицию записывал Чет Бейкер?", "options": ["Leftism", "My Funny Valentine", "Superstition", "Old Town Road"], "correctIndex": 1, "difficulty": 1, "genre": "jazz", "explanation": "Чет Бейкер известен своей джазовой версией стандарта My Funny Valentine."},
  {"id": "q2215", "text": "В каком году вышел первый международный хит Рианны?", "options": ["2011", "2009", "2005", "1995"], "correctIndex": 2, "difficulty": 2, "genre": "pop", "explanation": "Песня Pon de Replay стала первым международным хитом Рианны в 2005 году."},
  {"id": "q2216", "text": "Сколько премий «Грэмми» получил Херби Хэнкок?", "options": ["14", "15", "10", "16"], "correctIndex": 0, "difficulty": 2, "genre": "jazz", "explanation": "По состоянию на 2026 год Херби Хэнкок получил 14 премий «Грэмми»."},
  {"id": "q2217", "text": "Кто выпустил альбом Speakerboxxx?", "options": ["U2", "Within Temptation", "Outkast", "Wintersun"], "correctIndex": 2, "difficulty": 4, "genre": "hiphop", "explanation": "Speakerboxxx — часть двойного альбома Speakerboxxx/The Love Below группы Outkast."},
  {"id": "q2218", "text": "На каком языке преимущественно поёт Rammstein?", "options": ["Немецком", "Английском", "Шведском", "Финском"], "correctIndex": 0, "difficulty": 3, "genre": "metal", "explanation": "Большинство песен Rammstein исполнено на немецком языке."},
  {"id": "q2219", "text": "Какая песня принадлежит Gojira?", "options": ["Silvera", "Dunkelheit", "Porcelain", "Balls to the Wall"], "correctIndex": 0, "difficulty": 1, "genre": "metal", "explanation": "Silvera — песня французской метал-группы Gojira с альбома Magma."},
  {"id": "q2220", "text": "Сколько участников в нынешнем составе Iron Maiden?", "options": ["7", "11", "8", "6"], "correctIndex": 3, "difficulty": 1, "genre": "metal", "explanation": "В составе Iron Maiden шесть музыкантов."},
  {"id": "q2221", "text": "Какой трек Marshmello вышел в 2016 году?", "options": ["Alone", "Happier", "Silence", "Wolves"], "correctIndex": 0, "difficulty": 1, "genre": "electronic", "explanation": "Alone вышел в 2016 году и помог Marshmello привлечь широкое внимание."},
  {"id": "q2222", "text": "Какая песня помогла прославиться Билли Холидей?", "options": ["God Bless the Child", "Strange Fruit", "All of Me", "Lover Man"], "correctIndex": 1, "difficulty": 2, "genre": "jazz", "explanation": "Запись Strange Fruit 1939 года стала одной из самых известных в карьере Билли Холидей."},
  {"id": "q2223", "text": "Какой альбом Херби Хэнкока вышел в 1973 году?", "options": ["Kind of Blue", "Time Out", "Head Hunters", "Blue Train"], "correctIndex": 2, "difficulty": 3, "genre": "jazz", "explanation": "Head Hunters — влиятельный джаз-фьюжн-альбом Херби Хэнкока, выпущенный в 1973 году."},
  {"id": "q2224", "text": "Какой альбом выпустила Pantera?", "options": ["Ellington at Newport", "Fallen", "Cowboys from Hell", "Hurry Up We're Dreaming"], "correctIndex": 2, "difficulty": 2, "genre": "metal", "explanation": "Cowboys from Hell — альбом Pantera, выпущенный в 1990 году."},
  {"id": "q2225", "text": "Какой альбом принадлежит Tool?", "options": ["Lateralus", "Time Out", "Purpose", "Red Mecca"], "correctIndex": 0, "difficulty": 2, "genre": "metal", "explanation": "Lateralus — третий студийный альбом американской группы Tool."},
  {"id": "q2226", "text": "Какую песню исполняет Mobb Deep?", "options": ["You Really Got Me", "The Drapery Falls", "Moanin'", "Shook Ones, Pt. II"], "correctIndex": 3, "difficulty": 1, "genre": "hiphop", "explanation": "Shook Ones, Pt. II — одна из самых известных песен хип-хоп-дуэта Mobb Deep."},
  {"id": "q2227", "text": "Кто первым выпустил песню Proud Mary?", "options": ["Creedence Clearwater Revival", "Greta Van Fleet", "Kanye West", "Pearl Jam"], "correctIndex": 0, "difficulty": 4, "genre": "rock", "explanation": "Proud Mary впервые выпустила группа Creedence Clearwater Revival в 1969 году."},
  {"id": "q2228", "text": "Кто исполняет песню Walk?", "options": ["Kanye West", "Pantera", "Sabaton", "Fatboy Slim"], "correctIndex": 1, "difficulty": 4, "genre": "metal", "explanation": "Walk — одна из самых известных песен Pantera с альбома Vulgar Display of Power."},
  {"id": "q2229", "text": "Какую песню исполняет Элвис Пресли?", "options": ["You Really Got Me", "The Drapery Falls", "Jailhouse Rock", "Moanin'"], "correctIndex": 2, "difficulty": 1, "genre": "rock", "explanation": "Jailhouse Rock — хит Элвиса Пресли, выпущенный в 1957 году."},
  {"id": "q2230", "text": "В каком году The Doors прославились благодаря песне Light My Fire?", "options": ["1973", "1967", "1958", "1965"], "correctIndex": 1, "difficulty": 2, "genre": "rock", "explanation": "Light My Fire стала большим хитом The Doors в 1967 году."},
  {"id": "q2231", "text": "Как назывался дебютный сольный альбом Jack White?", "options": ["Lazaretto", "Blunderbuss", "Boarding House Reach", "Fear of the Dawn"], "correctIndex": 1, "difficulty": 1, "genre": "rock", "explanation": "Blunderbuss — первый сольный альбом Jack White, выпущенный в 2012 году."},
  {"id": "q2232", "text": "Кто выпустил альбом Pearl?", "options": ["Дженис Джоплин", "Genesis", "Уэйн Шортер", "Кейт Буш"], "correctIndex": 0, "difficulty": 4, "genre": "rock", "explanation": "Pearl — последний студийный альбом Дженис Джоплин, выпущенный посмертно в 1971 году."},
  {"id": "q2233", "text": "Какой альбом Джон Зорн выпустил в 1986 году?", "options": ["The Köln Concert", "Mingus Ah Um", "Time Out", "The Big Gundown"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "The Big Gundown — альбом Джона Зорна с переосмысленными композициями Эннио Морриконе."},
  {"id": "q2234", "text": "Какая из этих песен принадлежит Ариане Гранде?", "options": ["Old Town Road", "Thank U, Next", "Leftism", "Superstition"], "correctIndex": 1, "difficulty": 1, "genre": "pop", "explanation": "Thank U, Next — хит Арианы Гранде, выпущенный в 2018 году."},
  {"id": "q2235", "text": "Какой альбом выпустила группа Queen?", "options": ["Ellington at Newport", "Fallen", "A Night at the Opera", "Hurry Up We're Dreaming"], "correctIndex": 2, "difficulty": 2, "genre": "rock", "explanation": "A Night at the Opera — альбом Queen, выпущенный в 1975 году."},
  {"id": "q2236", "text": "В каком году образовалась Five Finger Death Punch?", "options": ["1998", "2005", "2013", "2012"], "correctIndex": 1, "difficulty": 2, "genre": "metal", "explanation": "Five Finger Death Punch была основана в 2005 году."},
  {"id": "q2237", "text": "В каком году Glenn Miller Orchestra добился большого успеха?", "options": ["1943", "1941", "1927", "1939"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "В 1939 году оркестр Гленна Миллера стал одним из самых популярных в США."},
  {"id": "q2238", "text": "Какая песня принадлежит Arctic Monkeys?", "options": ["Porcelain", "Dunkelheit", "Balls to the Wall", "Do I Wanna Know?"], "correctIndex": 3, "difficulty": 1, "genre": "rock", "explanation": "Do I Wanna Know? — песня Arctic Monkeys с альбома AM."},
  {"id": "q2239", "text": "Кто исполняет песню Livin' on a Prayer?", "options": ["Bon Jovi", "Talib Kweli", "P!nk", "Big Pun"], "correctIndex": 0, "difficulty": 4, "genre": "rock", "explanation": "Livin' on a Prayer — один из главных хитов американской рок-группы Bon Jovi."},
  {"id": "q2240", "text": "В каком году вышел клип Майкла Джексона Thriller?", "options": ["1986", "1983", "1978", "1993"], "correctIndex": 1, "difficulty": 2, "genre": "pop", "explanation": "Знаменитый музыкальный клип Thriller был выпущен в декабре 1983 года."}
]
'''

EN = r'''
[
  {"id": "q2211", "text": "How old was Charlie Parker when he died?", "options": ["22", "35", "32", "34"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "Charlie Parker died at the age of 34 in 1955."},
  {"id": "q2212", "text": "Which Sting solo album was released in 1985?", "options": ["Ten Summoner's Tales", "Brand New Day", "The Dream of the Blue Turtles", "The Soul Cages"], "correctIndex": 2, "difficulty": 2, "genre": "rock", "explanation": "The Dream of the Blue Turtles was Sting's debut solo album, released in 1985."},
  {"id": "q2213", "text": "Who released the album Dig Your Own Hole?", "options": ["Jan Garbarek", "The Chemical Brothers", "Orbital", "The Strokes"], "correctIndex": 1, "difficulty": 4, "genre": "electronic", "explanation": "Dig Your Own Hole is the second studio album by The Chemical Brothers, released in 1997."},
  {"id": "q2214", "text": "Which song did Chet Baker record?", "options": ["Leftism", "My Funny Valentine", "Superstition", "Old Town Road"], "correctIndex": 1, "difficulty": 1, "genre": "jazz", "explanation": "Chet Baker is known for his jazz interpretation of the standard My Funny Valentine."},
  {"id": "q2215", "text": "When did Rihanna release her first international hit?", "options": ["2011", "2009", "2005", "1995"], "correctIndex": 2, "difficulty": 2, "genre": "pop", "explanation": "Pon de Replay became Rihanna's first international hit in 2005."},
  {"id": "q2216", "text": "How many Grammy Awards has Herbie Hancock won?", "options": ["14", "15", "10", "16"], "correctIndex": 0, "difficulty": 2, "genre": "jazz", "explanation": "Herbie Hancock has won 14 Grammy Awards as of 2026."},
  {"id": "q2217", "text": "Who released the album Speakerboxxx?", "options": ["U2", "Within Temptation", "Outkast", "Wintersun"], "correctIndex": 2, "difficulty": 4, "genre": "hiphop", "explanation": "Speakerboxxx is one half of Outkast's double album Speakerboxxx/The Love Below."},
  {"id": "q2218", "text": "Which language does Rammstein primarily sing in?", "options": ["German", "English", "Swedish", "Finnish"], "correctIndex": 0, "difficulty": 3, "genre": "metal", "explanation": "Most Rammstein songs are performed in German."},
  {"id": "q2219", "text": "Which song belongs to Gojira?", "options": ["Silvera", "Dunkelheit", "Porcelain", "Balls to the Wall"], "correctIndex": 0, "difficulty": 1, "genre": "metal", "explanation": "Silvera is a song by French metal band Gojira, from their album Magma."},
  {"id": "q2220", "text": "How many members are currently in Iron Maiden?", "options": ["7", "11", "8", "6"], "correctIndex": 3, "difficulty": 1, "genre": "metal", "explanation": "Iron Maiden's current lineup consists of six musicians."},
  {"id": "q2221", "text": "Which Marshmello track was released in 2016?", "options": ["Alone", "Happier", "Silence", "Wolves"], "correctIndex": 0, "difficulty": 1, "genre": "electronic", "explanation": "Alone was released in 2016 and helped Marshmello gain wider recognition."},
  {"id": "q2222", "text": "Which song helped make Billie Holiday famous?", "options": ["God Bless the Child", "Strange Fruit", "All of Me", "Lover Man"], "correctIndex": 1, "difficulty": 2, "genre": "jazz", "explanation": "Billie Holiday's 1939 recording of Strange Fruit became one of her most famous performances."},
  {"id": "q2223", "text": "Which Herbie Hancock album was released in 1973?", "options": ["Kind of Blue", "Time Out", "Head Hunters", "Blue Train"], "correctIndex": 2, "difficulty": 3, "genre": "jazz", "explanation": "Head Hunters is an influential jazz-fusion album by Herbie Hancock, released in 1973."},
  {"id": "q2224", "text": "Which album was released by Pantera?", "options": ["Ellington at Newport", "Fallen", "Cowboys from Hell", "Hurry Up We're Dreaming"], "correctIndex": 2, "difficulty": 2, "genre": "metal", "explanation": "Cowboys from Hell is a Pantera album released in 1990."},
  {"id": "q2225", "text": "Which album belongs to Tool?", "options": ["Lateralus", "Time Out", "Purpose", "Red Mecca"], "correctIndex": 0, "difficulty": 2, "genre": "metal", "explanation": "Lateralus is the third studio album by American band Tool."},
  {"id": "q2226", "text": "Which song is performed by Mobb Deep?", "options": ["You Really Got Me", "The Drapery Falls", "Moanin'", "Shook Ones, Pt. II"], "correctIndex": 3, "difficulty": 1, "genre": "hiphop", "explanation": "Shook Ones, Pt. II is one of the best-known songs by hip-hop duo Mobb Deep."},
  {"id": "q2227", "text": "Who originally released Proud Mary?", "options": ["Creedence Clearwater Revival", "Greta Van Fleet", "Kanye West", "Pearl Jam"], "correctIndex": 0, "difficulty": 4, "genre": "rock", "explanation": "Proud Mary was first released by Creedence Clearwater Revival in 1969."},
  {"id": "q2228", "text": "Who performs the song Walk?", "options": ["Kanye West", "Pantera", "Sabaton", "Fatboy Slim"], "correctIndex": 1, "difficulty": 4, "genre": "metal", "explanation": "Walk is one of Pantera's best-known songs, from the album Vulgar Display of Power."},
  {"id": "q2229", "text": "Which song was performed by Elvis Presley?", "options": ["You Really Got Me", "The Drapery Falls", "Jailhouse Rock", "Moanin'"], "correctIndex": 2, "difficulty": 1, "genre": "rock", "explanation": "Jailhouse Rock was an Elvis Presley hit released in 1957."},
  {"id": "q2230", "text": "When did The Doors become famous with Light My Fire?", "options": ["1973", "1967", "1958", "1965"], "correctIndex": 1, "difficulty": 2, "genre": "rock", "explanation": "Light My Fire became a major hit for The Doors in 1967."},
  {"id": "q2231", "text": "What was Jack White's debut solo album?", "options": ["Lazaretto", "Blunderbuss", "Boarding House Reach", "Fear of the Dawn"], "correctIndex": 1, "difficulty": 1, "genre": "rock", "explanation": "Blunderbuss was Jack White's first solo album, released in 2012."},
  {"id": "q2232", "text": "Who released the album Pearl?", "options": ["Janis Joplin", "Genesis", "Wayne Shorter", "Kate Bush"], "correctIndex": 0, "difficulty": 4, "genre": "rock", "explanation": "Pearl is Janis Joplin's final studio album, released posthumously in 1971."},
  {"id": "q2233", "text": "Which John Zorn album reworks music by Ennio Morricone?", "options": ["The Köln Concert", "Mingus Ah Um", "Time Out", "The Big Gundown"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "The Big Gundown features John Zorn's reinterpretations of compositions by Ennio Morricone."},
  {"id": "q2234", "text": "Which of these songs belongs to Ariana Grande?", "options": ["Old Town Road", "Thank U, Next", "Leftism", "Superstition"], "correctIndex": 1, "difficulty": 1, "genre": "pop", "explanation": "Thank U, Next is an Ariana Grande hit released in 2018."},
  {"id": "q2235", "text": "Which album was released by Queen?", "options": ["Ellington at Newport", "Fallen", "A Night at the Opera", "Hurry Up We're Dreaming"], "correctIndex": 2, "difficulty": 2, "genre": "rock", "explanation": "A Night at the Opera is a Queen album released in 1975."},
  {"id": "q2236", "text": "In what year was Five Finger Death Punch formed?", "options": ["1998", "2005", "2013", "2012"], "correctIndex": 1, "difficulty": 2, "genre": "metal", "explanation": "Five Finger Death Punch was formed in 2005."},
  {"id": "q2237", "text": "When did Glenn Miller's orchestra achieve major success?", "options": ["1943", "1941", "1927", "1939"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "In 1939, Glenn Miller's orchestra became one of the most popular bands in the United States."},
  {"id": "q2238", "text": "Which song belongs to Arctic Monkeys?", "options": ["Porcelain", "Dunkelheit", "Balls to the Wall", "Do I Wanna Know?"], "correctIndex": 3, "difficulty": 1, "genre": "rock", "explanation": "Do I Wanna Know? is a song by Arctic Monkeys from their album AM."},
  {"id": "q2239", "text": "Who performs Livin' on a Prayer?", "options": ["Bon Jovi", "Talib Kweli", "P!nk", "Big Pun"], "correctIndex": 0, "difficulty": 4, "genre": "rock", "explanation": "Livin' on a Prayer is one of the biggest hits by American rock band Bon Jovi."},
  {"id": "q2240", "text": "In what year was Michael Jackson's Thriller music video released?", "options": ["1986", "1983", "1978", "1993"], "correctIndex": 1, "difficulty": 2, "genre": "pop", "explanation": "The famous Thriller music video was released in December 1983."}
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


apply('app/src/music/assets/questions-ru.json', RU, 'RU q2211-2240')
apply('app/src/music/assets/questions-en.json', EN, 'EN q2211-2240')