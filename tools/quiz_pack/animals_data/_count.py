import os, re

files = [f for f in os.listdir('.') if f.endswith('.py') and f != '__init__.py' and f != '_count.py']
files.sort()

counts = {}
for fname in files:
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    count = content.count("'d':") + content.count('"d":')
    prefix = fname.split('_')[0]
    counts[prefix] = counts.get(prefix, 0) + count

for k, v in sorted(counts.items()):
    print(f'{k}: {v}')
print(f'Total: {sum(counts.values())}')
