import json

DATA = r'''
[
  {"id": "q2181", "text": "Which album did Pixies release in 1989?", "options": ["Surfer Rosa", "Bossanova", "Doolittle", "Trompe le Monde"], "correctIndex": 2, "difficulty": 1, "genre": "rock", "explanation": "Doolittle is Pixies' second studio album, released in April 1989."},
  {"id": "q2182", "text": "Which song brought Pet Shop Boys international fame?", "options": ["It's a Sin", "West End Girls", "Always on My Mind", "Go West"], "correctIndex": 1, "difficulty": 3, "genre": "electronic", "explanation": "West End Girls became an international hit for Pet Shop Boys and topped charts in several countries."},
  {"id": "q2183", "text": "Which of these songs is by Kraftwerk?", "options": ["Old Town Road", "Superstition", "Leftism", "Das Model"], "correctIndex": 3, "difficulty": 1, "genre": "electronic", "explanation": "Das Model appeared on Kraftwerk's 1978 album The Man-Machine."},
  {"id": "q2184", "text": "Which Queen song helped make the band international superstars?", "options": ["Another One Bites the Dust", "Radio Ga Ga", "We Will Rock You", "Bohemian Rhapsody"], "correctIndex": 3, "difficulty": 2, "genre": "rock", "explanation": "Bohemian Rhapsody was released in 1975 and became one of Queen's major breakthroughs."},
  {"id": "q2185", "text": "Which music scene is Laurent Garnier associated with?", "options": ["French techno", "British punk", "German metal", "American jazz"], "correctIndex": 0, "difficulty": 3, "genre": "electronic", "explanation": "Laurent Garnier is one of the pioneers of the French electronic and techno scene."},
  {"id": "q2186", "text": "How many Grammy Awards has Lamb of God won?", "options": ["6", "4", "11", "0"], "correctIndex": 3, "difficulty": 2, "genre": "metal", "explanation": "Lamb of God has received 5 Grammy nominations but has not won an award."},
  {"id": "q2187", "text": "Which album did Serge Gainsbourg release in 1971?", "options": ["MONTERO", "Moanin'", "Only Built 4 Cuban Linx", "Histoire de Melody Nelson"], "correctIndex": 3, "difficulty": 2, "genre": "pop", "explanation": "Histoire de Melody Nelson is a concept album by Serge Gainsbourg, released in 1971."},
  {"id": "q2188", "text": "Which song is by Hall & Oates?", "options": ["Dunkelheit", "Maneater", "Balls to the Wall", "Porcelain"], "correctIndex": 1, "difficulty": 1, "genre": "pop", "explanation": "Maneater is a hit by Hall & Oates, released in 1982."},
  {"id": "q2189", "text": "Which album did Herbie Hancock release in 1973?", "options": ["Maiden Voyage", "Empyrean Isles", "Head Hunters", "River: The Joni Letters"], "correctIndex": 2, "difficulty": 1, "genre": "jazz", "explanation": "Head Hunters became one of Herbie Hancock's most successful jazz albums and a landmark in jazz fusion."},
  {"id": "q2190", "text": "Which debut album did King Crimson release in 1969?", "options": ["Red", "Discipline", "Larks' Tongues in Aspic", "In the Court of the Crimson King"], "correctIndex": 3, "difficulty": 1, "genre": "rock", "explanation": "In the Court of the Crimson King is King Crimson's debut album and a progressive rock classic."},
  {"id": "q2191", "text": "Which debut album did Adele release in 2008?", "options": ["25", "30", "21", "19"], "correctIndex": 3, "difficulty": 2, "genre": "pop", "explanation": "19 is Adele's debut studio album, released in 2008."},
  {"id": "q2192", "text": "What happened to Tupac Shakur in 1996?", "options": ["Worked as a postman", "Drove a taxi", "Was fatally shot in Las Vegas", "Became a chef"], "correctIndex": 2, "difficulty": 3, "genre": "hiphop", "explanation": "Tupac was fatally shot in Las Vegas and died at the age of 25."},
  {"id": "q2193", "text": "In which year did Buddy Rich join Joe Marsala's band?", "options": ["1972", "1937", "1980", "1975"], "correctIndex": 1, "difficulty": 2, "genre": "jazz", "explanation": "Buddy Rich joined Joe Marsala's band in 1937 before playing with several prominent jazz orchestras."},
  {"id": "q2194", "text": "Which album did Tyler, The Creator release in 2021?", "options": ["Goblin", "IGOR", "Flower Boy", "Call Me If You Get Lost"], "correctIndex": 3, "difficulty": 2, "genre": "hiphop", "explanation": "Call Me If You Get Lost won the Grammy Award for Best Rap Album in 2022."},
  {"id": "q2195", "text": "Which album did Cher release in 1998?", "options": ["Fallen", "Hurry Up We're Dreaming", "Believe", "Ellington at Newport"], "correctIndex": 2, "difficulty": 2, "genre": "pop", "explanation": "Believe is Cher's 1998 album, featuring the worldwide hit of the same name."},
  {"id": "q2196", "text": "Which album did Beyoncé release in 2016?", "options": ["Dangerously in Love", "B'Day", "Lemonade", "Renaissance"], "correctIndex": 2, "difficulty": 1, "genre": "pop", "explanation": "Lemonade is Beyoncé's sixth studio album, released in 2016."},
  {"id": "q2197", "text": "How many Grammy Awards has Norah Jones won?", "options": ["12", "10", "8", "9"], "correctIndex": 1, "difficulty": 2, "genre": "jazz", "explanation": "Norah Jones has won 10 Grammy Awards as of 2026."},
  {"id": "q2198", "text": "How many Grammy Awards have The White Stripes won?", "options": ["4", "8", "3", "13"], "correctIndex": 0, "difficulty": 2, "genre": "rock", "explanation": "The White Stripes won 4 Grammy Awards, including awards for Elephant and Icky Thump."},
  {"id": "q2199", "text": "Which live album did Bill Evans record in 1961?", "options": ["Explorations", "Waltz for Debby", "Portrait in Jazz", "Sunday at the Village Vanguard"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "Sunday at the Village Vanguard was recorded in 1961 and became one of the defining works of the Bill Evans Trio."},
  {"id": "q2200", "text": "How many Grammy Awards have Queens of the Stone Age won?", "options": ["3", "0", "9", "7"], "correctIndex": 1, "difficulty": 2, "genre": "rock", "explanation": "Queens of the Stone Age have received 8 Grammy nominations but have never won an award."},
  {"id": "q2201", "text": "Which album did Pat Metheny release in 1976?", "options": ["Bright Size Life", "Moanin'", "Post", "Blind Guardian"], "correctIndex": 0, "difficulty": 4, "genre": "jazz", "explanation": "Bright Size Life is Pat Metheny's debut album, released in 1976."},
  {"id": "q2202", "text": "For which album did Kendrick Lamar win the Pulitzer Prize?", "options": ["good kid, m.A.A.d city", "DAMN.", "To Pimp a Butterfly", "Mr. Morale & the Big Steppers"], "correctIndex": 1, "difficulty": 3, "genre": "hiphop", "explanation": "DAMN. was the first album outside classical and jazz music to win the Pulitzer Prize for Music."},
  {"id": "q2203", "text": "Which of these songs is by Queens of the Stone Age?", "options": ["Superstition", "No One Knows", "Old Town Road", "Leftism"], "correctIndex": 1, "difficulty": 1, "genre": "rock", "explanation": "No One Knows is a hit by Queens of the Stone Age from their album Songs for the Deaf."},
  {"id": "q2204", "text": "Which album did Thelonious Monk record?", "options": ["MONTERO", "Moanin'", "Only Built 4 Cuban Linx", "Brilliant Corners"], "correctIndex": 3, "difficulty": 2, "genre": "jazz", "explanation": "Brilliant Corners was recorded by Thelonious Monk in 1956 and released in 1957."},
  {"id": "q2205", "text": "Which band did Skrillex sing in before his solo career?", "options": ["Metallica", "From First to Last", "Slipknot", "Lamb of God"], "correctIndex": 1, "difficulty": 3, "genre": "electronic", "explanation": "Before his solo career, Skrillex was the vocalist of post-hardcore band From First to Last."},
  {"id": "q2206", "text": "Which song is by Megadeth?", "options": ["Dunkelheit", "Porcelain", "Balls to the Wall", "Symphony of Destruction"], "correctIndex": 3, "difficulty": 1, "genre": "metal", "explanation": "Symphony of Destruction is one of Megadeth's best-known songs, released in 1992."},
  {"id": "q2207", "text": "Which genre is Sonata Arctica known for?", "options": ["Swedish death metal", "Finnish power metal", "German thrash metal", "British doom metal"], "correctIndex": 1, "difficulty": 3, "genre": "metal", "explanation": "Sonata Arctica is a Finnish band known for playing power metal."},
  {"id": "q2208", "text": "How many Grammy Awards has Black Sabbath won?", "options": ["5", "2", "8", "7"], "correctIndex": 1, "difficulty": 2, "genre": "metal", "explanation": "Black Sabbath have won 2 Grammy Awards in the Best Metal Performance category."},
  {"id": "q2209", "text": "Which debut album did The Strokes release in 2001?", "options": ["Room on Fire", "Is This It", "First Impressions of Earth", "Angles"], "correctIndex": 1, "difficulty": 1, "genre": "rock", "explanation": "Is This It is The Strokes' debut album, released in 2001."},
  {"id": "q2210", "text": "Which genre is Lacuna Coil associated with?", "options": ["Italian gothic metal", "Swedish power metal", "Norwegian black metal", "American thrash metal"], "correctIndex": 0, "difficulty": 3, "genre": "metal", "explanation": "Lacuna Coil is an Italian band known for its gothic metal sound."}
]
'''

new_items = json.loads(DATA)
PATH = 'app/src/music/assets/questions-en.json'
data = json.load(open(PATH, encoding='utf-8'))

assert len(new_items) == 30, f'Expected 30, got {len(new_items)}'
for it in new_items:
    assert len(it['options']) == 4, f"{it['id']}: not 4 options"
    assert 0 <= it['correctIndex'] <= 3, f"{it['id']}: bad correctIndex"

by_id = {it['id']: it for it in new_items}
assert len(by_id) == 30, 'Duplicate ids in batch'

replaced = 0
for i, q in enumerate(data['questions']):
    qid = q.get('id')
    if qid in by_id:
        data['questions'][i] = by_id[qid]
        replaced += 1

existing_ids = {q.get('id') for q in data['questions']}
missing = [qid for qid in by_id if qid not in existing_ids]

print(f'Batch size: {len(new_items)}')
print(f'Replaced: {replaced}')
print(f'Missing: {missing}')
assert not missing
assert replaced == 30

with open(PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('Written OK. Total:', len(data['questions']))