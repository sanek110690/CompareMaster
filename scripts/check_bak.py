import json, re, os

cur = json.load(open('app/src/music/assets/questions-en.json', encoding='utf-8'))
bak_path = 'app/src/music/assets/questions-en.json.bak'
if not os.path.exists(bak_path):
    print('No .bak file found')
    exit()
bak = json.load(open(bak_path, encoding='utf-8'))

cur_qs = cur['questions']
bak_qs = bak['questions']

same_texts = sum(1 for c, b in zip(cur_qs, bak_qs) if c['text'] == b['text'])
same_opts = sum(1 for c, b in zip(cur_qs, bak_qs) if c['options'] == b['options'])
print(f'Current: {len(cur_qs)} questions, Bak: {len(bak_qs)} questions')
print(f'Same texts: {same_texts}')
print(f'Same options: {same_opts}')

# Check Russian chars in bak
has_rus_bak = sum(1 for q in bak_qs if re.search(r'[а-яё]', q['text'], re.IGNORECASE))
has_rus_cur = sum(1 for q in cur_qs if re.search(r'[а-яё]', q['text'], re.IGNORECASE))
print(f'Russian chars in current: {has_rus_cur}')
print(f'Russian chars in bak: {has_rus_bak}')

# Show diff in first 3
for i in range(min(5, len(cur_qs))):
    cid = cur_qs[i]['id']
    bid = bak_qs[i]['id']
    ct = cur_qs[i]['text'][:60]
    bt = bak_qs[i]['text'][:60]
    cd = cur_qs[i]['difficulty']
    bd = bak_qs[i]['difficulty']
    if ct != bt or cd != bd:
        print(f'\n  {cid}: [cur] diff={cd} {ct}')
        print(f'  {bid}: [bak] diff={bd} {bt}')
    else:
        print(f'  {cid}: одинаково diff={cd}')

# Check if bak has the user's content edits
print(f'\n--- First bak question ---')
q = bak_qs[0]
print(f'ID: {q["id"]}')
print(f'Text: {q["text"][:80]}')
print(f'Options: {q["options"]}')
print(f'Difficulty: {q["difficulty"]}')