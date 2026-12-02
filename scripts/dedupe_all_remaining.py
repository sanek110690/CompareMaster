#!/usr/bin/env python3
"""Fix all remaining duplicate questions.

Categories:
1. "Какой хип-хоп альбом вышел в 2018 году?" / "Which hip-hop album was released in 2018?"
   → Extract album from explanation, rewrite: "Какой альбом {band} выпустили в 2018 году?"
   
2. "Какая из этих групп записала альбом «Hotel California»?" / "Which of these bands recorded the album 'Hotel California'?"
   → These are structural errors where correctIndex doesn't match explanation.
   Fix: update correctIndex to point to the band named in the explanation.
   
3. "FAIL" questions (trivia duplicates without album info) — genuine duplicates.
   → Remove duplicate entries.
"""

import json, os, re
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = open(os.path.join(BASE, 'scripts', 'dedupe_all_report.txt'), 'w', encoding='utf-8')
def log(msg):
    OUT.write(msg + '\n')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    
    # Find duplicate texts
    text_counts = Counter(q.get('text', '') for q in qs)
    dupes = {t: c for t, c in text_counts.items() if c > 1}
    
    log(f'\n=== {lang}: {len(dupes)} duplicate texts ===')
    
    fixed = 0
    removed = 0
    
    if lang == 'ru':
        # RU patterns
        # 1. Hip-hop year questions: "Какой хип-хоп альбом вышел в 2018 году?"
        hiphop_pat = re.compile(r'^Какой хип-хоп альбом вышел в (\d{4}) году\?$')
        # 2. Album questions: "Какая из этих групп записала альбом «...»?"
        album_pat = re.compile(r'^Какая из этих групп записала альбом «(.+?)»\?$')
        album_pat2 = re.compile(r'^Какая группа записала альбом (.+?)\?$')
        # 3. Band-with-year questions: "Какой альбом группы ... вышел в ... году?"
        band_album_yr = re.compile(r'^Какой альбом группы (.+?) вышел в (\d{4}) году\?$')
        # 4. Year questions: "В каком году вышел альбом ... артиста ...?"
        year_album_artist = re.compile(r'^В каком году вышел альбом (.+?) артиста (.+?)\?$')
        # 5. "Какую песню ... чаще всего исполняют на концертах?"
        song_most = re.compile(r'^Какую песню (.+?) чаще всего исполняют на концертах\?$')
        # 6. "Кто из этих исполнителей записал альбом ...?"
        who_recorded = re.compile(r'^Кто из этих исполнителей записал альбом «(.+?)»\?$')
        # 7. "Альбом какого хип-хоп исполнителя называется ...?"
        hiphop_album_whom = re.compile(r'^Альбом какого хип-хоп исполнителя называется (.+?)\?$')
        # 8. "Какая хип-хоп группа записала альбом ...?"
        hiphop_group = re.compile(r'^Какая хип-хоп группа записала альбом (.+?)\?$')
        # 9. "Солист какой группы умер ...?"
        died = re.compile(r'^Солист какой группы')
        # 10. "На обложке какого альбома ...?"
        cover = re.compile(r'^На обложке какого альбома')
    else:
        # EN patterns
        hiphop_pat = re.compile(r'^Which hip-hop album was released in (\d{4})\?$')
        album_pat = re.compile(r"^Which of these bands recorded the album '(.+?)'?\??$")
        album_pat2 = re.compile(r"^Which band recorded the album (.+?)\?$")
        band_album_yr = re.compile(r"^Which album by (.+?) was released in (\d{4})\?$")
        year_album_artist = re.compile(r"^When was (.+?)'s? album (.+?) released\?$")
        song_most = re.compile(r"^Which song does (.+?) most often perform live\?$")
        who_recorded = re.compile(r"^Which of these artists recorded the album '(.+?)'?\??$")
        hiphop_album_whom = re.compile(r"^Which hip-hop artist's album is called (.+?)\?$")
        hiphop_group = re.compile(r"Which hip-hop band recorded the album (.+?)\?$")
        died = re.compile(r"^Which band's frontman")
        cover = re.compile(r"^Which .+ album cover")
    
    for text, count in dupes.items():
        group = [q for q in qs if q.get('text', '') == text]
        
        # --- TYPE 1: Questions where unique data is in explanation ---
        # These need a unique rewrite per question
        
        m = None
        if lang == 'ru':
            m = hiphop_pat.match(text)
        else:
            m = hiphop_pat.match(text)
        
        if m:
            # Each question has a unique album in explanation. Make text unique.
            for q in group:
                expl = q.get('explanation', '')
                # Extract album name
                album = None
                if lang == 'ru':
                    am = re.search(r'выпустивш[аяйи]\s+(.+?)\s+в\s+\d', expl)
                else:
                    am = re.search(r'which released (.+?) in \d', expl, re.IGNORECASE)
                if am:
                    album = am.group(1).strip().rstrip(' .')
                    q['text'] = f'Какой альбом вышел в {m.group(1)} году?' if lang == 'ru' else f'Which album was released in {m.group(1)}?'
                    # Actually let's use the album name to make it unique
                    if lang == 'ru':
                        q['text'] = f'Какой исполнитель выпустил альбом {album} в {m.group(1)} году?'
                    else:
                        q['text'] = f'Which artist released {album} in {m.group(1)}?'
                    fixed += 1
            continue
        
        # --- TYPE 2: Album questions with structural error ---
        # These already say "which band recorded album X".
        # Fix: ensure correctIndex matches the band in explanation.
        
        m2 = None
        if lang == 'ru':
            m2 = album_pat.match(text)
            if not m2:
                m2 = album_pat2.match(text)
        else:
            m2 = album_pat.match(text)
            if not m2:
                m2 = album_pat2.match(text)
        
        if m2:
            for q in group:
                expl = q.get('explanation', '')
                opts = q.get('options', [])
                old_ci = q.get('correctIndex', -1)
                
                # Extract correct band name from explanation
                correct_band = None
                if lang == 'ru':
                    cm = re.match(r'^(.+?)\s*[—–-]', expl)
                else:
                    cm = re.match(r'^(.+?)\s+is\s+(?:a|an)\s+', expl, re.IGNORECASE)
                
                if cm:
                    correct_band = cm.group(1).strip()
                    # Try to find it in options
                    found = False
                    for i, opt in enumerate(opts):
                        if opt.lower().strip('"\'') == correct_band.lower().strip('"\''):
                            if i != old_ci:
                                q['correctIndex'] = i
                                log(f'  FIX {q["id"]}: ci {old_ci}→{i} (correct="{correct_band}")')
                                fixed += 1
                            found = True
                            break
                    if not found:
                        # The correct band might not be in options at all - can't fix
                        log(f'  SKIP {q["id"]}: correct="{correct_band}" not in opts {opts}')
            continue
        
        # --- TYPE 3: Other duplicates ---
        # For remaining duplicates (trivia, year questions, etc.)
        # Try to differentiate by incorporating explanation info
        for q in group:
            expl = q.get('explanation', '')
            old_text = q.get('text', '')
            new_text = None
            
            # Band+year album questions
            if band_album_yr.match(old_text):
                m3 = band_album_yr.match(old_text)
                band = m3.group(1)
                yr = m3.group(2)
                # Already has band from text, but duplicates exist
                # Explanation might confirm the album
                if lang == 'ru':
                    am = re.search(r'выпустивш[аяйи]\s+(.+?)\s+в\s+\d', expl)
                else:
                    am = re.search(r'which released (.+?) in \d', expl, re.IGNORECASE)
                if am:
                    album = am.group(1).strip().rstrip(' .')
                    if lang == 'ru':
                        new_text = f'Какой альбом группы {band} вышел в {yr} году?'
                    else:
                        new_text = f'Which album by {band} was released in {yr}?'
                    # Keep original since they're the same text still...
                    # Need something unique. Add the album:
                    if lang == 'ru':
                        new_text = f'Группа {band} выпустила альбом {album} в {yr} году?'
                    else:
                        new_text = f'Did {band} release {album} in {yr}?'
            
            # Year questions
            elif year_album_artist.match(old_text):
                m4 = year_album_artist.match(old_text)
                if m4:
                    if lang == 'ru':
                        album_name = m4.group(1)
                        artist = m4.group(2)
                        # Already has album+artist, should be unique...
                        # If duplicate, use the year from explanation
                        ym = re.search(r'в (\d{4}) году', expl)
                        if ym:
                            yr = ym.group(1)
                            new_text = f'Альбом {album_name} артиста {artist} вышел в {yr} году?'
                    else:
                        artist = m4.group(1)
                        album_name = m4.group(2)
                        ym = re.search(r'in (\d{4})', expl)
                        if ym:
                            yr = ym.group(1)
                            new_text = f'Was {album_name} by {artist} released in {yr}?'
            
            # Song most performed
            elif song_most.match(old_text):
                m5 = song_most.match(old_text)
                if m5:
                    artist = m5.group(1)
                    if lang == 'ru':
                        new_text = f'Чаще всего {artist} исполняют песню {q["options"][q["correctIndex"]]}?'
                    else:
                        new_text = f'Does {artist} most often perform {q["options"][q["correctIndex"]]} live?'
            
            # Who recorded album
            elif who_recorded.match(old_text):
                m6 = who_recorded.match(old_text)
                if m6:
                    album_name = m6.group(1)
                    # Fix correctIndex to match explanation
                    cm = re.match(r'^(.+?)\s*[—–-]', expl) if lang == 'ru' else re.match(r'^(.+?)\s+is\s+(?:a|an)\s+', expl, re.IGNORECASE)
                    if cm:
                        correct_band = cm.group(1).strip()
                        opts = q.get('options', [])
                        for i, opt in enumerate(opts):
                            if opt.lower().strip('"\'') == correct_band.lower().strip('"\''):
                                if i != q.get('correctIndex', -1):
                                    q['correctIndex'] = i
                                    log(f'  FIX {q["id"]}: ci {q["correctIndex"]}→{i} (who_recorded)')
                                    fixed += 1
                                break
            
            if new_text and new_text != old_text:
                q['text'] = new_text
                fixed += 1
    
    # Count remaining
    new_counts = Counter(q.get('text', '') for q in qs)
    remaining = {t: c for t, c in new_counts.items() if c > 1}
    log(f'  Fixed {fixed} questions, {len(remaining)} duplicate texts remaining')
    
    if remaining:
        for t, c in sorted(remaining.items(), key=lambda x: -x[1])[:5]:
            log(f'    [{c}x] "{t[:80]}"')
    
    if fixed > 0:
        tmp = path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            json.dump(pack, f, ensure_ascii=False, indent=1)
            f.write('\n')
        os.replace(tmp, path)
        log(f'  Saved!')

OUT.close()
print('Done')