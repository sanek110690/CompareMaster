import json, random
random.seed(7)
for lang in ("en", "ru"):
    pack = json.load(open(f"../../app/src/inventions/assets/questions-{lang}.json", encoding="utf-8"))
    qs = pack["questions"]
    print(f"===== {lang.upper()} ({len(qs)}) =====")
    for q in random.sample(qs, 8):
        print(f"[{q['id']}] d{q['difficulty']} ci={q['correctIndex']}")
        print("  Q:", q["text"])
        for i, o in enumerate(q["options"]):
            mark = " <-- CORRECT" if i == q["correctIndex"] else ""
            print(f"    {i}: {o}{mark}")
        print("  exp:", q["explanation"])
        print()
