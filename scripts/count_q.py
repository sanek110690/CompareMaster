import json
with open('app/src/music/assets/questions-ru.json','r',encoding='utf-8') as f:
    r = json.load(f)
with open('app/src/music/assets/questions-en.json','r',encoding='utf-8') as f:
    e = json.load(f)
print(f"RU: {len(r['questions'])}, EN: {len(e['questions'])}")