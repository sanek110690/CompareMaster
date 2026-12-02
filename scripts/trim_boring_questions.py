#!/usr/bin/env python3
"""
Step 1: Remove ~3000 of the most boring album/band questions.
Strategy:
  - Keep all non-album questions (trivia, grammy, year, death, member count, etc.)
  - For album questions, keep only the best: 
    * Questions with unique/varied phrasing
    * Questions about iconic albums (Thriller, Dark Side, Nevermind, etc.)
    * Questions spread across all genres evenly
  - Remove: "Какая группа записала альбом X?" (the most generic form)
"""
import json, os, re
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPT = open(os.path.join(BASE, 'scripts', 'trim_report.txt'), 'w', encoding='utf-8')

for lang in ['ru', 'en']:
    path = os.path.join(BASE, 'app', 'src', 'music', 'assets', f'questions-{lang}.json')
    with open(path, 'r', encoding='utf-8') as f:
        pack = json.load(f)
    
    qs = pack['questions']
    RPT.write(f"\n=== {lang}: starting with {len(qs)} questions ===\n")
    
    # Categorize
    keep = []
    remove = []
    
    album_count = 0
    non_album_count = 0
    kept_album_count = 0
    
    # Track genres for balance
    kept_genres = Counter()
    
    for q in qs:
        text = q.get('text', '')
        is_album_q = bool(re.search(r'(альбом|album)', text, re.IGNORECASE))
        
        if not is_album_q:
            keep.append(q)
            non_album_count += 1
            # Extract genre from explanation if possible
            expl = q.get('explanation', '')
            if lang == 'ru':
                gm = re.search(r'—\s*(.+?)-группа', expl)
            else:
                gm = re.search(r'is\s+(?:a|an)\s+(.+?)\s+band', expl, re.IGNORECASE)
            genre = gm.group(1).strip().lower() if gm else 'unknown'
            kept_genres[genre] += 1
        else:
            album_count += 1
            # Qualify: keep if it's about an ICONIC album or has unique phrasing
            album_name = ''
            if lang == 'ru':
                am = re.search(r'альбом(?:\s+\u00ab([^\u00bb]+)\u00bb|(.+?)[\?\)])', text)
            else:
                am = re.search(r'(?:album|recorded)\s+(?:\'([^\']+)\'|([A-Z][^\?]+))', text)
            
            if am:
                album_name = (am.group(1) or am.group(2) or '').strip().rstrip('?.)')
            
            iconic_albums = [
                'thriller', 'dark side of the moon', 'nevermind', 'hotel california',
                'a night at the opera', 'the joshua tree', 'back in black', 'rumours',
                'purple rain', 'sgt. pepper', 'abbey road', 'led zeppelin iv', 'born to run',
                'random access memories', '21', 'good kid', 'madvillainy', 'ready to die',
                'illmatic', 'the chronic', 'straight outta compton', 'rumours',
                'the queen is dead', 'disintegration', 'loveless', 'ok computer',
                'the bends', 'in rainbows', 'kid a', 'appetite for destruction',
                'master of puppets', 'ride the lightning', 'reign in blood', 'paranoid',
                'vulgar display of power', 'toxicity', 'hybrid theory', 'meteora',
                'enema of the state', 'dookie', 'american idiot', 'the black parade',
                'thriller 25', '1989', 'reputation', 'lemonade', 'channel orange',
                'goodbye yellow brick road', 'ziggy stardust', 'aladdin sane',
                'the wall', 'wish you were here', 'animals', 'meddle',
                'highway 61 revisited', 'blonde on blonde', 'blood on the tracks',
                'blue', 'court and spark', 'tapestry', 'songs in the key of life',
                'what\'s going on', 'innervisions', 'off the wall', 'bad', 'dangerous',
                'butterfly', 'the miseducation of lauryn hill', 'aquemini', 'stankonia',
                'late registration', 'college dropout', 'graduation', 'my beautiful dark twisted fantasy',
                'to pimp a butterfly', 'good kid maad city', 'damn', 'channel orange',
                'blonde', 'ctrl', 'thank u next', 'sweetener', 'positions',
                'future nostalgia', 'after hours', 'blinding lights', 'starboy',
                'the fame', 'the fame monster', 'born this way', 'artpop', 'joanne',
                'chromatica', '1989', 'red', 'speak now', 'fearless', 'folklore',
                'evermore', 'midnights', 'the tortured poets department',
                'pinkerton', 'blue album', 'weezer', 'the blue album',
            ]
            
            is_iconic = any(ia in album_name.lower() for ia in iconic_albums) if album_name else False
            
            # Check if it has GENRE prefix (more interesting)
            has_genre_prefix = False
            if lang == 'ru':
                has_genre_prefix = bool(re.search(r'кая\s+(поп|рок|джаз|метал|хип-хоп|электро|R&B|соул|фанк|блюз|кантри|панк|инди)', text[:40], re.IGNORECASE))
            else:
                has_genre_prefix = bool(re.search(r'which\s+(pop|rock|jazz|metal|hip.hop|electronic|R&B|soul|funk|blues|country|punk|indie|grunge|thrash|death|black|industrial|progressive|alternative|psychedelic|experimental|folk|classical|reggae|disco|house|techno|trance|dubstep|rap|trap|drill|grime|k.pop|j.pop)', text[:50], re.IGNORECASE))
            
            if is_iconic or has_genre_prefix:
                keep.append(q)
                kept_album_count += 1
                expl = q.get('explanation', '')
                if lang == 'ru':
                    gm = re.search(r'—\s*(.+?)-группа', expl)
                else:
                    gm = re.search(r'is\s+(?:a|an)\s+(.+?)\s+band', expl, re.IGNORECASE)
                genre = gm.group(1).strip().lower() if gm else 'unknown'
                kept_genres[genre] += 1
            else:
                remove.append(q)
    
    # Save
    pack['questions'] = keep
    RPT.write(f"  Non-album questions kept: {non_album_count}\n")
    RPT.write(f"  Album questions kept: {kept_album_count} (iconic/genre-prefixed)\n")
    RPT.write(f"  Album questions removed: {len(remove)}\n")
    RPT.write(f"  Remaining: {len(keep)}\n")
    RPT.write(f"  Genre distribution:\n")
    for genre, cnt in kept_genres.most_common(15):
        RPT.write(f"    {genre}: {cnt}\n")
    
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
        f.write('\n')
    
    RPT.write("  Saved!\n")

RPT.close()
print('Done')