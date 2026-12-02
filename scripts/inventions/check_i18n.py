from facts import FACTS as BASE
from facts_more import EXTRA_FACTS
from i18n_ru import INV_RU, WHO_RU, COUNTRY_RU
FACTS = BASE + EXTRA_FACTS
inv = set(f[1] for f in FACTS)
who = set(f[2] for f in FACTS)
country = set(f[4] for f in FACTS)
missing_inv = inv - set(INV_RU)
missing_who = who - set(WHO_RU)
missing_country = country - set(COUNTRY_RU)
print("missing INV:", missing_inv if missing_inv else "none")
print("missing WHO:", missing_who if missing_who else "none")
print("missing COUNTRY:", missing_country if missing_country else "none")
print("extra INV keys:", set(INV_RU) - inv)
print("extra WHO keys:", set(WHO_RU) - who)
print("extra COUNTRY keys:", set(COUNTRY_RU) - country)