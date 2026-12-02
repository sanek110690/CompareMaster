import json

EN = r'''
[
{"id":"q2241","text":"Which Jethro Tull album was released in 1971?","options":["Aqualung","Thick as a Brick","Songs from the Wood","Heavy Horses"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Aqualung is one of Jethro Tull's best-known albums, released in 1971."},
{"id":"q2242","text":"Who performs Transilvanian Hunger?","options":["The Beach Boys","Paul van Dyk","João Gilberto","Darkthrone"],"correctIndex":3,"difficulty":4,"genre":"metal","explanation":"Transilvanian Hunger is the title track of Darkthrone's 1994 album."},
{"id":"q2243","text":"In what year was Getz/Gilberto released?","options":["1964","1949","1965","1963"],"correctIndex":0,"difficulty":2,"genre":"jazz","explanation":"The collaborative album by Stan Getz and João Gilberto was released in 1964; Antônio Carlos Jobim also contributed to the recording."},
{"id":"q2244","text":"When did Coldplay become famous with the song Yellow?","options":["1995","2005","2010","2000"],"correctIndex":3,"difficulty":2,"genre":"rock","explanation":"Yellow was released in 2000 and helped Coldplay gain recognition beyond the UK."},
{"id":"q2245","text":"When did Billie Eilish upload Ocean Eyes?","options":["2020","2021","2015","2028"],"correctIndex":2,"difficulty":2,"genre":"pop","explanation":"Billie Eilish uploaded Ocean Eyes to SoundCloud in 2015, attracting widespread attention."},
{"id":"q2246","text":"How old was Nick Drake when he died?","options":["26","35","32","41"],"correctIndex":0,"difficulty":3,"genre":"rock","explanation":"Nick Drake died at the age of 26 in 1974."},
{"id":"q2247","text":"Which Charles Mingus album was released in 1963?","options":["The Black Saint and the Sinner Lady","Mingus Ah Um","Mingus Dynasty","Blues & Roots"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"The Black Saint and the Sinner Lady is one of Charles Mingus's best-known experimental albums."},
{"id":"q2248","text":"In which decade did Fatboy Slim become widely known?","options":["2010s","1990s","2000s","2020s"],"correctIndex":1,"difficulty":1,"genre":"electronic","explanation":"Fatboy Slim became widely known in the late 1990s, especially with You've Come a Long Way, Baby."},
{"id":"q2249","text":"Which album did Juicy J release in 2013?","options":["Stay Trippy","The Chronic","Get Rich or Die Tryin'","The Infamous"],"correctIndex":0,"difficulty":2,"genre":"hiphop","explanation":"Stay Trippy is Juicy J's third solo album, released in 2013."},
{"id":"q2250","text":"How large was Jean-Michel Jarre's audience in Moscow in 1997?","options":["500,000","3.5 million","1 million","2 million"],"correctIndex":1,"difficulty":3,"genre":"electronic","explanation":"According to Jean-Michel Jarre, around 3.5 million people attended his Moscow concert on September 6, 1997."},
{"id":"q2251","text":"How many Grammy Awards has R.E.M. won?","options":["1","14","3","5"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"R.E.M. has won three Grammy Awards, including awards for Losing My Religion."},
{"id":"q2252","text":"Which song did Serge Gainsbourg record with Jane Birkin?","options":["Je t'aime... moi non plus","La Javanaise","Bonnie and Clyde","Initials B.B."],"correctIndex":0,"difficulty":3,"genre":"pop","explanation":"Serge Gainsbourg recorded Je t'aime... moi non plus with Jane Birkin; the song was released in 1969."},
{"id":"q2253","text":"Who recorded What a Fool Believes?","options":["The Doobie Brothers","Simon & Garfunkel","Sun Ra","Norah Jones"],"correctIndex":0,"difficulty":4,"genre":"rock","explanation":"The Doobie Brothers released their version of What a Fool Believes in 1978."},
{"id":"q2254","text":"How many Grammy Awards has Louis Armstrong won?","options":["9","1","3","5"],"correctIndex":1,"difficulty":2,"genre":"jazz","explanation":"Louis Armstrong won one competitive Grammy Award, for Hello, Dolly! in 1965."},
{"id":"q2255","text":"Which album did Jeff Buckley release in 1994?","options":["Grace","Sketches for My Sweetheart the Drunk","Either/Or","Figure 8"],"correctIndex":0,"difficulty":1,"genre":"rock","explanation":"Grace is Jeff Buckley's debut studio album, released in 1994."},
{"id":"q2256","text":"Which group was one of the pioneers of alternative hip-hop?","options":["De La Soul","The Rolling Stones","Janet Jackson","Earth, Wind & Fire"],"correctIndex":0,"difficulty":4,"genre":"hiphop","explanation":"De La Soul is considered one of the pioneers of alternative hip-hop, thanks to their debut album 3 Feet High and Rising."},
{"id":"q2257","text":"Which of these songs belongs to Nicki Minaj?","options":["Super Bass","Leftism","Old Town Road","Superstition"],"correctIndex":0,"difficulty":1,"genre":"hiphop","explanation":"Super Bass is a Nicki Minaj hit from her album Pink Friday."},
{"id":"q2258","text":"When was Oasis's debut album Definitely Maybe released?","options":["1996","1995","1981","1994"],"correctIndex":3,"difficulty":2,"genre":"rock","explanation":"Definitely Maybe was released in 1994 and became Oasis's commercial breakthrough."},
{"id":"q2259","text":"Which song brought Bobby McFerrin worldwide fame?","options":["Don't Worry, Be Happy","Round Midnight","Take Five","Spain"],"correctIndex":0,"difficulty":1,"genre":"jazz","explanation":"Don't Worry, Be Happy became a worldwide hit in 1988 and earned Bobby McFerrin three Grammy Awards."},
{"id":"q2260","text":"Which project released Where Are Ü Now?","options":["Daft Punk","The Chemical Brothers","The Orb","Jack Ü"],"correctIndex":3,"difficulty":1,"genre":"electronic","explanation":"Where Are Ü Now is a collaboration by Skrillex and Diplo under the name Jack Ü, featuring Justin Bieber."},
{"id":"q2261","text":"Who performs Bring Me to Life?","options":["Guns N' Roses","Helloween","Evanescence","Metallica"],"correctIndex":2,"difficulty":4,"genre":"rock","explanation":"Bring Me to Life is one of Evanescence's biggest hits, from their debut album Fallen."},
{"id":"q2262","text":"Who released the self-titled debut album The Kinks?","options":["The Kinks","Eminem","Enrique Iglesias","Tame Impala"],"correctIndex":0,"difficulty":4,"genre":"rock","explanation":"The Kinks released their self-titled debut album in 1964."},
{"id":"q2263","text":"Which album did Red Hot Chili Peppers release in 2002?","options":["Californication","Blood Sugar Sex Magik","By the Way","Stadium Arcadium"],"correctIndex":2,"difficulty":2,"genre":"rock","explanation":"By the Way is the eighth studio album by Red Hot Chili Peppers, released in 2002."},
{"id":"q2264","text":"Which album did Mobb Deep release in 1995?","options":["Juvenile Hell","Hell on Earth","Murda Muzik","The Infamous"],"correctIndex":3,"difficulty":2,"genre":"hiphop","explanation":"The Infamous is a landmark Mobb Deep album released in 1995."},
{"id":"q2265","text":"Which fact about Led Zeppelin is true?","options":["Stairway to Heaven was not released as a UK single","The band recorded Thriller","The band released Nevermind","The band had five members"],"correctIndex":0,"difficulty":4,"genre":"rock","explanation":"Despite its enormous popularity, Stairway to Heaven was never released as a standalone single in the UK."},
{"id":"q2266","text":"Which metal style is Amon Amarth most often associated with?","options":["Viking metal","Glam metal","Doom metal","Nu metal"],"correctIndex":0,"difficulty":4,"genre":"metal","explanation":"Amon Amarth plays melodic death metal with lyrics and imagery inspired by the Viking Age."},
{"id":"q2267","text":"Which of these songs belongs to Busta Rhymes?","options":["Superstition","Old Town Road","Leftism","Gimme Some More"],"correctIndex":3,"difficulty":1,"genre":"hiphop","explanation":"Gimme Some More is a Busta Rhymes hit from the album Extinction Level Event."},
{"id":"q2268","text":"Which album did Carl Craig release in 1997?","options":["Selected Ambient Works 85–92","Music Has the Right to Children","More Songs About Food and Revolutionary Art","Homework"],"correctIndex":2,"difficulty":1,"genre":"electronic","explanation":"More Songs About Food and Revolutionary Art is a Carl Craig album released in 1997."},
{"id":"q2269","text":"Which album did Portishead release in 1994?","options":["Dummy","Mezzanine","Blue Lines","Maxinquaye"],"correctIndex":0,"difficulty":1,"genre":"electronic","explanation":"Dummy is Portishead's debut album, released in 1994."},
{"id":"q2270","text":"Which solo album did Lionel Richie release in 1983?","options":["Can't Slow Down","Lionel Richie","Dancing on the Ceiling","Back to Front"],"correctIndex":0,"difficulty":1,"genre":"pop","explanation":"Can't Slow Down is Lionel Richie's second solo album, released in 1983."}
]
'''

items = json.loads(EN)
assert len(items) == 30, f'expected 30, got {len(items)}'
by_id = {it['id']: it for it in items}
assert len(by_id) == 30, 'duplicate ids'
for it in items:
    assert len(it['options']) == 4, f"{it['id']}: not 4 options"
    assert 0 <= it['correctIndex'] <= 3, f"{it['id']}: bad ci"

PATH = 'app/src/music/assets/questions-en.json'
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
print(f'EN q2241-2270: replaced {replaced}, total {len(data["questions"])}')