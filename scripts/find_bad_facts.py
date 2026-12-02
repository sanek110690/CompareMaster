import re

with open('scripts/build_6000_final.py', encoding='utf-8') as f:
    content = f.read()

pattern = r'\("([^"]+)","([^"]+)","([^"]+)",(\d+),(\d+),(\d+),"([^"]*)","([^"]*)",(\d+),"([^"]*)","([^"]*)"\)'
matches = re.findall(pattern, content)

problems = []
all_artists = []
for m in matches:
    ru_n, en_n, genre, grammy, members, death, ru_f, en_f, year, sng, alb = m
    is_song = (ru_f == sng)
    is_alb = (ru_f == alb)
    all_artists.append((ru_n, en_n, genre, ru_f, en_f, sng, alb, is_song, is_alb))
    if is_song or is_alb:
        problems.append((ru_n, en_n, genre, ru_f, en_f, sng, alb, is_song, is_alb))

print(f'Total artists: {len(all_artists)}')
print(f'Problems (ru_f matches song or album): {len(problems)}')
print()

# Also check if ru_f just isn't a real fact — contains "песня" or is a song/album cover
for p in problems:
    ru_n, en_n, genre, ru_f, en_f, sng, alb, is_song, is_alb = p
    print(f'[{genre}] {ru_n} ({en_n})')
    print(f'  ru_f = "{ru_f}"')
    if is_song and is_alb:
        print(f'  BOTH song & album: sng="{sng}"  alb="{alb}"')
    elif is_song:
        print(f'  SONG: "{sng}"')
    elif is_alb:
        print(f'  ALBUM: "{alb}"')
    print()