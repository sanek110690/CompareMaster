import json, os, re, sys

EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'final_check.txt')
sys.stdout = open(OUT, 'w', encoding='utf-8')

with open(EN_PATH, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)
en_qs = en_pack['questions']

cyr = re.compile(r'[а-яёА-ЯЁ]')

# Check Manilow questions
print("=== BARRY MANILOW QUESTIONS ===")
for q in en_qs:
    if 'manilow' in str(q).lower() or 'манилоу' in str(q).lower():
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        print(f"  {q['id']}: ci={ci} correct='{correct}'")
        print(f"     text: {q['text']}")
        print(f"     opts: {opts}")
        print(f"     expl: {q['explanation'][:80]}")

# Count remaining Cyrillic questions
has_cyr_questions = [q for q in en_qs if any(cyr.search(str(q.get(f,''))) or any(cyr.search(str(o)) for o in q.get('options',[])) for f in ('text','explanation'))]
print(f"\n=== Remaining Cyrillic: {len(has_cyr_questions)} questions ===")

# Show frequency of Cyrillic words in options
cyr_words = {}
for q in en_qs:
    for opt in q.get('options', []):
        words = cyr.findall(opt)
        for w in set(words):
            cyr_words[w] = cyr_words.get(w, 0) + 1

print("Most common Cyrillic chars in options:")
for ch, count in sorted(cyr_words.items(), key=lambda x: -x[1])[:20]:
    print(f"  '{ch}': {count}")

# Show a few questions with Cyrillic
print("\nSample Cyrillic options:")
shown = 0
for q in en_qs:
    for opt in q.get('options', []):
        if cyr.search(opt):
            shown += 1
            if shown <= 10:
                print(f"  {q['id']}: '{opt[:80]}'")
            break
    if shown > 10:
        break

# Check specific year questions that were fixed
print("\n=== SAMPLE FIXED YEAR QUESTIONS ===")
for q in en_qs:
    text = q.get('text', '').lower()
    if 'when was' in text or 'what year was' in text:
        ci = q.get('correctIndex', -1)
        opts = q.get('options', [])
        correct = opts[ci] if 0 <= ci < len(opts) else '??'
        import re as re2
        if re2.match(r'^\d{4}$', correct):
            print(f"  {q['id']}: ci={ci} correct='{correct}' text={q['text'][:60]}")
            print(f"     opts={opts}")
        break  # Just first one