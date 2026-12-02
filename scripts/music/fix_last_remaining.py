#!/usr/bin/env python3
"""Fix the last remaining Cyrillic strings in EN JSON using raw byte matching."""

import json, re, os, sys

EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")

with open(EN_PATH, 'rb') as f:
    data = f.read()

# Find all Cyrillic-containing strings in the file
# Work on the decoded text
text = data.decode('utf-8')

fixes = {
    # П‑Фанк: hyphen is Unicode U+2011 NON-BREAKING HYPHEN
    'П\u2011Фанк': 'P-Funk',
    # выпускать 
    'выпускать': 'release',
    'выпуска': 'release',
    # Mixed corruption cases - replace the whole string
    "Dave Davies проколол динамик бритвой": "Dave Davies pierced a speaker with a razor",
    "Dave Davies prockolol динамик бритвой": "Dave Davies pierced a speaker with a razor",
    "Dave Davies prockолол динамик бритвой": "Dave Davies pierced a speaker with a razor",
    # продюсером
    'продюсером': 'producer',
    # Доnovaн -> Donovan
    'Донован': 'Donovan',
    'Доноvан': 'Donovan',
    'Доnovан': 'Donovan',
    # Morrissey
    'Morrissey основал The Smiths в 1982-м. Его текст': "Morrissey founded The Smiths in 1982. His lyrics",
    'Morrissey основал': 'Morrissey founded',
    'основал': 'founded',
    'Его текст': 'His lyrics',
    # Song разделена пополам
    'разделена пополам': 'is split in half',
    'пополам': 'in half',
    'разделена': 'is split',
    # Создана продюсером Лиамом Хоулеттом
    'Создана продюсером Лиамом Хоулеттом. Firestarter': 'Created by producer Liam Howlett. Firestarter',
    'продюсером Лиамом Хоулеттом': 'by producer Liam Howlett',
    # Stills
    'Stills написал Judy Blue Eyes о Joni Mitchell. Ohio': "Stills wrote Judy Blue Eyes about Joni Mitchell. Ohio",
    'написал': 'wrote',
    # Зигги 
    'Зигги': 'Ziggy',
    # Queen
    'Queen\'s fourth album (1975) with Bohemian Rhapsody. Название': "Queen's fourth album (1975) with Bohemian Rhapsody. Name",
    'Название': 'Name',
    # Джон Bon Jovi
    'Джон Bon Jovi': 'Jon Bon Jovi',
    # Andy Bell
    'Andy Bell (vocals) и Vince Clarke (synthesizer). Clarke': "Andy Bell (vocals) and Vince Clarke (synthesizer). Clarke",
    # Song разделена popолам
    'Song разделена': 'Song is split',
    # Moore
    'Kim Gordon и Thurston Moore': 'Kim Gordon and Thurston Moore',
    'Thurston Moore. Daydream Nation': "Thurston Moore. Daydream Nation",
    # and
    'Steven Tyler и Joe Perry': 'Steven Tyler and Joe Perry',
    # Заикание в припеве
    'Заикание в припеве': 'Stutter in the chorus',
    # Рифф
    'Рифф': 'The riff from',
    # Штурм
    'Штурм': "Sturm",
    'O\'Riordan used Irish yodel в choruses': "O'Riordan used Irish yodel in choruses",
    'Schism\'«the sound of two pieces», написан на': "Schism, written about",
    'Photograph написана с Харрисоном': 'Photograph was written with Harrison',
    'написана': 'was written',
    # Леннон-Маккартни
    'Леннон-Маккартни': 'Lennon-McCartney',
    # The Beatles
    'The Beatles перепели Twist and Shout': 'The Beatles covered Twist and Shout',
    # Loveless
    'Loveless стоил': 'Loveless cost',
    # Слик
    'Слик': 'Slick',
    # Turner
    'Turner сбежала от Ike': 'Turner fled from Ike',
    # лейбл
    'Лейбл Motown не хотел выпускать': "Motown didn't want to release",
    'не хотел': "didn't want to",
    # остальные
    'вокалист: Леннон поёт': "vocalist: Lennon sings",
    'свой стиль игры': "his playing style",
    'ритм-секция': "rhythm section",
    'Стивенс принял ислам в 1977-м': "Stevens converted to Islam in 1977",
    'Тексты Мэтта Бернингера': "Lyrics by Matt Berninger",
    'Альбом номинировался на 7 Грэмми. 1979': "Album nominated for 7 Grammys. 1979",
    'Дебют Boston (1976) разошёлся тиражом 17 млн': "Boston's debut (1976) sold 17 million copies",
    'Группа записала 21 хит в топ-10. Название': "Band recorded 21 top-10 hits. Name",
    'Последний концерт The Beatles': "The Beatles' last concert",
    'Harvest записан в амбаре с оркестром': "Harvest was recorded in a barn with an orchestra",
    'Албарн создал Gorillaz в 1998-м': "Albarn created Gorillaz in 1998",
    'Coverdale собрал Whitesnake': "Coverdale formed Whitesnake",
    'Участники закончили Колумбийский университет': "Members graduated from Columbia University",
    'Бэк-вокал': "Backing vocals",
    'Пауэр-аккорд': "Power chord",
    'Создана': "Created",
    'Валлиец Кейл': "Welshman Cale",
    'Томми': "Tommy",
    'Оно': "Ono",
    'Отель на обложке': "Hotel on the cover",
    'сломанной': "broken",
    'грифом': "neck",
    'концерт': "concert",
    'продюсера': "producer's",
    'обложка': "the cover",
}

applied = 0
for ru, en in fixes.items():
    if ru in text:
        text = text.replace(ru, en)
        applied += 1

# Save back
with open(EN_PATH, 'w', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(f"\nApplied {applied} fixes")

# Final check
cyr = re.compile(r'[а-яёА-ЯЁ]')
matches = cyr.findall(text)
if matches:
    # Find remaining lines
    lines = text.split('\n')
    remaining = []
    for i, line in enumerate(lines, 1):
        if cyr.search(line):
            remaining.append((i, line.strip()[:120]))
    print(f"\nRemaining Cyrillic lines: {len(remaining)}")
    for line_no, content in remaining:
        # Show safe ASCII only
        safe = content.encode('ascii', 'replace').decode('ascii')
        print(f"  L{line_no}: {safe}")
else:
    print("No remaining Cyrillic!")