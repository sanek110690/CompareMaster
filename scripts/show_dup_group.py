import json

target = "The Girl from Ipanema"

for lang, path in [('RU', 'app/src/music/assets/questions-ru.json'), ('EN', 'app/src/music/assets/questions-en.json')]:
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    print(f'=== {lang} ===')
    matches = []
    for q in qs:
        ans = q['options'][q['correctIndex']].strip()
        if ans.lower() == target.lower():
            matches.append(q)
    print(f'Found {len(matches)}:')
    for q in matches:
        print(f'  {q["id"]}: {q["text"]}')
        print(f'    opts={q["options"]}, ci={q["correctIndex"]}, diff={q["difficulty"]}, genre={q.get("genre")}')
    print()