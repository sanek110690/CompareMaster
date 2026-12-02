from collections import Counter
from facts import FACTS
cats = Counter(f[5] for f in FACTS)
for c, n in sorted(cats.items()):
    print(f"{c}: {n}")