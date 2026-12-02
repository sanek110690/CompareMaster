#!/usr/bin/env python3
"""Final comprehensive fix for EN music questions.

Order: 1. fix corrupted bytes → 2. fix Cyrillic → 3. fix year questions → 4. fix explanation-answer mismatches
"""

import json, os, re, sys
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EN_PATH = os.path.join(BASE, "app", "src", "music", "assets", "questions-en.json")
RU_PATH = os.path.join(BASE, "app", "src", "music", "assets", "questions-ru.json")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix_report.txt')
sys.stdout = open(OUT, 'w', encoding='utf-8')

year_pat = re.compile(r'^\d{4}$')
cyr = re.compile(r'[а-яёА-ЯЁ]')

# =========================================
# STEP 0: Fix corrupted bytes BEFORE doing anything else
# =========================================
print("STEP 0: Fix corrupted bytes")
with open(EN_PATH, 'rb') as f:
    data = f.read()

target = bytes([0xd1, 0x8d, 0xd0, 0xbb, 0xd0, 0xb5])  # эле
fix_count = 0
pos = 0
while pos < len(data):
    pos = data.find(target, pos)
    if pos < 0:
        break
    if pos + 6 < len(data):
        if not (pos + 7 < len(data) and data[pos+6] == 0xd0 and data[pos+7] == 0xba):
            tro = bytes([0xd1, 0x82, 0xd1, 0x80, 0xd0, 0xbe])
            tro_pos = data.find(tro, pos)
            if tro_pos > 0 and tro_pos < pos + 50:
                new_seg = target + bytes([0xd0, 0xba, 0xd1, 0x82, 0xd1, 0x80, 0xd0, 0xbe])
                data = data[:pos] + new_seg + data[tro_pos + 6:]
                fix_count += 1
    pos += 6
print(f"Fixed {fix_count} corrupted byte sequences")

# Also fix: after binary replacement, "электро-housegenre" might appear if house followed by "genre" was part of original
# The bad replacement was: replaced "эле...тро-house" with "электро-house"
# But original might have been "электро-house genre" which became "электро-housegenre"
# Let me just do the safe text-level fix too
text_raw = data.decode('utf-8', errors='replace')
text_raw = text_raw.replace('электро-housegenre', 'electronic house genre')
text_raw = text_raw.replace('электро-houseuse', 'electronic house artist')
text_raw = text_raw.replace('электро-houseuse', 'electronic house artist')
# Fix the "Am�lie" corruption (should be Amélie)
text_raw = text_raw.replace('Am�lie', 'Amélie')
data = text_raw.encode('utf-8')

# Save the fixed binary
with open(EN_PATH, 'wb') as f:
    f.write(data)

# =========================================
# STEP 1: Load JSON and fix Cyrillic
# =========================================
print("\nSTEP 1: Fix Cyrillic")

with open(EN_PATH, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)
with open(RU_PATH, 'r', encoding='utf-8') as f:
    ru_pack = json.load(f)

en_qs = en_pack['questions']
ru_qs = ru_pack['questions']
ru_lookup = {q['id']: q for q in ru_qs}

# Cyrillic→English dictionary (same comprehensive one)
RU_TO_EN = {}
for g_ru, g_en in [
    ("рок","rock"),("поп","pop"),("джаз","jazz"),("метал","metal"),
    ("блюз","blues"),("соул","soul"),("фанк","funk"),("хип-хоп","hip-hop"),
    ("рэп","rap"),("электро","electronic"),("техно","techno"),
    ("хаус","house"),("панк","punk"),("инди","indie"),
    ("альтернатива","alternative"),("гранж","grunge"),
    ("фолк","folk"),("классика","classical"),("кантри","country"),
]: RU_TO_EN[g_ru] = g_en

