#!/usr/bin/env python3
"""
Fix reverse_fact templates and all song/album-title "facts" in build_6000_final.py,
then regenerate the questions.

Two problems:
1. Templates: "У кого из этих артистов был факт:" / "Which artist had this fact:" 
   → "О ком из этих артистов правда:" / "Which of these artists is this true about:"
2. For 34 artists, ru_f/en_f contains a song/album title, not a fact.
   → Wrap as "записали песню X" / "recorded the song X" or "выпустили альбом X" / "released the album X"
"""
import re

FILE = 'scripts/build_6000_final.py'

with open(FILE, encoding='utf-8') as f:
    content = f.read()

# ============================================================
# FIX 1: Templates in the second reverse_fact generator
# ============================================================

old_tmpl_ru = 'ru_txt = f"У кого из этих артистов был факт: {ru_f}?"'
new_tmpl_ru = 'ru_txt = f"О ком из этих артистов правда: {ru_f}?"'

old_tmpl_en = 'en_txt = f"Which artist had this fact: {en_f}?"'
new_tmpl_en = 'en_txt = f"Which of these artists is this true about: {en_f}?"'

assert content.count(old_tmpl_ru) == 1, f'Expected 1 occurrence of old RU template, found {content.count(old_tmpl_ru)}'
assert content.count(old_tmpl_en) == 1, f'Expected 1 occurrence of old EN template, found {content.count(old_tmpl_en)}'

content = content.replace(old_tmpl_ru, new_tmpl_ru)
content = content.replace(old_tmpl_en, new_tmpl_en)

# Also fix the explanation lines for the second generator
content = content.replace(
    '"ru_exp": f"{ru_f} — факт о {ru_n}."',
    '"ru_exp": f"{ru_f} — правда о {ru_n}."'
)
content = content.replace(
    '"en_exp": f"{en_f} is a fact about {en_n}."',
    '"en_exp": f"{en_f} is true about {en_n}."'
)

print("FIX 1: Templates updated.")

# ============================================================
# FIX 2: Problematic ru_f/en_f values
# ============================================================
# Pattern: (ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb)
# We need to match each artist tuple and fix ru_f/en_f where they equal sng or alb.

# Read all artist tuples
pattern = r'\("([^"]+)","([^"]+)","([^"]+)",(\d+),(\d+),(\d+),"([^"]*)","([^"]*)",(\d+),"([^"]*)","([^"]*)"\)'
matches = list(re.finditer(pattern, content))

# Build replacement map: for each match, decide if (ru_f, en_f) need fixing
# Key = (ru_n, en_n) → (new_ru_f, new_en_f)
replacements = {}

for m in matches:
    ru_n, en_n, genre = m.group(1), m.group(2), m.group(3)
    ru_f, en_f = m.group(7), m.group(8)
    sng, alb = m.group(10), m.group(11)
    
    new_ru = ru_f
    new_en = en_f
    
    if ru_f == sng and ru_f == alb:
        # Both song and album same — e.g. "Hotel California"
        new_ru = f"записали {ru_f}"
        new_en = f"recorded {en_f}"
        reason = "song=album"
    elif ru_f == sng:
        # ru_f is the song title
        new_ru = f"записали {ru_f}"
        new_en = f"recorded {en_f}"
        reason = "song"
    elif ru_f == alb:
        # ru_f is the album title
        new_ru = f"выпустили альбом {ru_f}"
        new_en = f"released the album {en_f}"
        reason = "album"
    else:
        reason = None
    
    if reason:
        print(f"  {ru_n} ({en_n}) [{genre}]: {reason}")
        print(f"    ru_f: \"{ru_f}\" → \"{new_ru}\"")
        print(f"    en_f: \"{en_f}\" → \"{new_en}\"")
        replacements[(ru_n, en_n)] = (new_ru, new_en)

# Also fix Tame Impala specifically (not a song/album, but bad fact)
# Tame Impala: ru_f="Kevin Parker один", en_f="Kevin Parker alone"
ti_old_ru = '"Kevin Parker один"'
ti_new_ru = '"Кевин Паркер — весь проект Tame Impala"'
ti_old_en = '"Kevin Parker alone"'
ti_new_en = '"Kevin Parker is the entire Tame Impala project"'

# But the tuples use regular strings, not f-strings. Let's match literally.
# Actually the file uses plain string literals in the tuples.
# Let's find and fix the Tame Impala line.
ti_line_old = '"Tame Impala","Tame Impala","rock",1,4,0,"Kevin Parker один","Kevin Parker alone",2015,"The Less I Know the Better","Currents"'
ti_line_new = '"Tame Impala","Tame Impala","rock",1,4,0,"Кевин Паркер — весь проект Tame Impala","Kevin Parker is the entire Tame Impala project",2015,"The Less I Know the Better","Currents"'

if ti_line_old in content:
    content = content.replace(ti_line_old, ti_line_new)
    print(f"\n  Tame Impala: fixed (bad fragment → proper fact)")
else:
    print(f"\n  WARNING: Tame Impala line NOT FOUND!")

# Now apply the replacements for all other problematic artists
# We need to replace the full tuple text. Let's find each artist line and fix it.
for (ru_n, en_n), (new_ru, new_en) in replacements.items():
    # Find the original line
    # Match any line containing both ru_n and en_n with the old ru_f/en_f
    # We need to be careful — the en_f value may exist in multiple lines
    # but ru_n + en_n + ru_f should be unique
    
    # Search for the exact tuple pattern with these names
    found = False
    for m2 in list(re.finditer(pattern, content)):
        rn2 = m2.group(1)
        en2 = m2.group(2)
        if rn2 == ru_n and en2 == en_n:
            old_ru_f = m2.group(7)
            old_en_f = m2.group(8)
            
            # Build old and new lines
            old_line = m2.group(0)
            # We need to replace only ru_f and en_f within this match
            # Use the fact that old_line contains "old_ru_f","old_en_f"
            # Replace just those two fields
            
            # Escape special regex chars in old values
            # Simple string replacement on the match
            new_line = old_line.replace(f'"{old_ru_f}","{old_en_f}"', f'"{new_ru}","{new_en}"')
            
            if new_line != old_line:
                content = content.replace(old_line, new_line)
                found = True
            break
    
    if not found:
        print(f"  WARNING: Could not find line for {ru_n} ({en_n})")

# ============================================================
# Write back
# ============================================================
with open(FILE, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"\nDone! File written back to {FILE}")
print("Now run: python -X utf8 scripts/build_6000_final.py")