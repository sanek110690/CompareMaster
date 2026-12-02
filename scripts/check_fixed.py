import json, random

ru = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
en = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))

ru_map = {q['id']: q for q in ru['questions']}
en_map = {q['id']: q for q in en['questions']}

print('=== Known bad IDs ===')
for qid in ['q5999', 'q6000', 'q5239', 'q0913', 'q2254']:
    rq = ru_map[qid]
    eq = en_map[qid]
    print(f'{rq["id"]}: {rq["text"]}')
    print(f'  EN: {eq["text"]}')
    print(f'  exp: {rq["explanation"]}')
    print()

# Show reverse_fact samples
random.seed(42)
rev = [q for q in ru['questions'] if 'правда' in q['text']]
print(f'--- Random reverse_fact: {len(rev)} total ---')
for q in random.sample(rev, min(10, len(rev))):
    eq = en_map[q['id']]
    print(f'{q["id"]}: {q["text"]}')
    print(f'  EN: {eq["text"]}')
    print(f'  exp: {q["explanation"]}')
    print()

# Verify: find any remaining "У кого из этих артистов был факт"
bad = [q for q in ru['questions'] if 'был факт' in q['text']]
print(f'--- Remaining "был факт" issues: {len(bad)} ---')
for q in bad[:5]:
    print(f'  {q["id"]}: {q["text"]}')

# Also check for "Kevin Parker один" or "Kevin Parker alone"
bad2 = [q for q in ru['questions'] if 'Kevin Parker один' in q['text']]
bad3 = [q for q in en['questions'] if 'Kevin Parker alone' in q['text'] or 'had this fact: Kevin' in q['text']]
print(f'--- Remaining Tame Impala issues: RU={len(bad2)} EN={len(bad3)} ---')