RU_TO_EN.update({
    "гитара":"guitar","бас-гитара":"bass guitar","барабаны":"drums",
    "ударные":"drums","клавишные":"keyboards","пианино":"piano",
    "саксофон":"saxophone","труба":"trumpet","тромбон":"trombone",
    "кларнет":"clarinet","флейта":"flute","скрипка":"violin",
    "виолончель":"cello","контрабас":"double bass",
    "синтезатор":"synthesizer","саксофонист":"saxophonist",
    "гитарист":"guitarist","барабанщик":"drummer","басист":"bassist",
    "пианист":"pianist","трубач":"trumpeter","вокалист":"vocalist",
    "вокал":"vocals","певец":"singer","певица":"singer",
    "вертушки":"turntables","продюсер":"producer",
    "продюсером":"producer","синтезатор":"synthesizer",
    "сломанной":"broken","грифом":"neck","припевах":"choruses",
    "ритм-секция":"rhythm section","бэк-вокал":"backing vocals",
    "пауэр-аккорд":"power chord","обложка":"cover",
    "не хотел":"did not want to",
    "вокалист: Леннон поёт":"vocalist: Lennon sings",
    "свой стиль игры":"his playing style",
    "основал":"founded","написал":"wrote","написана":"was written",
    "Название":"Name","название":"name","концерт":"concert",
    "босса-нова":"bossa nova","босса":"bossa","нова":"nova",
    "кул-джаз":"cool jazz","хард-боп":"hard bop","бибоп":"bebop",
    "боп":"bop","г��ув":"groove","свинг":"swing",
})

RU_TO_EN.update({
    "американский":"American","британский":"British","английский":"English",
    "французский":"French","немецкий":"German","итальянский":"Italian",
    "испанский":"Spanish","португальский":"Portuguese","голландский":"Dutch",
    "шведский":"Swedish","норвежский":"Norwegian","датский":"Danish",
    "финский":"Finnish","исландский":"Icelandic","бразильский":"Brazilian",
    "кубинский":"Cuban","мексиканский":"Mexican","японский":"Japanese",
    "китайский":"Chinese","корейский":"Korean","индийский":"Indian",
    "австралийский":"Australian","канадский":"Canadian","шотландский":"Scottish",
    "ирландский":"Irish","уэльский":"Welsh",
    "русский":"Russian","советский":"Soviet",
    "греческий":"Greek","турецкий":"Turkish",
    "польский":"Polish","чешский":"Czech","венгерский":"Hungarian",
    "латвийский":"Latvian","литовский":"Lithuanian","румынский":"Romanian",
    "болгарский":"Bulgarian","сербский":"Serbian","хорватский":"Croatian",
})

