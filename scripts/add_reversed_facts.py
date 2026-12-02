#!/usr/bin/env python3
"""
Add 1000 reversed-fact questions: "Which artist does this fact belong to?"
Takes existing fact + artist pairs, shuffles into quiz.
"""
import json, os, random
from collections import Counter

random.seed(20261129)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load current
with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json'), 'r', encoding='utf-8') as f:
    ru = json.load(f)
with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json'), 'r', encoding='utf-8') as f:
    en = json.load(f)

ru_qs = ru['questions']
en_qs = en['questions']
print(f"Current: {len(ru_qs)} RU")

# Load ALL_ARTISTS and facts
exec(open(os.path.join(BASE, 'scripts', 'build_6000_final.py'), encoding='utf-8').read())

ru_texts = set(q['text'] for q in ru_qs)
en_texts = set(q['text'] for q in en_qs)
max_id = max(int(q['id'][1:]) for q in ru_qs) + 1

# For each artist, extract their facts
# (ru_name, en_name, genre, grammy, members, death, ru_fact, en_fact, ...)
artists_with_facts = [(a[0], a[1], a[2], a[6], a[7]) for a in ALL_ARTISTS]

# Generate reversed-fact questions: "У кого из этих артистов был факт: ...?"
new_qs = []

# For each artist's fact, make a reversed question
for ru_n, en_n, genre, ru_f, en_f in artists_with_facts:
    # Gather wrong artists (same genre + different genre)
    wrong_artists_ru = random.sample([a[0] for a in artists_with_facts if a[0] != ru_n and a[2] == genre], min(3, len([a[0] for a in artists_with_facts if a[0] != ru_n and a[2] == genre])))
    # Fill remaining with cross-genre
    if len(wrong_artists_ru) < 3:
        extra = [a[0] for a in artists_with_facts if a[0] != ru_n and a[2] != genre]
        random.shuffle(extra)
        wrong_artists_ru.extend(extra[:3-len(wrong_artists_ru)])
    wrong_artists_ru = wrong_artists_ru[:3]
    
    opts_ru = [ru_n] + wrong_artists_ru
    random.shuffle(opts_ru)
    ci_ru = opts_ru.index(ru_n)
    
    ru_txt = f"С каким из этих артистов связан факт: «{ru_f}»?"
    
    # EN
    wrong_artists_en = random.sample([a[1] for a in artists_with_facts if a[1] != en_n and a[2] == genre], min(3, len([a[1] for a in artists_with_facts if a[1] != en_n and a[2] == genre])))
    if len(wrong_artists_en) < 3:
        extra_en = [a[1] for a in artists_with_facts if a[1] != en_n and a[2] != genre]
        random.shuffle(extra_en)
        wrong_artists_en.extend(extra_en[:3-len(wrong_artists_en)])
    wrong_artists_en = wrong_artists_en[:3]
    
    opts_en = [en_n] + wrong_artists_en
    random.shuffle(opts_en)
    ci_en = opts_en.index(en_n)
    
    en_txt = f"Which artist is this fact about: \"{en_f}\"?"
    
    if ru_txt in ru_texts or en_txt in en_texts:
        continue
    ru_texts.add(ru_txt)
    en_texts.add(en_txt)
    
    qid = f"q{max_id:04d}"
    max_id += 1
    
    new_qs.append({
        "ru": {"id": qid, "text": ru_txt, "options": opts_ru, "correctIndex": ci_ru, "difficulty": 4, "explanation": f"{ru_n}: {ru_f}."},
        "en": {"id": qid, "text": en_txt, "options": opts_en, "correctIndex": ci_en, "difficulty": 4, "explanation": f"{en_n}: {en_f}."},
    })

print(f"Generated {len(new_qs)} reversed-fact questions")

# Add up to 1000
taken = min(len(new_qs), 1000)
for i in range(taken):
    ru_qs.append(new_qs[i]["ru"])
    en_qs.append(new_qs[i]["en"])

final_ru = ru_qs[:6000]
final_en = en_qs[:6000]

print(f"Final: {len(final_ru)} RU, {len(final_en)} EN")

# Validate
ci_ru = Counter(q['correctIndex'] for q in final_ru)
ci_en = Counter(q['correctIndex'] for q in final_en)
diffs = Counter(q['difficulty'] for q in final_ru)
print(f"CI RU: {dict(ci_ru)}")
print(f"CI EN: {dict(ci_en)}")
print(f"Diff: {dict(diffs)}")

ru_t = Counter(q['text'] for q in final_ru)
en_t = Counter(q['text'] for q in final_en)
dup_ru = {t:c for t,c in ru_t.items() if c>1}
dup_en = {t:c for t,c in en_t.items() if c>1}
if dup_ru: print(f"RU dupes: {len(dup_ru)}") 
else: print("No RU dupes!")
if dup_en: print(f"EN dupes: {len(dup_en)}")
else: print("No EN dupes!")

ru['questions'] = final_ru
en['questions'] = final_en

with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json'), 'w', encoding='utf-8') as f:
    json.dump(ru, f, ensure_ascii=False, indent=1); f.write('\n')
with open(os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json'), 'w', encoding='utf-8') as f:
    json.dump(en, f, ensure_ascii=False, indent=1); f.write('\n')

print("Saved!")