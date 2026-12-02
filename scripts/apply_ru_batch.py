import json

DATA = r'''
[
  {
    "id": "q2181",
    "text": "Какой альбом Pixies выпустила в 1989 году?",
    "options": ["Surfer Rosa", "Bossanova", "Doolittle", "Trompe le Monde"],
    "correctIndex": 2,
    "difficulty": 1,
    "genre": "rock",
    "explanation": "Doolittle — второй студийный альбом Pixies, выпущенный в апреле 1989 года."
  },
  {
    "id": "q2182",
    "text": "Какая песня принесла Pet Shop Boys международную известность?",
    "options": ["It's a Sin", "West End Girls", "Always on My Mind", "Go West"],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "West End Girls стала международным хитом Pet Shop Boys и возглавила чарты нескольких стран."
  },
  {
    "id": "q2183",
    "text": "Какая из этих песен принадлежит Kraftwerk?",
    "options": ["Old Town Road", "Superstition", "Leftism", "Das Model"],
    "correctIndex": 3,
    "difficulty": 1,
    "genre": "electronic",
    "explanation": "Das Model вошла в альбом The Man-Machine, выпущенный Kraftwerk в 1978 году."
  },
  {
    "id": "q2184",
    "text": "Какая песня Queen помогла группе стать мировой суперзвездой?",
    "options": ["Another One Bites the Dust", "Radio Ga Ga", "We Will Rock You", "Bohemian Rhapsody"],
    "correctIndex": 3,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "Bohemian Rhapsody вышла в 1975 году и стала одним из главных прорывов Queen."
  },
  {
    "id": "q2185",
    "text": "С какой музыкальной сценой связан Laurent Garnier?",
    "options": ["Французское техно", "Британский панк", "Немецкий металл", "Американский джаз"],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "Laurent Garnier — один из пионеров французской электронной и техно-сцены."
  },
  {
    "id": "q2186",
    "text": "Сколько премий «Грэмми» получила Lamb of God?",
    "options": ["6", "4", "11", "0"],
    "correctIndex": 3,
    "difficulty": 2,
    "genre": "metal",
    "explanation": "Lamb of God получила 5 номинаций на «Грэмми», но пока не выиграла ни одной."
  },
  {
    "id": "q2187",
    "text": "Какой альбом выпустил Серж Генсбур в 1971 году?",
    "options": ["Montero", "Moanin'", "Only Built 4 Cuban Linx", "Histoire de Melody Nelson"],
    "correctIndex": 3,
    "difficulty": 2,
    "genre": "pop",
    "explanation": "Histoire de Melody Nelson — концептуальный альбом Сержа Генсбура, выпущенный в 1971 году."
  },
  {
    "id": "q2188",
    "text": "Какая песня принадлежит дуэту Hall & Oates?",
    "options": ["Dunkelheit", "Maneater", "Balls to the Wall", "Porcelain"],
    "correctIndex": 1,
    "difficulty": 1,
    "genre": "pop",
    "explanation": "Maneater — хит Hall & Oates, выпущенный в 1982 году."
  },
  {
    "id": "q2189",
    "text": "Какой альбом Херби Хэнкок выпустил в 1973 году?",
    "options": ["Maiden Voyage", "Empyrean Isles", "Head Hunters", "River: The Joni Letters"],
    "correctIndex": 2,
    "difficulty": 1,
    "genre": "jazz",
    "explanation": "Head Hunters стал одним из самых успешных джазовых альбомов Херби Хэнкока и важной работой в джаз-фьюжне."
  },
  {
    "id": "q2190",
    "text": "Какой дебютный альбом King Crimson вышел в 1969 году?",
    "options": ["Red", "Discipline", "Larks' Tongues in Aspic", "In the Court of the Crimson King"],
    "correctIndex": 3,
    "difficulty": 1,
    "genre": "rock",
    "explanation": "In the Court of the Crimson King — дебютный альбом King Crimson, ставший классикой прогрессивного рока."
  },
  {
    "id": "q2191",
    "text": "Какой дебютный альбом Адель выпустила в 2008 году?",
    "options": ["25", "30", "21", "19"],
    "correctIndex": 3,
    "difficulty": 2,
    "genre": "pop",
    "explanation": "19 — дебютный студийный альбом Адель, выпущенный в 2008 году."
  },
  {
    "id": "q2192",
    "text": "Что произошло с Тупаком Шакуром в 1996 году?",
    "options": ["Работал почтальоном", "Водил такси", "Был смертельно ранен в Лас-Вегасе", "Стал шеф-поваром"],
    "correctIndex": 2,
    "difficulty": 3,
    "genre": "hiphop",
    "explanation": "Тупак был смертельно ранен во время стрельбы в Лас-Вегасе и умер в возрасте 25 лет."
  },
  {
    "id": "q2193",
    "text": "В каком году Бадди Рич присоединился к оркестру Джо Марсалы?",
    "options": ["1972", "1937", "1980", "1975"],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Бадди Рич присоединился к группе Джо Марсалы в 1937 году, после чего играл с рядом известных джазовых оркестров."
  },
  {
    "id": "q2194",
    "text": "Какой альбом Tyler, The Creator выпустил в 2021 году?",
    "options": ["Goblin", "IGOR", "Flower Boy", "Call Me If You Get Lost"],
    "correctIndex": 3,
    "difficulty": 2,
    "genre": "hiphop",
    "explanation": "Call Me If You Get Lost получил премию «Грэмми» за лучший рэп-альбом в 2022 году."
  },
  {
    "id": "q2195",
    "text": "Какой альбом выпустила Шер в 1998 году?",
    "options": ["Fallen", "Hurry Up We're Dreaming", "Believe", "Ellington at Newport"],
    "correctIndex": 2,
    "difficulty": 2,
    "genre": "pop",
    "explanation": "Believe — альбом Шер, выпущенный в 1998 году и содержащий одноимённый мировой хит."
  },
  {
    "id": "q2196",
    "text": "Какой альбом Бейонсе выпустила в 2016 году?",
    "options": ["Dangerously in Love", "B'Day", "Lemonade", "Renaissance"],
    "correctIndex": 2,
    "difficulty": 1,
    "genre": "pop",
    "explanation": "Lemonade — шестой студийный альбом Бейонсе, выпущенный в 2016 году."
  },
  {
    "id": "q2197",
    "text": "Сколько премий «Грэмми» получила Нора Джонс?",
    "options": ["12", "10", "8", "9"],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Нора Джонс получила 10 премий «Грэмми» по состоянию на 2026 год."
  },
  {
    "id": "q2198",
    "text": "Сколько премий «Грэмми» получила группа The White Stripes?",
    "options": ["4", "8", "3", "13"],
    "correctIndex": 0,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "The White Stripes получили 4 премии «Грэмми», включая награды за альбомы Elephant и Icky Thump."
  },
  {
    "id": "q2199",
    "text": "Какой концертный альбом Билл Эванс записал в 1961 году?",
    "options": ["Explorations", "Waltz for Debby", "Portrait in Jazz", "Sunday at the Village Vanguard"],
    "correctIndex": 3,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Sunday at the Village Vanguard был записан в 1961 году и стал одной из важнейших работ трио Билла Эванса."
  },
  {
    "id": "q2200",
    "text": "Сколько премий «Грэмми» получила Queens of the Stone Age?",
    "options": ["3", "0", "9", "7"],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "rock",
    "explanation": "Queens of the Stone Age получили 8 номинаций на «Грэмми», но пока не выиграли ни одной."
  },
  {
    "id": "q2201",
    "text": "Какой альбом Пэт Метини выпустил в 1976 году?",
    "options": ["Bright Size Life", "Moanin'", "Post", "Blind Guardian"],
    "correctIndex": 0,
    "difficulty": 4,
    "genre": "jazz",
    "explanation": "Bright Size Life — дебютный альбом Пэта Метини, выпущенный в 1976 году."
  },
  {
    "id": "q2202",
    "text": "За какой альбом Кендрик Ламар получил Пулитцеровскую премию?",
    "options": ["Good Kid, M.A.A.D City", "DAMN.", "To Pimp a Butterfly", "Mr. Morale & the Big Steppers"],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "hiphop",
    "explanation": "DAMN. стал первым музыкальным альбомом вне классики и джаза, получившим Пулитцеровскую премию в области музыки."
  },
  {
    "id": "q2203",
    "text": "Какая из этих песен принадлежит Queens of the Stone Age?",
    "options": ["Superstition", "No One Knows", "Old Town Road", "Leftism"],
    "correctIndex": 1,
    "difficulty": 1,
    "genre": "rock",
    "explanation": "No One Knows — хит Queens of the Stone Age из альбома Songs for the Deaf."
  },
  {
    "id": "q2204",
    "text": "Какой альбом записал Телониус Монк?",
    "options": ["MONTERO", "Moanin'", "Only Built 4 Cuban Linx", "Brilliant Corners"],
    "correctIndex": 3,
    "difficulty": 2,
    "genre": "jazz",
    "explanation": "Brilliant Corners — альбом Телониуса Монка, записанный в 1956 году и выпущенный в 1957-м."
  },
  {
    "id": "q2205",
    "text": "В какой группе Skrillex был вокалистом до сольной карьеры?",
    "options": ["Metallica", "From First to Last", "Slipknot", "Lamb of God"],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "electronic",
    "explanation": "До сольной карьеры Skrillex был вокалистом пост-хардкор-группы From First to Last."
  },
  {
    "id": "q2206",
    "text": "Какая песня принадлежит Megadeth?",
    "options": ["Dunkelheit", "Porcelain", "Balls to the Wall", "Symphony of Destruction"],
    "correctIndex": 3,
    "difficulty": 1,
    "genre": "metal",
    "explanation": "Symphony of Destruction — одна из самых известных песен Megadeth, выпущенная в 1992 году."
  },
  {
    "id": "q2207",
    "text": "К какому жанру относится Sonata Arctica?",
    "options": ["Шведский дэт-метал", "Финский пауэр-метал", "Немецкий трэш-метал", "Британский дум-метал"],
    "correctIndex": 1,
    "difficulty": 3,
    "genre": "metal",
    "explanation": "Sonata Arctica — финская группа, известная исполнением пауэр-метала."
  },
  {
    "id": "q2208",
    "text": "Сколько премий «Грэмми» получила группа Black Sabbath?",
    "options": ["5", "2", "8", "7"],
    "correctIndex": 1,
    "difficulty": 2,
    "genre": "metal",
    "explanation": "Black Sabbath получили 2 премии «Грэмми» в категории Best Metal Performance."
  },
  {
    "id": "q2209",
    "text": "Какой дебютный альбом The Strokes выпустили в 2001 году?",
    "options": ["Room on Fire", "Is This It", "First Impressions of Earth", "Angles"],
    "correctIndex": 1,
    "difficulty": 1,
    "genre": "rock",
    "explanation": "Is This It — дебютный альбом The Strokes, выпущенный в 2001 году."
  },
  {
    "id": "q2210",
    "text": "К какому жанру относится группа Lacuna Coil?",
    "options": ["Итальянский готик-метал", "Шведский пауэр-метал", "Норвежский блэк-метал", "Американский трэш-метал"],
    "correctIndex": 0,
    "difficulty": 3,
    "genre": "metal",
    "explanation": "Lacuna Coil — итальянская группа, известная своим готик-металом."
  }
]
'''

new_items = json.loads(DATA)
PATH = 'app/src/music/assets/questions-ru.json'
data = json.load(open(PATH, encoding='utf-8'))

# Basic validation of incoming batch
assert len(new_items) == 30, f'Expected 30, got {len(new_items)}'
for it in new_items:
    assert len(it['options']) == 4, f"{it['id']}: not 4 options"
    assert 0 <= it['correctIndex'] <= 3, f"{it['id']}: bad correctIndex"

by_id = {it['id']: it for it in new_items}
assert len(by_id) == 30, 'Duplicate ids in batch'

# Replace in place
replaced = 0
missing = []
for i, q in enumerate(data['questions']):
    qid = q.get('id')
    if qid in by_id:
        data['questions'][i] = by_id[qid]
        replaced += 1

# Check all batch ids existed
existing_ids = {q.get('id') for q in data['questions']}
for qid in by_id:
    if qid not in existing_ids:
        missing.append(qid)

print(f'Batch size: {len(new_items)}')
print(f'Replaced: {replaced}')
print(f'Missing (id not found in file): {missing}')

assert not missing, f'Some ids not found: {missing}'
assert replaced == 30

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('Written OK. Total:', len(data['questions']))