import sys
sys.path.insert(0, 'tools/quiz_pack')
from quiz_data import spa_4

print(f"Total questions: {len(spa_4.QUESTIONS)}")
print()

# Check for options > 60 chars
for i, q in enumerate(spa_4.QUESTIONS, 1):
    ropts = q['ru'][1]
    eopts = q['en'][1]
    for j, (r, e) in enumerate(zip(ropts, eopts)):
        if len(r) > 60:
            print(f"Q{i} RU option {j}: len={len(r)} -> {r!r}")
        if len(e) > 60:
            print(f"Q{i} EN option {j}: len={len(e)} -> {e!r}")
    rexpl = q['ru'][3]
    eexpl = q['en'][3]
    if len(rexpl) > 70:
        print(f"Q{i} RU explanation: len={len(rexpl)} -> {rexpl!r}")
    if len(eexpl) > 70:
        print(f"Q{i} EN explanation: len={len(eexpl)} -> {eexpl!r}")

print("Done checking")
