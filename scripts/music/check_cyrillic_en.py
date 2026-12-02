import json, re, sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

with open('app/src/music/assets/questions-en.json', encoding='utf-8') as f:
    data = json.load(f)['questions']

cyr = re.compile(r'[а-яА-ЯёЁ]')

# categorize issues
issues_text = []
issues_expl = []
issues_opt = []

for q in data:
    text = q.get('text', '')
    expl = q.get('explanation', '')
    opts = q.get('options', [])
    
    if cyr.search(text):
        issues_text.append(text)
    if cyr.search(expl):
        issues_expl.append(expl)
    for i, opt in enumerate(opts):
        if cyr.search(opt):
            issues_opt.append(opt)

print(f"=== Issues in 'text' field: {len(issues_text)} ===")
# find most common patterns
words = Counter()
for t in issues_text:
    # extract all Cyrillic words
    w = re.findall(r'[а-яёА-ЯЁ]+', t)
    for word in w:
        words[word.lower()] += 1
for w, c in words.most_common(30):
    print(f"  {w}: {c}")

print(f"\n=== Issues in 'options' field: {len(issues_opt)} ===")
opt_words = Counter()
for t in issues_opt:
    w = re.findall(r'[а-яёА-ЯЁ]+', t)
    for word in w:
        opt_words[word.lower()] += 1
for w, c in opt_words.most_common(30):
    print(f"  {w}: {c}")

print(f"\n=== Issues in 'explanation' field: {len(issues_expl)} ===")
exp_words = Counter()
for t in issues_expl:
    w = re.findall(r'[а-яёА-ЯЁ]+', t)
    for word in w:
        exp_words[word.lower()] += 1
for w, c in exp_words.most_common(30):
    print(f"  {w}: {c}")

print(f"\n=== Full sample of text issues (first 20) ===")
for t in issues_text[:20]:
    # show text with Cyrillic highlighted
    print(f"  [TEXT] {t}")

print(f"\n=== Full sample of option issues (first 20) ===")
for t in issues_opt[:20]:
    print(f"  [OPT] {t}")

print(f"\n=== Full sample of explanation issues (first 20) ===")
for t in issues_expl[:20]:
    print(f"  [EXPL] {t}")