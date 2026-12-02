#!/usr/bin/env python3
"""Fix ALL remaining Cyrillic in EN music pack options.

The v1+v2 scripts didn't catch all cases because of:
1. Case sensitivity: Cyrillic words like 'Бугге' vs 'бугге'
2. Mixed Latin/Cyrillic names like 'Astrud Жилберту', 'Кори Taylor'
3. Many proper names not in the mapping

Strategy: Build complete translation table from the 282 distinct Cyrillic option strings.
"""

import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_en_cyrillic_v3_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

# Comprehensive Cyrillic→English name mapping for musician names in EN options
# Key = Cyrillic version as it appears in the JSON, Value = English version
NAME_FIXES = {
    # === JAZZ ===
    'Бугге Весселтофт': 'Bugge Wesseltoft',
    'Арти Шоу': 'Artie Shaw',
    'Кетиль Бьёрнстад': 'Ketil Bjørnstad',
    'Рональд Шеннон Джексон': 'Ronald Shannon Jackson',
    'Арильд Андерсен': 'Arild Andersen',
    'Крис Поттер': 'Chris Potter',
    'Мелоди Гардо': 'Melody Gardot',
    'Стейси Кент': 'Stacey Kent',
    'Гораций Силвер': 'Horace Silver',
    'Мадлен Пейру': 'Madeleine Peyroux',
    'Гленн Миллер': 'Glenn Miller',
    'Тигран Амасян': 'Tigran Hamasyan',
    'Кенни Гарретт': 'Kenny Garrett',
    'Джошуа Редман': 'Joshua Redman',
    'Astrud Жилберту': 'Astrud Gilberto',
    'Бенни Гудмен': 'Benny Goodman',
    'Бад Пауэлл': 'Bud Powell',
    'Декстер Гордон': 'Dexter Gordon',
    'Эсбьёрн Svensson': 'Esbjörn Svensson',
    'Стэнли Clarke': 'Stanley Clarke',
    'Sasha Ринг': 'Sasha Rinz',
    'Норман Cook': 'Norman Cook',
    'Джо Завинул': 'Joe Zawinul',
    'Бьорн Стрид': 'Bjørnstad Strid',  # Actually this is likely Ketil's partner
    'Кейллат': 'Keilat',
    # === METAL / ROCK ===
    'Серж Танкян': 'Serj Tankian',
    'Дитер Мёбиус': 'Dieter Moebius',
    'Микаэль Окерфельдт': 'Mikael Åkerfeldt',
    'Андерс Фриден': 'Anders Fridén',
    'Иан Кёртис': 'Ian Curtis',
    'Алекси Лайхо': 'Alexi Laiho',
    'Тилль Линдеман': 'Till Lindemann',
    'Анжела Госсов': 'Angela Gossow',
    'Тим Ламбезис': 'Tim Lambesis',
    'Оливер Сайкс': 'Oliver Sykes',
    'Тимо Котипельто': 'Timo Kotipelto',
    'Брет Хофман': 'Brett Hoffman',
    'Ховард Лоуренс': 'Howard Lawrence',
    'Гаспар Оже': 'Gaspard Augé',
    'Сонни Мур': 'Sonny Moore',
    'Брэнн Дейлор': 'Brann Dailor',
    'Трей Азагтот': 'Trey Azagthoth',
    'Яри Мянпя': 'Jari Mäenpää',
    'Дэвид Дрейман': 'David Draiman',
    'Мэттью Так': 'Matthew Tuck',
    'Милле Петроцца': 'Mille Petrozza',
    'Варг Викернес': 'Varg Vikernes',
    'Кристофер Боуз': 'Christopher Bowes',
    'Свейн Берге': 'Svein Berge',
    'Милан Менассе': 'Milan Menasse',
    'Симоне Симонс': 'Simone Simons',
    'Джейкоб Бэннон': 'Jacob Bannon',
    'Ронни Джеймс Дио': 'Ronnie James Dio',
    'Карл Сандерс': 'Karl Sanders',
    'Джош Омм': 'Josh Ohm',
    'Чак Билли': 'Chuck Billy',
    'Квортон': 'Quorthon',
    'Джон Тарди': 'John Tardy',
    'Микаэль Станне': 'Mikael Stanne',
    'Шмайр': 'Schmier',
    'Джо Дюплантье': 'Joe Duplantier',
    'Михаэль Киске': 'Michael Kiske',
    'Ральф Хюттер': 'Ralf Hütter',
    'Майкл Сэндисон': 'Michael Sandison',
    'Мики Берени': 'Mickie Berenyi',
    'Флориан Фрике': 'Florian Fricke',
    'Сьюзи Сью': 'Siouxsie Sioux',
    'Эдгар Фрезе': 'Edgar Froese',
    'Дэн Снейт': 'Dan Snaith',
    'Роберт Дель Ная': 'Robert Del Naja',
    'Роб Хэлфорд': 'Rob Halford',
    'Роб Зомби': 'Rob Zombie',
    'Аттила Чигар': 'Attila Csihar',
    'Даймбэг Даррелл': 'Dimebag Darrell',
    'Нефал': 'Nefal',
    'Шарон ден Adele': 'Sharon den Adel',
    'Шаграт': 'Shagrath',
    'Эл Йоргенсен': 'Al Jourgensen',
    'Бертон Белл': 'Burton Bell',
    'Мейнард Кинэн': 'Maynard Keenan',
    'Сатир': 'Satyr',
    'Чино Морено': 'Chino Moreno',
    'Ховард Jones': 'Howard Jones',
    'Робб Fleaнн': 'Robb Flynn',
    'Карпентер Брут': 'Carpenter Brut',
    'Александр Рида': 'Alexander Ridha',
    'Том Роулендс': 'Tom Rowlands',
    'Ричард Д. Джеймс': 'Richard D. James',
    'Киран Хебден': 'Kieran Hebden',
    'Макси Джазз': 'Maxi Jazz',
    'Ирмин Шмидт': 'Irmin Schmidt',
    'Николя Годен': 'Nicolas Godin',
    'Джон Медески': 'John Medeski',
    'Джон Гарсия': 'John Garcia',
    'Туомас Холопайнен': 'Tuomas Holopainen',
    'Барни Greenуэй': 'Barney Greenway',
    'Брюс Дикинсон': 'Bruce Dickinson',
    'Кригель Гланцман': 'Krigel Glantzman',
    'Глен Бентон': 'Glen Benton',
    'Йенс Кидман': 'Jens Kidman',
    'Дэвид Деваль': 'David Dewaele',
    'Бет Гиббонс': 'Beth Gibbons',
    'Майя Бреннан': 'Maya Brennan',
    'Стивен Эллисон': 'Stephen Ellison',
    'Кевин Шилдс': 'Kevin Shields',
    'Ким Гордон': 'Kim Gordon',
    'Тома Бангальтер': 'Thomas Bangalter',
    'Пол Балофф': 'Paul Baloff',
    'Ханси Кюрш': 'Hansi Kürsch',
    'Мэрилин Manson': 'Marilyn Manson',
    'Джеймс Хэтфилд': 'James Hetfield',
    'Джонатан Дэвис': 'Jonathan Davis',
    'Tommy Роджерс': 'Tommy Rogers',
    'Бобби Блиц': 'Bobby Blitz',
    'Саймон Green': 'Simon Green',
    'Андре Таннебергер': 'André Tanneberger',
    'Пол Хартнолл': 'Paul Hartnoll',
    'Бёриал': 'Burial',
    'Нил Халстед': 'Neil Halstead',
    'Нил Барнс': 'Neil Barnes',
    'Чак Шульдинер': 'Chuck Schuldiner',
    'Керри Кинг': 'Kerry King',
    'Грег Пучато': 'Greg Puciato',
    'Михаэль Ротер': 'Michael Rother',
    'Кармин Конте': 'Carmine Conte',
    'Майк Леви': 'Mike Levy',
    'Сэм Картер': 'Sam Carter',
    'Вогг': 'Vogg',
    'Кори Taylor': 'Corey Taylor',
    'Элизабет Фрейзер': 'Elizabeth Fraser',
    'Джон Хопкинс': 'Jon Hopkins',
    'Джеймс Мёрфи': 'James Murphy',
    'Исан': 'Isan',
    'Трики': 'Tricky',
    'Трейси Торн': 'Tracey Thorn',
    'Алис Гласс': 'Alice Glass',
    'Кен Джордан': 'Ken Jordan',
    'Карл Хайд': 'Karl Hyde',
    'Саймон Рэтклифф': 'Simon Ratcliffe',
    'Рэнди Блайт': 'Randy Blythe',
    'Юхан Хегг': 'Johan Hegg',
    'Алекс Патерсон': 'Alex Paterson',
    'Роберто Кончина': 'Roberto Concina',
    'Джоно Грант': 'Jono Grant',
    'Дэйв Гаан': 'Dave Gahan',
    'Пертурбатор': 'Perturbator',
    'Бенджамин Бернли': 'Benjamin Burnley',
    'Big Star Алекса Чилтона': 'Big Star of Alex Chilton',
    'Орландо Уикс': 'Orlando Weeks',
    'Роми Мэдли Крофт': 'Romy Madley Croft',
    'Оливер Сим': 'Oliver Sim',
    'Джоэл Циммерман': 'Joel Zimmerman',
    'Адам Гонтье': 'Adam Gontier',
    'Бrock Бранилья': 'Brock Branilla',
    'Джейми Смит': 'Jamie Smith',
    'Шон Бут': 'Shaun Booth',
    'Лиззи Хейл': 'Lzzy Hale',
    'Зак де ла Роча': 'Zack de la Rocha',
    'М. Шэдоус': 'M. Shadows',
    'Джефф Уокер': 'Jeff Walker',
    'Том Ангелриппер': 'Tom Angelripper',
    'Макс Кавалера': 'Max Cavalera',
    'Аббат': 'Abbath',
    'Крис Иллингворт': 'Chris Illingworth',
    'Рид Андерсон': 'Reid Anderson',
    'Дэйв Мастейн': 'Dave Mustaine',
    'Равн': 'Ravn',
    'Томас Линдберг': 'Thomas Lindberg',
    'Сэм Лоффлер': 'Sam Loeffler',
    'Даг Марч': 'Doug March',
    'Бьорн Стрид': 'Björn Strid',
    'Пол Смит': 'Paul Smith',
    'Лиам Фрэй': 'Liam Fray',
    'Фил Могг': 'Phil Mogg',
    'Лиам Хаулетт': 'Liam Howlett',
    'Ладжон Уизерспун': 'Lajon Witherspoon',
    'Елена Тонра': 'Elena Tonra',
    'Сэк Морей': 'Sac Morey',
    'Молли Рэнкин': 'Molly Rankin',
    'Робин Пекнолд': 'Robin Pecknold',
    'Тьиндер Сингх': 'Tjinder Singh',
    'Люк Притчард': 'Luke Pritchard',
    'Сэм Мур': 'Sam Moore',
    'Дэйв Пратер': 'Dave Prater',
    'Шон Морган': 'Shaun Morgan',
    'Энди Bell': 'Andy Bell',
    'Винс Clarke': 'Vince Clarke',
    'Эрик Кармен': 'Eric Carmen',
    'Алис Купер': 'Alice Cooper',
    'Sasha Ринг': 'Sasha Rinz',
    'Кай Хансен': 'Kai Hansen',
    'Харли Стрен': 'Harley Srohren',
    'Уинстон Макколл': 'Winston McCall',
    'Салли Эрна': 'Sully Erna',
    'Мэтт Хифи': 'Matt Heafy',
    'Tiеsto': 'Tiësto',
    'Кавински': 'Kavinsky',
    'Скотт Хансен': 'Scott Hansen',
    # === Remaining one-off name fixes ===
    'Эния': 'Enya',
    'Крис Иллингворт': 'Chris Illingworth',
    'Джейн\'s Addiction': "Jane's Addiction",
    'Дитер Мёбиус': 'Dieter Moebius',
    'Зигги Стардаст': 'Ziggy Stardust',
    'Бифхарт': 'Beefheart',
    'Файст': 'Feist',
    'Тим Макилрот': 'Tim McIlrath',
    'Ньюсом': 'Newson',
    'Валлиец Кейл': 'Welsh Kail',
    'Джастин Янг': 'Justin Young',
    'Джон Bon Jovi': 'Jon Bon Jovi',
    'Роудс': 'Rhodes',
    'Майклсон': 'Michelson',
    'Харви': 'Harvey',
    'Рейд': 'Reid',
    'Бим': 'Beam',
    'Пикетт': 'Pickett',
    'Нилссон': 'Nilsson',
    'Перкинс': 'Perkins',
    'Рандгрен': 'Rundgren',
    'Клэптон': 'Clapton',
    'Элис Купер': 'Alice Cooper',
    'Бёрд': 'Baird',
    'Кокран': 'Cochran',
    'Барлоу': 'Barlow',
    'Оберст': 'Oberst',
    'Штурм': 'Sturm',
    'Ченселлор': 'Chancellor',
    'Лекман': 'Lekman',
    'Графика': 'Graphic',
    'Альтамонт': 'Altamont',
}

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

