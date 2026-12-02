import json
from collections import Counter

for lang in ("en", "ru"):
    path = f"../../app/src/inventions/assets/questions-{lang}.json"
    with open(path, encoding="utf-8") as f:
        pack = json.load(f)
    qs = pack["questions"]
    dup_opts = 0
    empty = 0
    dup_texts = Counter()
    bad_expl = 0
    bad_ci = 0
    for q in qs:
        opts = q["options"]
        if len(opts) != 4 or len(set(opts)) != len(opts):
            dup_opts += 1
            if dup_opts <= 3:
                print(f"  DUP opts {q['id']}: {opts}")
        for o in opts:
            if not o.strip():
                empty += 1
        if len(q["explanation"]) > 70:
            bad_expl += 1
        if q["correctIndex"] not in (0, 1, 2, 3):
            bad_ci += 1
        dup_texts[q["text"]] += 1
    repeated = [(t, c) for t, c in dup_texts.items() if c > 1]
    print(f"[{lang}] total={len(qs)} dup_opts={dup_opts} empty={empty} "
          f"bad_expl={bad_expl} bad_ci={bad_ci} repeated_texts={len(repeated)}")
    for t, c in repeated[:8]:
        print(f"    x{c}: {t[:70]}")
