#!/usr/bin/env python3
"""Build a complete RU→EN name dictionary from gen_all.py data structures."""
import re, sys, os, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Parse gen_all.py to extract all artist data with their RU/EN fields
# We'll reconstruct the mapping by looking at the A() function calls

# Read gen_all.py
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_all.py'), 'r', encoding='utf-8') as f:
    content = f.read()

# Find all A() calls with their arguments
# Pattern: A("en_name", "ru_name", "genre_en", "genre_ru", "album_en", "album_ru", year, "sig_en", "sig_ru", "inst_en", "inst_ru", "mem_en", "mem_ru", "fact_en", "fact_ru", [...pool_albums...], [...pool_songs...], [...pool_members...])

# Simplier: extract from the artist dicts created by A()
# Each artist has: artist (RU), artist_en (EN), gen (RU), gen_en (EN), 
# album (RU), album_en (EN), member (RU), member_en (EN),
# fact (RU), fact_en (EN), sig (RU), sig_en (EN),
# inst (RU), inst_en (EN),
# pool_members (RU list), pool_members_en (EN list)

# Let me exec the data definitions part
exec_globals = {'random': __import__('random'), 'io': __import__('io'), 'os': __import__('os'), 'sys': __import__('sys'), '__file__': os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_all.py'), '__name__': '__main__'}
exec(content, exec_globals)

# Collect all RU→EN mappings from artists
mappings = {}

def add_mapping(ru, en):
    if ru and en and ru != en and ru != '':
        # Only store if ru has Cyrillic
        if re.search(r'[а-яёА-ЯЁ]', str(ru)):
            mappings[str(ru)] = str(en)

for genre_key in ('METAL', 'ELECTRONIC_ARTISTS', 'JAZZ_ARTISTS', 'POP_ARTISTS', 'HIPHOP_ARTISTS'):
    if genre_key not in exec_globals:
        continue
    data = exec_globals[genre_key]
    for artist in data:
        if isinstance(artist, dict):
            add_mapping(artist.get('artist',''), artist.get('artist_en',''))
            add_mapping(artist.get('gen',''), artist.get('gen_en',''))
            add_mapping(artist.get('g',''), artist.get('gen_en',''))
            add_mapping(artist.get('member',''), artist.get('member_en',''))
            add_mapping(artist.get('inst',''), artist.get('inst_en',''))
            add_mapping(artist.get('fact',''), artist.get('fact_en',''))
            
            # Pool members (correct wrong answer names)
            for ru, en in zip(artist.get('pool_members',[]), artist.get('pool_members_en',[])):
                add_mapping(ru, en)
        
        elif isinstance(artist, tuple):
            # Compact format: (en, ru, gen_en, gen_ru, album_en, album_ru, year, sig_en, sig_ru, mem_en, mem_ru)
            if len(artist) >= 11:
                en, ru, gen_en, gen_ru, album_en, album_ru, year, sig_en, sig_ru, mem_en, mem_ru = artist[:11]
                add_mapping(ru, en)
                add_mapping(gen_ru, gen_en)
                add_mapping(mem_ru, mem_en)

# Also parse extra sections that use compact format
for extra_key in ('EXTRA_METAL', 'METAL_MORE'):
    if extra_key in exec_globals:
        for item in exec_globals[extra_key]:
            if len(item) >= 11:
                en, ru, gen_en, gen_ru, album_en, album_ru, year, sig_en, sig_ru, mem_en, mem_ru = item[:11]
                add_mapping(ru, en)
                add_mapping(gen_ru, gen_en)
                add_mapping(mem_ru, mem_en)

# Also add pool items from FILER_* lists that might be used as distractors
# These get mixed in as wrong answers
for filler_key in ('FILLER_YEARS', 'FILLER_SONGS_METAL', 'FILLER_ALBUMS_METAL',
                   'GENRE_NAMES_METAL', 'all_artists_distractors'):
    pass  # These are filler items, not artist-specific

# Now apply to the EN JSON
EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")

with open(EN_PATH, 'r', encoding='utf-8') as f:
    pack = json.load(f)

# Sort mappings by length desc
sorted_mappings = sorted(mappings.items(), key=lambda x: -len(x[0]))
pattern = '(' + '|'.join(re.escape(k) for k, _ in sorted_mappings) + ')'
FIX_RE = re.compile(pattern)

def fix(text):
    return FIX_RE.sub(lambda m: mappings[m.group(1)], text)

fixes = 0
for q in pack['questions']:
    for field in ('text','explanation'):
        old = q.get(field,'')
        new = fix(old)
        if old != new:
            q[field] = new
            fixes += 1
    for i, opt in enumerate(q.get('options',[])):
        new = fix(opt)
        if opt != new:
            q['options'][i] = new
            fixes += 1

print(f"Auto-fixed {fixes} fields from generator data")

with open(EN_PATH, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(pack, f, ensure_ascii=False, indent=1)
    f.write('\n')

# Remaining check
cyr = re.compile(r'[а-яёА-ЯЁ]')
remain = {}
for q in pack['questions']:
    for field in ('text','explanation'):
        v = str(q.get(field,''))
        if cyr.search(v):
            remain.setdefault('text', set()).add(v[:100])
    for opt in q.get('options',[]):
        if cyr.search(str(opt)):
            remain.setdefault('opt', set()).add(str(opt))

total_remain = sum(len(v) for v in remain.values())
print(f"\nRemaining unique Cyrillic strings: {total_remain}")
for k, v in remain.items():
    print(f"  {k}: {len(v)} unique")
    for s in sorted(v)[:30]:
        print(f"    - {s}")
    if len(v) > 30:
        print(f"    ... and {len(v)-30} more")