qs = pack['questions']

# Build regex from name fixes (sorted by length desc for proper matching)
items = sorted(NAME_FIXES.items(), key=lambda x: -len(x[0]))
FIX_RE = re.compile('|'.join(re.escape(k) for k, _ in items))
fix_lookup = dict(items)

fixes = {"text": 0, "opt": 0, "expl": 0}

def fix_field(text):
    new = FIX_RE.sub(lambda m: fix_lookup[m.group(0)], text)
    return new

for q in qs:
    text = q.get('text', '')
    if cyr.search(text):
        new_text = fix_field(text)
        if new_text != text:
            q['text'] = new_text
            fixes['text'] += 1

    expl = q.get('explanation', '')
    if cyr.search(expl):
        new_expl = fix_field(expl)
        if new_expl != expl:
            q['explanation'] = new_expl
            fixes['expl'] += 1

    for i, opt in enumerate(q.get('options', [])):
        if cyr.search(opt):
            new_opt = fix_field(opt)
            if new_opt != opt:
                q['options'][i] = new_opt
                fixes['opt'] += 1

log(f"Fixes: text={fixes['text']}, options={fixes['opt']}, explanations={fixes['expl']}")

# Verify remaining
remaining = 0
remaining_samples = []
for q in qs:
    text = q.get('text', '')
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    if cyr.search(text) or cyr.search(expl) or any(cyr.search(o) for o in opts):
        remaining += 1
        if remaining <= 20:
            # Find which field
            where = []
            if cyr.search(text): where.append('text')
            if cyr.search(expl): where.append('expl')
            if any(cyr.search(o) for o in opts): where.append('opts')
            remaining_samples.append(f'{q["id"]} [{",".join(where)}]: text="{text[:60]}"')

log(f"\nQuestions with remaining Cyrillic: {remaining}")
for s in remaining_samples:
    log(f'  {s}')

if fixes['text'] + fixes['expl'] + fixes['opt'] > 0:
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, path)
    log('\nSaved!')

OUT.close()
print(f'Done - text={fixes["text"]}, options={fixes["opt"]}, remaining={remaining}')