# Musician names
RU_TO_EN.update({
    "Амели Ленс":"Amelie Lens","Антониу Карлос Жобин":"Antonio Carlos Jobim",
    "Аль Ди Меола":"Al Di Meola","Арт Блэйки":"Art Blakey",
    "Бен Бёмер":"Ben Böhmer","Билли Холидей":"Billie Holiday",
    "Брэд Мелдау":"Brad Mehldau","Бруно Марс":"Bruno Mars",
    "Виз Халифа":"Wiz Khalifa","Дайана Кролл":"Diana Krall",
    "Джек ДеДжонетт":"Jack DeJohnette","Джеймс Тейлор":"James Taylor",
    "Диззи Гиллеспи":"Dizzy Gillespie","Джон Колтрейн":"John Coltrane",
    "Джон Маклафлин":"John McLaughlin","Джордж Бенсон":"George Benson",
    "Дэйв Брубек":"Dave Brubeck","Дюк Эллингтон":"Duke Ellington",
    "Жуан Жилберту":"João Gilberto","Каунт Бейси":"Count Basie",
    "Кейт Буш":"Kate Bush","Клиффорд Браун":"Clifford Brown",
    "Коулмен Хокинс":"Coleman Hawkins","Кристиан Макбрайд":"Christian McBride",
    "Ли Морган":"Lee Morgan","Майлз Дэвис":"Miles Davis",
    "Нина Симон":"Nina Simone","Нора Джонс":"Norah Jones",
    "Пако де Лусия":"Paco de Lucía","Пэт Мэтини":"Pat Metheny",
    "Сара Воан":"Sarah Vaughan","Сесил Тейлор":"Cecil Taylor",
    "Сонни Роллинз":"Sonny Rollins","Стэн Гетц":"Stan Getz",
    "Теллониус Монк":"Thelonious Monk","Тони Уильямс":"Tony Williams",
    "Трэвис Скотт":"Travis Scott","Уинтон Марсалис":"Wynton Marsalis",
    "Уэйн Шортер":"Wayne Shorter","Фредди Хаббард":"Freddie Hubbard",
    "Херби Хэнкок":"Herbie Hancock","Чарли Паркер":"Charlie Parker",
    "Чарльз Мингус":"Charles Mingus","Чик Кориа":"Chick Corea",
    "Элла Фицджеральд":"Ella Fitzgerald","Эрик Придз":"Eric Prydz",
    "Эсперанса Сполдинг":"Esperanza Spalding","Ян Тирсен":"Yann Tiersen",
    "Тайлер, Создатель":"Tyler, the Creator","Сэм Смит":"Sam Smith",
    "Майли Сайрус":"Miley Cyrus","Рианна":"Rihanna",
    "Леди Гага":"Lady Gaga","Бритни Спирс":"Britney Spears",
    "Кристина Агилера":"Christina Aguilera","Тейлор Свифт":"Taylor Swift",
    "Роберт Плант":"Robert Plant","Джимми Пейдж":"Jimmy Page",
    "Джим Моррисон":"Jim Morrison","Курт Кобейн":"Kurt Cobain",
    "Эдди Веддер":"Eddie Vedder","Стивен Тайлер":"Steven Tyler",
    "Мик Джаггер":"Mick Jagger","Кит Ричардс":"Keith Richards",
    "Дэвид Гилмор":"David Gilmour","Роджер Уотерс":"Roger Waters",
    "Фредди Меркьюри":"Freddie Mercury","Брайан Мэй":"Brian May",
    "Эрик Клэптон":"Eric Clapton","Марк Нопфлер":"Mark Knopfler",
    "Дэвид Боуи":"David Bowie","Лемми":"Lemmy",
    "Джо Сатриани":"Joe Satriani","Стив Вай":"Steve Vai",
    "Майкл Джексон":"Michael Jackson","Элтон Джон":"Elton John",
    "Джордж Майкл":"George Michael","Стиви Уандер":"Stevie Wonder",
    "Фил Коллинз":"Phil Collins","Стинг":"Sting",
    "Пол Маккартни":"Paul McCartney","Джон Леннон":"John Lennon",
    "Джордж Харрисон":"George Harrison","Ринго Старр":"Ringo Starr",
    "Боб Дилан":"Bob Dylan","Билли Джоэл":"Billy Joel",
    "Кэрол Кинг":"Carole King","Боно":"Bono",
    "Крис Мартин":"Chris Martin","Том Йорк":"Thom Yorke",
    "Энни Леннокс":"Annie Lennox","Мартин Гор":"Martin Gore",
    "Роберт Смит":"Robert Smith","Моррисси":"Morrissey",
    "Брайан Уилсон":"Brian Wilson","Джимми Хендрикс":"Jimi Hendrix",
    "Карлос Сантана":"Carlos Santana","Би Би Кинг":"B.B. King",
    "Мадди Уотерс":"Muddy Waters","Рэй Чарльз":"Ray Charles",
    "Отис Реддинг":"Otis Redding","Джеймс Браун":"James Brown",
    "Арета Франклин":"Aretha Franklin","Марвин Гэй":"Marvin Gaye",
    "Джонни Кэш":"Johnny Cash","Уитни Хьюстон":"Whitney Houston",
    "Селин Дион":"Celine Dion","Тина Тёрнер":"Tina Turner",
    "Фрэнк Синатра":"Frank Sinatra","Тони Беннетт":"Tony Bennett",
    "Луи Армстронг":"Louis Armstrong","Чет Бейкер":"Chet Baker",
    "Оскар Питерсон":"Oscar Peterson","Нильс Фрам":"Nils Frahm",
    "Жан-Мишель Жарр":"Jean-Michel Jarre","Вангелис":"Vangelis",
    "Брайан Ино":"Brian Eno","Том Уэйтс":"Tom Waits",
    "Джони Митчелл":"Joni Mitchell","Леонард Коэн":"Leonard Cohen",
    "Пол Саймон":"Paul Simon","Ван Моррисон":"Van Morrison",
    "Пинк Флойд":"Pink Floyd","Лед Зеппелин":"Led Zeppelin",
    "Дип Пёрпл":"Deep Purple","Блэк Саббат":"Black Sabbath",
    "Куин":"Queen","Аэросмит":"Aerosmith","Бон Джови":"Bon Jovi",
    "Дайр Стрейтс":"Dire Straits","Деф Леппард":"Def Leppard",
    "Ганз энд Роузес":"Guns N' Roses","Эй Си/Ди Си":"AC/DC",
    "Уайтснейк":"Whitesnake",
    "Барри Манилоу":"Barry Manilow",
    "Аструд":"Astrud","Нил Янг":"Neil Young",
    "Эми Уайнхаус":"Amy Winehouse",
    "Бен Бридвелл":"Ben Bridwell","Дебби Харри":"Debbie Harry",
    "Кортни Лав":"Courtney Love","П-Фанк":"P-Funk",
    "Джонатан Хиггс":"Jonathan Higgs","Клэйпул":"Claypool",
    "Брэд Арнольд":"Brad Arnold","Декстер Холланд":"Dexter Holland",
    "Мэнсон":"Manson","Демарко":"DeMarco",
    "Джастин Салливан":"Justin Sullivan","Бирн":"Byrne",
    "Морелло":"Morello","Том Смит":"Tom Smith",
    "Иэн Маккаллох":"Ian McCulloch","Петруччи":"Petrucci",
    "Дэйв Дэвис":"Dave Davies","Трио":"Trio",
    "Грег Граффин":"Greg Graffin","Брайан Молко":"Brian Molko",
    "Леннокс":"Lennox","О'Риордан":"O'Riordan",
    "Доэрти":"Doherty","Гринвуд":"Greenwood","Корган":"Corgan",
    "Эксл Роуз":"Axl Rose","Ди Снайдер":"Dee Snider",
    "Орбисон":"Orbison","Майк Портной":"Mike Portnoy",
    "Заппа":"Zappa","Скотт Степп":"Scott Stapp",
    "Албарн":"Albarn","Мэтт Беллами":"Matt Bellamy",
    "Фли":"Flea","Донован":"Donovan",
    "Винсент":"Vincent","Игги":"Iggy",
    "Маркус Мамфорд":"Marcus Mumford","Моррисон":"Morrison",
    "Джеймс Мерсер":"James Mercer","Эми Ли":"Amy Lee",
    "Турстон Мур":"Thurston Moore","Зигги Стардаст":"Ziggy Stardust",
    "Риверс Куомо":"Rivers Cuomo","Кейт Пирсон":"Kate Pierson",
    "Бритт Дэниел":"Britt Daniel","Оно":"Ono",
    "Буш":"Bush","Бек":"Beck","Стивенс":"Stevens",
    "Кларк":"Clarke","Джо Перри":"Joe Perry","Томми":"Tommy",
    "Ино":"Eno","Ричардс":"Richards","Джонс":"Jones",
    "Паркер":"Parker","Робинсон":"Robinson","Тейлор":"Taylor",
    "Свенссон":"Svensson","Уильямс":"Williams","Мейсон":"Mason",
    "Слик":"Slick","Грин":"Green","Браун":"Brown",
    "Льюис":"Lewis","Кук":"Cook",
    
    # Esbjörn Svensson Trio (partial fix via Cyrillic)
    "Esbjörn Свенссон Трио":"Esbjörn Svensson Trio",
    "Esbjörn Свенссон":"Esbjörn Svensson",
})

