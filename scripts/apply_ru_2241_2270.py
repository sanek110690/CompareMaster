import json

RU = r'''
[
{"id":"q2241","text":"Какой альбом Jethro Tull вышел в 1971 году?","options":["Aqualung","Thick as a Brick","Songs from the Wood","Heavy Horses"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Aqualung — один из самых известных альбомов Jethro Tull, выпущенный в 1971 году."},
{"id":"q2242","text":"Кто исполняет песню Transilvanian Hunger?","options":["The Beach Boys","Paul van Dyk","João Gilberto","Darkthrone"],"correctIndex":3,"difficulty":4,"genre":"metal","explanation":"Transilvanian Hunger — заглавная композиция альбома Darkthrone 1994 года."},
{"id":"q2243","text":"В каком году вышел альбом Getz/Gilberto?","options":["1964","1949","1965","1963"],"correctIndex":0,"difficulty":2,"genre":"jazz","explanation":"Совместный альбом Стэна Гетца и Жуана Жилберту Getz/Gilberto вышел в 1964 году; Антониу Карлос Жобим участвовал в его записи."},
{"id":"q2244","text":"В каком году Coldplay прославились благодаря песне Yellow?","options":["1995","2005","2010","2000"],"correctIndex":3,"difficulty":2,"genre":"rock","explanation":"Yellow вышла в 2000 году и помогла Coldplay стать известными за пределами Великобритании."},
{"id":"q2245","text":"В каком году Билли Айлиш опубликовала песню Ocean Eyes?","options":["2020","2021","2015","2028"],"correctIndex":2,"difficulty":2,"genre":"pop","explanation":"Билли Айлиш опубликовала Ocean Eyes на SoundCloud в 2015 году; песня привлекла к ней широкое внимание."},
{"id":"q2246","text":"Сколько лет было Нику Дрейку, когда он умер?","options":["26","35","32","41"],"correctIndex":0,"difficulty":3,"genre":"rock","explanation":"Ник Дрейк умер в возрасте 26 лет в 1974 году."},
{"id":"q2247","text":"Какой альбом Чарльза Мингуса вышел в 1963 году?","options":["The Black Saint and the Sinner Lady","Mingus Ah Um","Mingus Dynasty","Blues & Roots"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"The Black Saint and the Sinner Lady — один из наиболее известных экспериментальных альбомов Чарльза Мингуса."},
{"id":"q2248","text":"В каком десятилетии Fatboy Slim стал широко известен?","options":["2010-е","1990-е","2000-е","2020-е"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Fatboy Slim получил широкую известность во второй половине 1990-х благодаря альбому You've Come a Long Way, Baby."},
{"id":"q2249","text":"Какой альбом Juicy J выпустил в 2013 году?","options":["Stay Trippy","The Chronic","Get Rich or Die Tryin'","The Infamous"],"correctIndex":0,"difficulty":2,"genre":"hiphop","explanation":"Stay Trippy — третий сольный альбом Juicy J, выпущенный в 2013 году."},
{"id":"q2250","text":"Какую аудиторию собрал концерт Жан-Мишеля Жарра в Москве в 1997 году?","options":["500 тысяч","3,5 миллиона","1 миллион","2 миллиона"],"correctIndex":1,"difficulty":3,"genre":"electronic","explanation":"По данным Жан-Мишеля Жарра, его концерт в Москве 6 сентября 1997 года собрал около 3,5 миллиона человек."},
{"id":"q2251","text":"Сколько премий «Грэмми» получила группа R.E.M.?","options":["1","14","3","5"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"R.E.M. получила три премии «Грэмми», в том числе за Losing My Religion."},
{"id":"q2252","text":"Какую песню Серж Генсбур записал с Джейн Биркин?","options":["Je t'aime... moi non plus","La Javanaise","Bonnie and Clyde","Initials B.B."],"correctIndex":0,"difficulty":3,"genre":"pop","explanation":"Серж Генсбур записал Je t'aime... moi non plus вместе с Джейн Биркин; песня вышла в 1969 году."},
{"id":"q2253","text":"Кто записал песню What a Fool Believes?","options":["The Doobie Brothers","Simon & Garfunkel","Sun Ra","Norah Jones"],"correctIndex":0,"difficulty":4,"genre":"rock","explanation":"The Doobie Brothers выпустили свою версию What a Fool Believes в 1978 году."},
{"id":"q2254","text":"Сколько премий «Грэмми» получил Луи Армстронг?","options":["9","1","3","5"],"correctIndex":1,"difficulty":2,"genre":"jazz","explanation":"Луи Армстронг получил одну соревновательную премию «Грэмми» — за песню Hello, Dolly! в 1965 году."},
{"id":"q2255","text":"Какой альбом выпустил Джефф Бакли в 1994 году?","options":["Grace","Sketches for My Sweetheart the Drunk","Either/Or","Figure 8"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Grace — дебютный студийный альбом Джеффа Бакли, выпущенный в 1994 году."},
{"id":"q2256","text":"Какая группа стала одним из пионеров альтернативного хип-хопа?","options":["De La Soul","The Rolling Stones","Janet Jackson","Earth, Wind & Fire"],"correctIndex":0,"difficulty":4,"genre":"hiphop","explanation":"De La Soul считается одним из пионеров альтернативного хип-хопа благодаря дебютному альбому 3 Feet High and Rising."},
{"id":"q2257","text":"Какая из этих песен принадлежит Ники Минаж?","options":["Super Bass","Leftism","Old Town Road","Superstition"],"correctIndex":0,"difficulty":1,"genre":"hiphop","explanation":"Super Bass — хит Ники Минаж с альбома Pink Friday."},
{"id":"q2258","text":"В каком году вышел дебютный альбом Oasis Definitely Maybe?","options":["1996","1995","1981","1994"],"correctIndex":3,"difficulty":2,"genre":"rock","explanation":"Definitely Maybe вышел в 1994 году и стал коммерческим прорывом Oasis."},
{"id":"q2259","text":"Какая песня принесла Бобби Макферрину мировую известность?","options":["Don't Worry, Be Happy","Round Midnight","Take Five","Spain"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"Don't Worry, Be Happy стала мировым хитом в 1988 году и принесла Бобби Макферрину три премии «Грэмми»."},
{"id":"q2260","text":"Какой проект выпустил песню Where Are Ü Now?","options":["Daft Punk","The Chemical Brothers","The Orb","Jack Ü"],"correctIndex":3,"difficulty":1,"genre":"electronic","explanation":"Where Are Ü Now — совместная работа Skrillex и Diplo под названием Jack Ü с участием Джастина Бибера."},
{"id":"q2261","text":"Кто исполняет песню Bring Me to Life?","options":["Guns N' Roses","Helloween","Evanescence","Metallica"],"correctIndex":2,"difficulty":4,"genre":"rock","explanation":"Bring Me to Life — один из главных хитов Evanescence с дебютного альбома Fallen."},
{"id":"q2262","text":"Кто выпустил дебютный альбом The Kinks?","options":["The Kinks","Eminem","Enrique Iglesias","Tame Impala"],"correctIndex":0,"difficulty":4,"genre":"rock","explanation":"Дебютный альбом The Kinks с одноимённым названием вышел в 1964 году."},
{"id":"q2263","text":"Какой альбом Red Hot Chili Peppers выпустили в 2002 году?","options":["Californication","Blood Sugar Sex Magik","By the Way","Stadium Arcadium"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"By the Way — восьмой студийный альбом Red Hot Chili Peppers, выпущенный в 2002 году."},
{"id":"q2264","text":"Какой альбом Mobb Deep выпустили в 1995 году?","options":["Juvenile Hell","Hell on Earth","Murda Muzik","The Infamous"],"correctIndex":3,"difficulty":2,"genre":"hiphop","explanation":"The Infamous — знаковый альбом Mobb Deep, выпущенный в 1995 году."},
{"id":"q2265","text":"Какой факт о Led Zeppelin верен?","options":["Stairway to Heaven не выпускалась синглом в Великобритании","Группа записала Thriller","Группа выпустила альбом Nevermind","Группа состояла из пяти участников"],"correctIndex":0,"difficulty":4,"genre":"rock","explanation":"Несмотря на огромную популярность, Stairway to Heaven не выпускалась отдельным синглом в Великобритании."},
{"id":"q2266","text":"С каким стилем металла чаще всего связывают Amon Amarth?","options":["Викинг-метал","Глэм-метал","Дум-метал","Ню-метал"],"correctIndex":0,"difficulty":4,"genre":"metal","explanation":"Amon Amarth играет мелодичный дэт-метал с текстами и образами, связанными с эпохой викингов."},
{"id":"q2267","text":"Какая из этих песен принадлежит Busta Rhymes?","options":["Superstition","Old Town Road","Leftism","Gimme Some More"],"correctIndex":3,"difficulty":1,"genre":"hiphop","explanation":"Gimme Some More — хит Busta Rhymes с альбома Extinction Level Event."},
{"id":"q2268","text":"Какой альбом Carl Craig выпустил в 1997 году?","options":["Selected Ambient Works 85–92","Music Has the Right to Children","More Songs About Food and Revolutionary Art","Homework"],"correctIndex":2,"difficulty":1,"genre":"electronic","explanation":"More Songs About Food and Revolutionary Art — альбом Carl Craig, выпущенный в 1997 году."},
{"id":"q2269","text":"Какой альбом Portishead выпустили в 1994 году?","options":["Dummy","Mezzanine","Blue Lines","Maxinquaye"],"correctIndex":0,"difficulty":1,"genre":"electronic","explanation":"Dummy — дебютный альбом Portishead, выпущенный в 1994 году."},
{"id":"q2270","text":"Какой сольный альбом Lionel Richie выпустил в 1983 году?","options":["Can't Slow Down","Lionel Richie","Dancing on the Ceiling","Back to Front"],"correctIndex":0,"difficulty":1,"genre":"pop","explanation":"Can't Slow Down — второй сольный альбом Lionel Richie, выпущенный в 1983 году."}
]
'''

items = json.loads(RU)
assert len(items) == 30, f'expected 30, got {len(items)}'
by_id = {it['id']: it for it in items}
assert len(by_id) == 30, 'duplicate ids'
for it in items:
    assert len(it['options']) == 4, f"{it['id']}: not 4 options"
    assert 0 <= it['correctIndex'] <= 3, f"{it['id']}: bad ci"

PATH = 'app/src/music/assets/questions-ru.json'
data = json.load(open(PATH, encoding='utf-8'))
existing = {q.get('id') for q in data['questions']}
missing = [qid for qid in by_id if qid not in existing]
assert not missing, f'ids not found: {missing}'

replaced = 0
for i, q in enumerate(data['questions']):
    if q.get('id') in by_id:
        data['questions'][i] = by_id[q['id']]
        replaced += 1
assert replaced == 30, f'replaced {replaced}'

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f'RU q2241-2270: replaced {replaced}, total {len(data["questions"])}')