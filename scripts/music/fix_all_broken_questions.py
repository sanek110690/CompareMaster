#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Комплексный фикс 1570 бракованных вопросов в музыке.

Категории:
  HOW_MANY_ALBUMS (466)     — переформулируем через альбом из explanation
  PARTICIPANT_STYLE_BAD (447) — опции-инструменты → альбомный вопрос + подмена опций
  INSTRUMENT_GOOD_OPTS (248) — только грамматика "гитара"→"гитаре"
  INSTRUMENT_BAD_OPTS (208)  — опции-инструменты → альбомный вопрос + подмена опций
  VAGUE_YEAR (201)           — добавляем исполнителя из explanation в вопрос
"""

import re, csv, io, os, sys, glob, json, random

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(SCRIPT_DIR)),
                          "app", "src", "music", "assets")

INSTRUMENT_NAMES = {'гитара', 'бас', 'барабаны', 'вокал', 'пианино', 'синтезатор',
                    'бас-гитара', 'вертушки', 'продюсер', 'MC', 'гитарист', 'пианист'}

RU_ALBUM_RE = re.compile(r'выпустивш[ая]я\s+(.+?)\s+в\s+\d{4}', re.UNICODE)
EN_ALBUM_RE = re.compile(r"released\s+(.+?)\s+in\s+\d{4}")

# Regexes to extract band name from question text
BAND_AFTER_GRUPPE = re.compile(r'в\s+группе\s+(.+)', re.UNICODE)
BAND_AFTER_UCHASTNIK = re.compile(r'Какой участник\s+(.+?)\s+своим', re.UNICODE)


def extract_band_name(ru_text: str) -> str | None:
    """Извлекает название группы из текста вопроса."""
    m = BAND_AFTER_GRUPPE.search(ru_text)
    if m:
        return m.group(1).strip().rstrip('?').strip()
    m = BAND_AFTER_UCHASTNIK.search(ru_text)
    if m:
        return m.group(1).strip()
    return None


def extract_album_ru(expl: str) -> str | None:
    m = RU_ALBUM_RE.search(expl)
    if m:
        return m.group(1).strip().rstrip(',').strip()
    return None


def extract_album_en(expl: str) -> str | None:
    m = EN_ALBUM_RE.search(expl)
    if m:
        return m.group(1).strip().rstrip(',').strip().rstrip('.')
    return None


def extract_artist_from_expl(expl: str) -> str | None:
    """Из explanation вида «Dinosaur Jr. — рок-группа...» извлекает Dinosaur Jr."""
    m = re.match(r'^([^—]+)\s*—', expl)
    if m:
        return m.group(1).strip()
    return None


def is_instrument_opts(opts):
    """Проверяет, являются ли опции инструментами (а не именами музыкантов/групп)."""
    return len(set(o.strip().lower() for o in opts) & INSTRUMENT_NAMES) >= 2


# ============================================================
# 1. Collect all band/artist names from all TSVs
# ============================================================

def collect_artist_names():
    """Собирает все названия исполнителей из всех TSV."""
    names = set()
    tsv_files = sorted(glob.glob(os.path.join(SCRIPT_DIR, "*.tsv")))
    for path in tsv_files:
        with open(path, encoding='utf-8', newline='') as f:
            reader = csv.reader(f, delimiter='\t')
            for row in reader:
                if len(row) < 15:
                    continue
                ru_text = row[3]
                ru_expl = row[13]

                # Из explanation
                artist = extract_artist_from_expl(ru_expl)
                if artist and len(artist) < 60:
                    names.add(artist)

                # Из вопроса (группа X)
                band = extract_band_name(ru_text)
                if band and len(band) < 60:
                    names.add(band)

    return sorted(names)


def get_distractors(artist_name, pool, n=3):
    """Возвращает n случайных дистракторов из пула, исключая artist_name."""
    candidates = [x for x in pool if x.lower() != artist_name.lower() and x != artist_name]
    random.shuffle(candidates)
    return candidates[:n]


# ============================================================
# 2. Fix functions
# ============================================================

def fix_vague_year(row, artist_pool):
    """Какой рок альбом вышел в 1987 году? → Какой альбом группы X вышел в 1987 году?"""
    ru_expl = row[13]
    en_expl = row[14]
    artist = extract_artist_from_expl(ru_expl)
    en_artist = extract_artist_from_expl(en_expl)
    
    if not artist:
        return False
    
    # Extract year from question
    year_m = re.search(r'\d{4}', row[3])
    year = year_m.group(0) if year_m else ''
    
    genre_m = re.search(r'Какой\s+(\w+)\s+альбом', row[3])
    genre = genre_m.group(1) if genre_m else ''
    
    # New RU text
    row[3] = f"Какой альбом группы {artist} вышел в {year} году?"
    
    # New EN text
    en_artist_display = en_artist if en_artist else artist
    row[8] = f"Which album by {en_artist_display} was released in {year}?"
    
    return True


def fix_how_many_albums(row):
    """Сколько альбомов из списка принадлежат X? → Какая из этих групп записала альбом «Y»?"""
    ru_expl = row[13]
    en_expl = row[14]
    
    ru_album = extract_album_ru(ru_expl)
    en_album = extract_album_en(en_expl)
    artist = extract_artist_from_expl(ru_expl)
    en_artist = extract_artist_from_expl(en_expl)
    
    if not ru_album or not artist:
        return False
    
    # The correct answer is band name at row[4] — keep it
    # Just change the question text
    en_artist_display = en_artist if en_artist else artist
    
    row[3] = f"Какая из этих групп записала альбом «{ru_album}»?"
    row[8] = f"Which of these bands recorded the album '{en_album}'?"
    
    return True


def fix_instrument_good_opts(row):
    """Кто играл на гитара → гитаре. EN уже норм."""
    row[3] = row[3].replace('гитара', 'гитаре')
    return True


BAND_ROWS = {}  # qnum → original band name (for logging)

def fix_instrument_participant_bad(row, artist_pool):
    """Конвертирует вопросы с опциями-инструментами в альбомные вопросы."""
    ru_text = row[3]
    ru_expl = row[13]
    en_expl = row[14]
    
    band = extract_band_name(ru_text)
    if not band:
        return False
    
    ru_album = extract_album_ru(ru_expl)
    en_album = extract_album_en(en_expl)
    
    if not ru_album:
        return False
    
    en_artist = extract_artist_from_expl(en_expl)
    en_artist_display = en_artist if en_artist else band
    
    # Get 3 distractor artist names
    distractors = get_distractors(band, artist_pool)
    if len(distractors) < 3:
        return False
    
    # Replace options: correct answer = band name from question, distractors = other artists
    all_opts = [band] + distractors
    random.shuffle(all_opts)
    
    # Find new correct index
    correct_idx = all_opts.index(band)
    
    # Use EN album name for EN options too (since EN options were EN instrument names)
    
    # Update row
    # row[3] ru_text → album question asking which band
    row[3] = f"Какая из этих групп записала альбом «{ru_album}»?"
    row[8] = f"Which of these bands recorded the album '{en_album}'?"
    
    # Shuffled options
    ru_opts = all_opts
    en_opts = all_opts  # Same names work for both languages
    
    row[4] = ru_opts[0]
    row[5] = ru_opts[1]
    row[6] = ru_opts[2]
    row[7] = ru_opts[3]
    
    row[9] = en_opts[0]
    row[10] = en_opts[1]
    row[11] = en_opts[2]
    row[12] = en_opts[3]
    
    return True


# ============================================================
# 3. Main
# ============================================================

def main():
    random.seed(42)  # reproducible
    
    print("Phase 1: Collecting artist names from all TSVs...")
    artist_pool = collect_artist_names()
    print(f"  Collected {len(artist_pool)} unique artist names")
    
    tsv_files = sorted(glob.glob(os.path.join(SCRIPT_DIR, "*.tsv")))
    
    stats = {
        'VAGUE_YEAR': 0,
        'HOW_MANY_ALBUMS': 0,
        'INSTRUMENT_GOOD_OPTS': 0,
        'INSTRUMENT_BAD_OPTS': 0,
        'PARTICIPANT_STYLE_BAD': 0,
    }
    
    for path in tsv_files:
        rows = []
        file_changed = 0
        file_total = 0
        
        with open(path, encoding='utf-8', newline='') as f:
            reader = csv.reader(f, delimiter='\t')
            for row in reader:
                row = [r.strip() for r in row]
                rows.append(row)
        
        # Process
        for row in rows:
            if len(row) < 15:
                continue
            ru = row[3]
            opts = row[4:8]
            opts_are_inst = is_instrument_opts(opts)
            
            fixed = False
            
            # VAGUE_YEAR
            if re.search(r'Какой\s+\w+\s+альбом\s+вышел\s+в\s+\d{4}', ru):
                fixed = fix_vague_year(row, artist_pool)
                if fixed:
                    stats['VAGUE_YEAR'] += 1
                    file_changed += 1
                    continue
            
            # HOW_MANY_ALBUMS
            if 'Сколько альбомов' in ru:
                fixed = fix_how_many_albums(row)
                if fixed:
                    stats['HOW_MANY_ALBUMS'] += 1
                    file_changed += 1
                    continue
            
            # INSTRUMENT / PARTICIPANT
            if ('играл на' in ru and 'группе' in ru) or \
               re.search(r'Какой участник\s+.+?\s+своим\s+стилем', ru):
                if opts_are_inst:
                    fixed = fix_instrument_participant_bad(row, artist_pool)
                    if fixed:
                        if 'играл на' in ru:
                            stats['INSTRUMENT_BAD_OPTS'] += 1
                        else:
                            stats['PARTICIPANT_STYLE_BAD'] += 1
                        file_changed += 1
                        continue
                else:
                    # Instrument question with musician options — just fix grammar
                    if 'играл на' in ru and 'гитара' in ru:
                        row[3] = ru.replace('гитара', 'гитаре')
                        stats['INSTRUMENT_GOOD_OPTS'] += 1
                        file_changed += 1
                        continue
        
        # Write back
        if file_changed > 0:
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                writer = csv.writer(f, delimiter='\t', lineterminator='\n')
                writer.writerows(rows)
            print(f"  {os.path.basename(path)}: {file_changed} fixes")
    
    print("\n=== SUMMARY ===")
    for cat, count in sorted(stats.items(), key=lambda x: -x[1]):
        print(f"  {cat}: {count}")
    print(f"  TOTAL: {sum(stats.values())}")
    
    # Regenerate JSON
    print("\nRegenerating JSON from all_music.tsv...")
    sys.path.insert(0, SCRIPT_DIR)
    import compile_questions
    rows = compile_questions.compile_tsv(os.path.join(SCRIPT_DIR, "all_music.tsv"))
    compile_questions.write_packs(rows)
    compile_questions.verify(rows)
    
    # Verify
    print("\n=== Verification ===")
    ru_path = os.path.join(ASSETS_DIR, "questions-ru.json")
    with open(ru_path, encoding='utf-8') as f:
        data = json.load(f)
    
    # Check remaining broken patterns
    remaining = 0
    for q in data['questions']:
        t = q['text']
        if ('Сколько альбомов' in t or 'участник' in t and 'стилем' in t or
            'играл на гитара' in t):
            print(f"  STILL BROKEN: {q['id']}: {t[:80]}")
            remaining += 1
    print(f"\n  Remaining broken: {remaining}")
    
    # Show some fixed examples
    print("\n=== Fixed examples ===")
    for q in data['questions']:
        if q['id'] == 'q501':
            print(f"  q501 (VAGUE_YEAR): {q['text']}")
            print(f"    EN: {next((x['text'] for x in __import__('json').load(open(os.path.join(ASSETS_DIR, 'questions-en.json'), encoding='utf-8'))['questions'] if x['id']=='q501'), '?')}")
        if q['id'] == 'q512':
            print(f"  q512 (HOW_MANY): {q['text']}")
        if q['id'] == 'q518':
            print(f"  q518 (INSTRUMENT_BAD): {q['text']}")
            print(f"    opts: {q['options']}")
        if q['id'] == 'q514':
            print(f"  q514 (PARTICIPANT): {q['text']}")
            print(f"    opts: {q['options']}")
        if q['id'] == 'q1010':
            print(f"  q1010 (INSTRUMENT_GOOD): {q['text']}")
            print(f"    opts: {q['options']}")


if __name__ == '__main__':
    main()