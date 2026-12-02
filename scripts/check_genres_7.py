import json

targets = [
    ("Born to Run", "q1026"),
    ("Paranoid", "q1365"),
    ("Ensiferum", "q0052"),
    ("Mr. Tambourine Man", "q0508"),
    ("Balls to the Wall", "q0191"),
    ("Aqualung", "q2241"),
]

d = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
qs = d['questions']

for target, sample_id in targets:
    for q in qs:
        if q['id'] == sample_id:
            print(f'{target}: genre={q.get("genre")} diff={q.get("difficulty")}')
            break
    # show all IDs in this group
    for q in qs:
        ans = q['options'][q['correctIndex']].strip()
        if ans.lower() == target.lower():
            print(f'    {q["id"]} (diff={q["difficulty"]}, genre={q.get("genre")})')
    print()