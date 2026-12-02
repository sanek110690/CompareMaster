import json, sys, re
from collections import defaultdict, Counter

def check(path, lang):
    d = json.load(open(path, encoding='utf-8'))
    qs = d['questions']
    ids = [q.get('id') for q in qs]

    print(f'========== {lang.upper()} ==========')
    print(f'Total questions: {len(qs)}')
    print(f'Unique IDs: {len(set(ids))}')

    # 1. Missing IDs
    expected = {f'q{i:04d}' for i in range(1, 6001)}
    actual = set(ids)
    missing = expected - actual
    extra = actual - expected
    if missing:
        print(f'  MISSING IDs: {sorted(missing)[:20]}...')
    if extra:
        print(f'  EXTRA IDs: {sorted(extra)[:20]}...')

    # 2. Duplicate question texts
    def norm(s):
        s = s.lower().replace('ё', 'е')
        s = re.sub(r'[^a-zа-я0-9\']+', ' ', s)
        return s.strip()
    text_groups = defaultdict(list)
    for q in qs:
        text_groups[norm(q['text'])].append(q['id'])
    dup_texts = {t: v for t, v in text_groups.items() if len(v) > 1}
    if dup_texts:
        print(f'  DUPLICATE TEXTS ({len(dup_texts)} groups):')
        for t, v in sorted(dup_texts.items()):
            print(f'    {v}: {t[:80]}')

    # 3. Correct answer balance
    ci_counts = Counter()
    for q in qs:
        ci_counts[q.get('correctIndex', -1)] += 1
    total = len(qs)
    print(f'  correctIndex distribution:')
    for ci in sorted(ci_counts):
        pct = ci_counts[ci] / total * 100
        print(f'    {ci}: {ci_counts[ci]} ({pct:.1f}%)')

    # 4. Difficulty balance
    diff_counts = Counter()
    for q in qs:
        diff_counts[q.get('difficulty', -1)] += 1
    print(f'  difficulty distribution:')
    for d in sorted(diff_counts):
        pct = diff_counts[d] / total * 100
        print(f'    {d}: {diff_counts[d]} ({pct:.1f}%)')

    # 5. Genre distribution
    genre_counts = Counter()
    for q in qs:
        g = q.get('genre')
        if g:
            genre_counts[g] += 1
    print(f'  genre distribution:')
    for g in sorted(genre_counts):
        pct = genre_counts[g] / total * 100
        print(f'    {g}: {genre_counts[g]} ({pct:.1f}%)')

    missing_genre = [q['id'] for q in qs if not q.get('genre')]
    if missing_genre:
        print(f'  MISSING genre: {len(missing_genre)} IDs (first 10: {missing_genre[:10]})')

    # 6. Options length check
    bad_options = [q['id'] for q in qs if len(q.get('options', [])) != 4]
    if bad_options:
        print(f'  BAD OPTIONS (not 4): {bad_options}')

    # 7. Explanation length
    no_expl = [q['id'] for q in qs if not q.get('explanation')]
    if no_expl:
        print(f'  MISSING explanation: {len(no_expl)} (first 10: {no_expl[:10]})')

    # 8. Duplicate facts: same answer + same artist in text (find repeated correct answers across pack)
    if lang == 'ru':
        by_answer = defaultdict(list)
        for q in qs:
            ans = q['options'][q['correctIndex']].strip().lower()
            by_answer[ans].append(q)
        significant = []
        for ans, group in by_answer.items():
            if len(group) > 1 and not ans.replace('.', '').isdigit():
                significant.append((ans, group))
        if significant:
            print(f'  POTENTIALLY DUPLICATED FACTS (same correct answer, non-numeric):')
            for ans, group in sorted(significant):
                print(f'    answer="{group[0]["options"][group[0]["correctIndex"]]}" ({len(group)}x)')
                for q in group:
                    print(f'      {q["id"]}: {q["text"]}')

    # 9. Check RU/EN alignment (if both provided)
    print()

check('app/src/music/assets/questions-ru.json', 'ru')
check('app/src/music/assets/questions-en.json', 'en')

# Cross-language: compare IDs present in both
print('========== CROSS-LANG ==========')
ru = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
en = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
ru_ids = {q['id'] for q in ru['questions']}
en_ids = {q['id'] for q in en['questions']}
print(f'RU IDs: {len(ru_ids)}, EN IDs: {len(en_ids)}')
print(f'In RU not in EN: {ru_ids - en_ids}')
print(f'In EN not in RU: {en_ids - ru_ids}')