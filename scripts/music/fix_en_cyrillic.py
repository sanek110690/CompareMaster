#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix Russian text in EN questions file for music edition.

The generator used Russian genre/instrument/name values in EN templates.
This script translates them back to English using longest-match-first replacement.
"""

import json, re, os, io

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EN_PATH = os.path.join(BASE_DIR, "app", "src", "music", "assets", "questions-en.json")

# ─── TRANSLATION DICT: Russian → English (longest key first for matching) ───
# All replacements in one unified dict so longest match always wins

RU_TO_EN = {
    # === Genres (these appear in "{gen}" template expansions) ===
    "авангардный джаз": "avant-garde jazz",
    "альтернативный метал": "alternative metal",
    "биг-бит": "big beat",
    "бит": "beat",
    "дабстеп": "dubstep",
    "данс-панк": "dance-punk",
    "даунтемпо": "downtempo",
    "джаз-фанк": "jazz funk",
    "джаз-фьюжн": "jazz fusion",
    "джаз-хип-хоп": "jazz hip-hop",
    "джаз": "jazz",
    "джен": "djent",
    "дип-хаус": "deep house",
    "дрим-транс": "dream trance",
    "индастриал-метал": "industrial metal",
    "индастриал": "industrial",
    "краутрок": "krautrock",
    "маткор": "mathcore",
    "мелодик-дэт-метал": "melodic death metal",
    "мелодик-техно": "melodic techno",
    "металкор": "metalcore",
    "мировой джаз": "world jazz",
    "модальный джаз": "modal jazz",
    "нойз-рок": "noise rock",
    "ну-джаз": "nu jazz",
    "ню-метал": "nu-metal",
    "нью-эйдж": "new age",
    "пауэр-метал": "power metal",
    "пост-боп": "post-bop",
    "пост-рок": "post-rock",
    "прогрессив-метал": "progressive metal",
    "прогрессив-рок": "progressive rock",
    "прогрессив-хаус": "progressive house",
    "ритм-энд-блюз": "rhythm and blues",
    "симфо-блэк-метал": "symphonic black metal",
    "симфо-метал": "symphonic metal",
    "скандинавский джаз": "Scandinavian jazz",
    "современная классика": "modern classical",
    "соул-джаз": "soul jazz",
    "стоунер-рок": "stoner rock",
    "техничный дэт-метал": "technical death metal",
    "трип-хоп": "trip-hop",
    "трэш-метал": "thrash metal",
    "UK-гэраж": "UK garage",
    "фолк-метал": "folk metal",
    "фолктроника": "folktronica",
    "французский хаус": "French house",
    "фри-джаз": "free jazz",
    "фри-фанк": "free funk",
    "фьючер-басс": "future bass",
    "хэви-метал": "heavy metal",
    "хип-хоп": "hip-hop",
    "электро-хаус": "electro house",
    "эмбиент-хаус": "ambient house",
    "эмбиент": "ambient",
    "симфо-блэк": "symphonic black",
    "прогрессив": "progressive",
    "мелодик": "melodic",
    "вокальный": "vocal",
    "классика": "classical",
    "технологический": "technological",
    "скандинавский": "Scandinavian",
    "современная": "modern",
    "экспериментальный": "experimental",
    "авангардный": "avant-garde",
    "альтернативный": "alternative",
    "трэш": "thrash",
    "симфо": "symphonic",
    "дэт": "death",
    "рэп": "rap",
    "рок": "rock",
    "поп": "pop",
    "метал": "metal",
    "блюз": "blues",
    "соул": "soul",
    "фанк": "funk",
    "свинг": "swing",
    "гранж": "grunge",
    "регги": "reggae",
    "ска": "ska",
    "кантри": "country",
    "фолк": "folk",
    "госпел": "gospel",
    "транс": "trance",
    "техно": "techno",
    "хаус": "house",
    "рэгги": "reggae",

    # === Instruments (template "{inst}" expansions) ===
    "бас-гитара": "bass",
    "контрабас": "double bass",
    "саксофон": "saxophone",
    "тромбон": "trombone",
    "труба": "trumpet",
    "скрипка": "violin",
    "виолончель": "cello",
    "пианино": "piano",
    "клавиши": "keyboards",
    "барабаны": "drums",
    "ударные": "drums",
    "вокал": "vocals",
    "гитара": "guitar",
    "бас": "bass",

    # === Full artist/member names that appear in Cyrillic ===
    "Авиакатастрофа 3 февраля 1959-го": "Plane crash of February 3, 1959",
    "Группа The Pips": "The group The Pips",
    "Флей вдохновился выступлением группы Fear": "Flea was inspired by a Fear concert",
    "Робинзон": "Robinson",
    "Песня": "Song",
    "Нора Джонс": "Norah Jones",
    "Майлз Дэвис": "Miles Davis",
    "Дайана Кролл": "Diana Krall",
    "Крис Ботти": "Chris Botti",
    "Сан Ра": "Sun Ra",
    "Фараон Сандерс": "Pharoah Sanders",
    "Орнетт Коулман": "Ornette Coleman",
    "Брэнфорд Марсалис": "Branford Marsalis",
    "Стейси Кент": "Stacey Kent",
    "Мадлен Пейру": "Madeleine Peyroux",
    "Мелоди Гардо": "Melody Gardot",
    "Бенджамин Бернли": "Benjamin Burnley",
    "Адам Гонтье": "Adam Gontier",
    "Брок Бранилья": "Brock Braniglia",
    "Деррик Мэй": "Derrick May",
    "Джон Мелленкамп": "John Mellencamp",
    "Бугге Весселтофт": "Bugge Wesseltoft",
    "Фрэнк Оушен": "Frank Ocean",
    "Нина Кравиц": "Nina Kraviz",
    "Тома Бангальтер": "Thomas Bangalter",
    "Ричард Д. Джеймс": "Richard D. James",
    "Джоэл Циммерман": "Joel Zimmerman",
    "Борис Брейча": "Boris Brejcha",
    "Пол ван Дайк": "Paul van Dyk",
    "Роберт Майлз": "Robert Miles",
    "Ричи Хоутин": "Richie Hawtin",
    "Макс Рихтер": "Max Richter",
    "Людовико Эйнауди": "Ludovico Einaudi",
    "Клаус Шульце": "Klaus Schulze",
    "Микаэль Окерфельдт": "Mikael Åkerfeldt",
    "М. Шэдоус": "M. Shadows",
    "Оливер Сайкс": "Oliver Sykes",
    "Серж Танкян": "Serj Tankian",
    "Тиёсто": "Tiësto",
    "Ханси Кюрш": "Hansi Kürsch",
    "Туомас Холопайнен": "Tuomas Holopainen",
    "Симоне Симонс": "Simone Simons",
    "Шарон ден Адель": "Sharon den Adel",
    "Бьорн Стрид": "Björn Strid",
    "Михаэль Киске": "Michael Kiske",
    "Тимо Котипельто": "Timo Kotipelto",
    "Кай Хансен": "Kai Hansen",
    "Стив Харрис": "Steve Harris",
    "Лемми": "Lemmy",
    "Армин ван Бюрен": "Armin van Buuren",
    
    # === Large name mappings that also handle single-word ===
    # These must come AFTER longer patterns to let the long form win
    "Скотт Уэй": "Scott Weiland",
    "Скотт Хансен": "Scott Hansen",
    "Эсбьёрн": "Esbjörn",
    "Ануар": "Anouar",
    "Авишай": "Avishai",
    "Тигран": "Tigran",
    "Хироми": "Hiromi",
    "Нильс Фрам": "Nils Frahm",
    "Нильс Петтер": "Nils Petter",
    "Терье Рипдал": "Terje Rypdal",
    "Кетиль Бьёрнстад": "Ketil Bjørnstad",
    "Дитер Мёбиус": "Dieter Moebius",
    "Эдгар Фрезе": "Edgar Froese",
    "Ирмин Шмидт": "Irmin Schmidt",
    "Флориан Фрике": "Florian Fricke",
    "Михаэль Ротер": "Michael Rother",
    "Джоно Грант": "Jono Grant",
    "Трейси Торн": "Tracey Thorn",
    "Макси Джазз": "Maxi Jazz",
    "Роберто Кончина": "Roberto Concina",
    "Карл Хайд": "Karl Hyde",
    "Барни Гринуэй": "Barney Greenway",
    "Зак де ла Роча": "Zack de la Rocha",
    "Кригель Гланцман": "Chrigel Glanzmann",
    "Кристофер Боуз": "Christopher Bowes",
    "Варг Викернес": "Varg Vikernes",
    "Аттила Чигар": "Attila Csihar",
}
# Sort by length desc so longest match wins
sorted_items = sorted(RU_TO_EN.items(), key=lambda x: -len(x[0]))
# Build a single regex that matches any Russian key
pattern = '(' + '|'.join(re.escape(k) for k, _ in sorted_items) + ')'
FIX_RE = re.compile(pattern)

def fix(text):
    """Replace all Russian text with English equivalents."""
    return FIX_RE.sub(lambda m: RU_TO_EN[m.group(1)], text)


def main():
    with io.open(EN_PATH, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    questions = pack['questions']
    fixes = 0
    for q in questions:
        for field in ('text', 'explanation'):
            old = q.get(field, '')
            new = fix(old)
            if old != new:
                q[field] = new
                fixes += 1
        
        options = q.get('options', [])
        for i, opt in enumerate(options):
            new = fix(opt)
            if opt != new:
                options[i] = new
                fixes += 1
    
    print(f"Fixed {fixes} fields across {len(questions)} questions")
    
    # Save
    with io.open(EN_PATH, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print("Saved to", EN_PATH)
    
    # Verify what remains
    cyr = re.compile(r'[а-яА-ЯёЁ]')
    remain = []
    for q in questions:
        for field in ('text', 'explanation'):
            v = str(q.get(field, ''))
            if cyr.search(v):
                remain.append(f"[{field}] {v[:120]}")
        for opt in q.get('options', []):
            if cyr.search(str(opt)):
                remain.append(f"[opt] {str(opt)[:120]}")
    
    print(f"\nRemaining Cyrillic fields: {len(remain)}")
    if remain:
        print("Samples:")
        for s in remain[:20]:
            print(f"  - {s}")


if __name__ == '__main__':
    main()