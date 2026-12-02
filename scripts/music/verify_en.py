import json, os, re, sys

EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")

with open(EN_PATH, 'r', encoding='utf-8') as f:
    pack = json.load(f)

q = pack['questions']

# Redirect stdout to file for safety
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_en_result.txt')
sys.stdout = open(out, 'w', encoding='utf-8')

print(f"Total questions: {len(q)}")

# Check remaining Cyrillic
cyr = re.compile(r'[а-яёА-ЯЁ]')
has_cyr = sum(1 for qu in q if any(cyr.search(str(qu.get(f,''))) or any(cyr.search(str(o)) for o in qu.get('options',[])) for f in ('text','explanation')))
print(f"Questions with Cyrillic: {has_cyr}")

# Show a few samples
for i in range(5):
    qu = q[i]
    print(f"\nQ{i+1}: {qu['id']}")
    print(f"  Text: {qu['text'][:100]}")
    print(f"  Options: {[o[:50] for o in qu['options']]}")
    print(f"  Expl: {qu['explanation'][:70]}")
    print(f"  Difficulty: {qu['difficulty']}, correct: {qu['correctIndex']}")

# Check a few from the middle
print("\n--- Middle samples ---")
for idx in [500, 1000, 2000, 3000, 4000, 5000]:
    qu = q[idx]
    print(f"\nQ{idx+1}: {qu['id']}")
    print(f"  Text: {qu['text'][:100]}")
    print(f"  Options: {[o[:40] for o in qu['options']]}")
    print(f"  Correct: {qu['correctIndex']}")

# Show some potentially problematic names
print("\n--- Checking for bad transliterations ---")
bad_patterns = ['Dzhon', 'Dzh', 'Khzh', 'Yeya', 'Shch', 'tsa', 'tsya']
for bp in bad_patterns:
    matches = [qu['text'] for qu in q if bp.lower() in qu['text'].lower()]
    if matches:
        print(f"  '{bp}' found in {len(matches)} texts, e.g.: {matches[0][:80]}")
    else:
        print(f"  '{bp}' - clean")

print(f"\nPackId: {pack.get('packId')}")
print(f"Name: {pack.get('name')}")
print(f"Language: {pack.get('language')}")
print(f"Version: {pack.get('version')}")