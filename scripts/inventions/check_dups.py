from facts import FACTS as BASE
from facts_more import EXTRA_FACTS
from collections import Counter
FACTS = BASE + EXTRA_FACTS
ids = Counter(f[0] for f in FACTS)
names = Counter(f[1] for f in FACTS)
dup_ids = {i: c for i, c in ids.items() if c > 1}
dup_names = {n: c for n, c in names.items() if c > 1}
print(f"Total: {len(FACTS)}")
print(f"Duplicate IDs: {dup_ids if dup_ids else 'none'}")
print(f"Duplicate names: {dup_names if dup_names else 'none'}")