import os

d = r'C:\Users\alexb\AndroidStudioProjects\Quiz\tools\quiz_pack\animals_data'
files = [f for f in os.listdir(d) if f.endswith('.py') and f not in ['_count.py', '_count2.py']]
files.sort()
counts = {}
for fname in files:
    with open(os.path.join(d, fname), 'r', encoding='utf-8') as f:
        content = f.read()
    # Count occurrences of "d": (JSON style) and 'd': (Python dict style)
    count = content.count('"d":') + content.count("'d':")
    prefix = fname.split('_')[0]
    counts[prefix] = counts.get(prefix, 0) + count
    print(f'{fname}: {count}')
print('---')
for k, v in sorted(counts.items()):
    print(f'{k}: {v}')
print(f'Total: {sum(counts.values())}')