# Sort by length desc and build regex
sorted_items = sorted(RU_TO_EN.items(), key=lambda x: -len(x[0]))
FIX_RE = re.compile('|'.join(re.escape(k) for k, _ in sorted_items))

cyr_fixes = 0
for q in en_qs:
    for field in ('text', 'explanation'):
        old = q.get(field, '')
        new = FIX_RE.sub(lambda m: RU_TO_EN[m.group(0)], old)
        if old != new:
            q[field] = new
            cyr_fixes += 1
    for i, opt in enumerate(q.get('options', [])):
        new = FIX_RE.sub(lambda m: RU_TO_EN[m.group(0)], opt)
        if opt != new:
            q['options'][i] = new
            cyr_fixes += 1

print(f"Cyrillic fixes: {cyr_fixes}")

# =========================================
# STEP 2: Fix year questions ("When was / When did / What year was")
# =========================================
print("\nSTEP 2: Fix year questions")

year_when_phrases = ['when was', 'when did', 'in what year', 'what year was']
year_fixed = 0
year_source_changed = 0

for q in en_qs:
    qid = q['id']
    ru_q = ru_lookup.get(qid)
    if not ru_q:
        continue
    text = q.get('text', '').lower()
    if not any(p in text for p in year_when_phrases):
        continue
    
    ru_ci = ru_q.get('correctIndex', -1)
    ru_opts = ru_q.get('options', [])
    if not (0 <= ru_ci < len(ru_opts)):
        continue
    correct_year = str(ru_opts[ru_ci])
    if not year_pat.match(correct_year):
        continue  # RU also doesn't have a year
    
    en_opts = q.get('options', [])
    en_ci = q.get('correctIndex', -1)
    if not (0 <= en_ci < len(en_opts)):
        continue
    if en_opts[en_ci] == correct_year:
        continue  # already correct
    
    if correct_year in en_opts:
        q['correctIndex'] = en_opts.index(correct_year)
        year_fixed += 1
    else:
        old_val = en_opts[en_ci]
        en_opts[en_ci] = correct_year
        year_source_changed += 1

