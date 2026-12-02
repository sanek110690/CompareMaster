import json, os

path = 'app/src/main/assets/questions-holiday-en.json'
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Maps: id -> correct ci that should be
reverts = {
    'h247': 2,  # January 1 is correct for "what date does the New Year begin"
    'h251': 2,  # "The night of January 13-14" is correct for Old New Year
}

for q in pack['questions']:
    if q['id'] in reverts:
        old_ci = q['correctIndex']
        new_ci = reverts[q['id']]
        q['correctIndex'] = new_ci
        print(f'{q["id"]}: ci {old_ci} -> {new_ci} ("{q["options"][new_ci]}")')

with open(path, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(pack, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('Saved')