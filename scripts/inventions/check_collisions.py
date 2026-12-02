from facts import FACTS as BASE
from facts_more import EXTRA_FACTS
from i18n_ru import WHO_RU, INV_RU, COUNTRY_RU
from collections import Counter
FACTS = BASE + EXTRA_FACTS
# English who strings mapping to same Russian
ru_to_en = {}
for f in FACTS:
    ru = WHO_RU[f[2]]
    ru_to_en.setdefault(ru, set()).add(f[2])
print("WHO collisions (RU -> multiple EN):")
for ru, ens in ru_to_en.items():
    if len(ens) > 1:
        print(f"  {ru!r} <- {ens}")
# English who used in multiple facts
wc = Counter(f[2] for f in FACTS)
print("\nWHO used by multiple facts:")
for w, c in wc.items():
    if c > 1:
        print(f"  x{c}: {w!r}")