print(f"Year fixes: {year_fixed} (CI change) + {year_source_changed} (option replacement)")

# SAVE MIDPOINT
with open(EN_PATH, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(en_pack, f, ensure_ascii=False, indent=1)
    f.write('\n')
print("Saved (intermediate)")

# Reload to make sure Step 3 works with clean data
with open(EN_PATH, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)
en_qs = en_pack['questions']

# =========================================
# STEP 3: Fix explanation-answer mismatches
#      BUT only where explanation mentions exactly 1 option
#      AND NOT for year questions (already fixed in step 2)
# =========================================
print("\nSTEP 3: Fix explanation-answer mismatches (non-year only)")

expl_fixes = 0
for q in en_qs:
    text = q.get('text', '').lower()
    is_year_question = any(p in text for p in year_when_phrases)
    
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    ci = q.get('correctIndex', -1)
    
    if len(opts) != 4:
        continue
    
    matched = []
    for i, opt in enumerate(opts):
        if len(opt) < 3:
            continue
        if opt in expl:
            matched.append(i)
    
    if len(matched) == 1:
        correct_idx = matched[0]
        if ci != correct_idx:
            # Skip year questions - they're handled above
            if is_year_question:
                continue
            q['correctIndex'] = correct_idx
            expl_fixes += 1

print(f"Explanation-based fixes: {expl_fixes}")

# =========================================
# VERIFICATION
# =========================================
print("\n=== VERIFICATION ===")
has_cyr = sum(1 for q in en_qs 
              if any(cyr.search(str(q.get(f,''))) or any(cyr.search(str(o)) for o in q.get('options',[])) 
                     for f in ('text','explanation')))
print(f"Questions with Cyrillic: {has_cyr}")

# Still broken year?
still_broken = 0
for q in en_qs:
    text = q.get('text', '').lower()
    if not any(p in text for p in year_when_phrases):
        continue
    ci = q.get('correctIndex', -1)
    opts = q.get('options', [])
    if ci >= 0 and ci < len(opts) and not year_pat.match(str(opts[ci])):
        still_broken += 1
        if still_broken <= 5:
            print(f"  STILL BROKEN YEAR: {q['id']}: opts[ci]={opts[ci]} text={q['text'][:60]}")

print(f"Remaining broken year questions: {still_broken}")

# Check explanation consistency
inconsistent = 0
for q in en_qs[:500]:
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    ci = q.get('correctIndex', -1)
    if 0 <= ci < len(opts):
        correct_answer = opts[ci]
        if len(correct_answer) >= 3 and correct_answer not in expl:
            inconsistent += 1

print(f"First 500: correct answer not in explanation: {inconsistent}")

ci_dist = Counter(q['correctIndex'] for q in en_qs)
print(f"correctIndex distribution: {dict(sorted(ci_dist.items()))}")

# =========================================
# SAVE FINAL
# =========================================
print("\n=== SAVE ===")
with open(EN_PATH, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(en_pack, f, ensure_ascii=False, indent=1)
    f.write('\n')
print("Saved!")