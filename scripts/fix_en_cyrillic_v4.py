#!/usr/bin/env python3
"""Fix remaining Cyrillic names in EN music pack.

Some names and mixed-script strings need mapping.
"""

import json, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'fix_en_cyrillic_v4_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

NAME_FIXES = {
    'Джордж «Корпсгриндер»': 'George "Corpsegrinder"',
    'Йонне Ярвеля': 'Jonne Järvelä',
    'П‑Фанк': 'P-Funk',
    'Песня': 'Song',
    'Песня 1976 года': 'Song from 1976',
    'Зигги Стардаст': 'Ziggy Stardust',
    'Сindie Уилсон': 'Cindy Wilson',
    'Kate Pierson и Сindie Уилсон': 'Kate Pierson and Cindy Wilson',
    'Синдром': 'Syndrome',
    'Синтезатор': 'Synthesizer',
    'Звук монет и кассового аппарата': 'Sound of coins and cash register',
    'Отель на обложке': 'Hotel on the cover',
    'Пауэр-аккорд': 'Power chord',
    'Рифф 1972 года': 'Riff from 1972',
    'Рифф Smoke on the Water (1972)': 'Riff from Smoke on the Water (1972)',
    'Авиакатастрофа 3 февраля 1959-го': 'Plane crash on February 3, 1959',
    'Группа The Pips': 'The group The Pips',
    # Mixed-script sentences that need partial translation
    'Идея пришла от сестры Ангуса': "Idea came from Angus' sister",
    'Кобейн признался: Nevermind': 'Cobain admitted: Nevermind',
    'Выступление Queen в Wembley стало лучшим в истории Live Aid': "Queen's Wembley performance became the best in Live Aid history",
    'Клайн разбилась в 1963-м в 30 лет. Crazy': 'Cline died in a crash in 1963 at age 30. Crazy',
    'Спрингстин решал все вопросы группы сам': 'Springsteen handled all band matters himself',
    'Doherty и Барат': 'Doherty и Barat',
    'Label Motown did not want to выпускать What\'s Going On': "Label Motown did not want to release What's Going On",
    'Pornography записан в депрессии на наркотиках. Обложка': 'Pornography was recorded in depression on drugs. Cover',
    'Romy Madley Croft и Oliver Sim. xx (2009)': 'Romy Madley Croft and Oliver Sim. xx (2009)',
    'Флей вдохновился выступлением группы Fear': 'Flea was inspired by a Fear performance',
    'Участники закончили Колумбийский университет. Ezra Koenig': 'Members graduated from Columbia University. Ezra Koenig',
    'Turner сбежала от Ike с долгами. Private Dancer (1984)': 'Turner fled Ike with debts. Private Dancer (1984)',
    'Photograph was written с Харрисоном. Ринго': 'Photograph was written with Harrison. Ringo',
    'Ковердэйл собрал Whitesnake в 1978-м. Here I Go Again': 'Coverdale formed Whitesnake in 1978. Here I Go Again',
    'Dave Davies пrockолол динамик бритвой': 'Dave Davies slashed his speaker with a razor',
    "O'Riordan использовала Irish йодль в choruses": "O'Riordan used Irish yodel in choruses",
    'Debbie Harry читает rap в Rapture (1981). Grandmaster Flash': 'Debbie Harry raps in Rapture (1981). Grandmaster Flash',
    'Ябс присоединился к Scorpions в 1978-м. Его Flying V': 'Jabs joined Scorpions in 1978. His Flying V',
    'Axl Rose wrote песню в 1986-м, выпустили в 1991-м. Клип': 'Axl Rose wrote the song in 1986, released in 1991. Video',
    'Дебют Interpol (2002)': 'Interpol debut (2002)',
    'Создана producer Лиамом Хоулеттом. Firestarter (1996)': 'Created by producer Liam Howlett. Firestarter (1996)',
    'Albarn создал Gorillaz в 1998-м': 'Albarn created Gorillaz in 1998',
    'Песня was written guitaristом Бахманом. Заикание в припеве': 'Song was written by guitarist Bachman. Stutter in chorus',
    'Грол записал первый альбом один': 'Grohl recorded the first album alone',
    'Уотерс ненавидит войну. The Wall': 'Waters hates war. The Wall',
    'Kim Gordon и Thurston Moore. Daydream Nation (1988)': 'Kim Gordon and Thurston Moore. Daydream Nation (1988)',
    'Harvest записан в амбаре с оркестром. Heart of Gold': 'Harvest recorded in a barn with orchestra. Heart of Gold',
    'The Beatles перепели Twist and Shout. Shout': 'The Beatles covered Twist and Shout. Shout',
    "Jim Morrison найден мёртвым в ванне. Причина": 'Jim Morrison found dead in bathtub. Cause',
    'Четвёртый альбом Queen (1975) с Bohemian Rhapsody. Name': "Queen's fourth album (1975) with Bohemian Rhapsody. Name",
    'Loveless стоил £250 000': 'Loveless cost £250,000',
    'Sgt. Pepper обошёлся в £25 000': 'Sgt. Pepper cost £25,000',
    'Stevens принял ислам в 1977-м. Father and Son (70)': 'Stevens converted to Islam in 1977. Father and Son (70)',
    'Sam Moore и Dave Prater': 'Sam Moore and Dave Prater',
    'Andy Bell (vocals) и Vince Clarke (synthesizer). Clarke': 'Andy Bell (vocals) and Vince Clarke (synthesizer). Clarke',
    'Грол записал первый альбом Foo Fighters один': 'Grohl recorded the first Foo Fighters album alone',
    'Дебют Boston (1976) разошёлся тиражом 17 млн': 'Boston debut (1976) sold 17 million copies',
    'Песня разделена popолам': 'Song split in half',
    'Альбом номинировался на 7 Грэмми. 1979': 'Album nominated for 7 Grammys. 1979',
    'Steven Tyler и Joe Perry': 'Steven Tyler and Joe Perry',
    'Trio из Бангора. Tourist History (2010)': 'Trio from Bangor. Tourist History (2010)',
    'Тексты Мэтта Бернингера': "Matt Berninger's lyrics",
    'Группа записала 21 хит в топ-10. Name': 'Band recorded 21 top-10 hits. Name',
    'Label хотел хит': 'Label wanted a hit',
    'Stills wrote Judy Blue Eyes о Joni Mitchell. Ohio': 'Stills wrote Judy Blue Eyes about Joni Mitchell. Ohio',
    'Последний concert The Beatles': "The Beatles' last concert",
    'Леннон-Маккартни': 'Lennon-McCartney',
    'Clapton ушёл из-за коммерции, Beck': 'Clapton left due to commercialism, Beck',
    'Dan Auerbach и Patrick Carney. El Camino (2011)': 'Dan Auerbach and Patrick Carney. El Camino (2011)',
    'Morrissey founded The Smiths в 1982-м. Его текст': 'Morrissey founded The Smiths in 1982. His lyrics',
    'Running on Empty (1977) записан во время тура': 'Running on Empty (1977) recorded during a tour',
    'Карин и Улаф Драйер. Deep Cuts (2003)': 'Karin and Olaf Dreijer. Deep Cuts (2003)',
}

cyr = re.compile(r'[а-яёА-ЯЁ]')

path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-en.json')
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)

qs = pack['questions']

# Sort by length desc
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
remaining_opts = set()
for q in qs:
    text = q.get('text', '')
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    for o in opts:
        if cyr.search(o):
            remaining_opts.add(o)
    if cyr.search(text) or cyr.search(expl) or any(cyr.search(o) for o in opts):
        remaining += 1

log(f"\nQuestions with remaining Cyrillic: {remaining}")
log(f"Distinct remaining Cyrillic options: {len(remaining_opts)}")

if remaining_opts:
    log("\nStill left:")
    for o in sorted(remaining_opts):
        log(f'  "{o}"')

if fixes['text'] + fixes['expl'] + fixes['opt'] > 0:
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(tmp, path)
    log('\nSaved!')

OUT.close()
print(f'Done - opt={fixes["opt"]}, remaining={remaining}')