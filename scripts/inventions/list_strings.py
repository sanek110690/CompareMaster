from facts import FACTS as BASE
from facts_more import EXTRA_FACTS
FACTS = BASE + EXTRA_FACTS
invs = []
whos = []
countries = []
for f in FACTS:
    if f[1] not in invs: invs.append(f[1])
    if f[2] not in whos: whos.append(f[2])
    if f[4] not in countries: countries.append(f[4])
print("unique inventions:", len(invs))
print("unique who:", len(whos))
print("unique countries:", len(countries))
print("\n--- COUNTRIES ---")
print(countries)
print("\n--- WHO ---")
print(whos)