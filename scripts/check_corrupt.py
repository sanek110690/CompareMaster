import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
events = ['holiday', 'halloween', 'space_week', 'valentines', 'womens_day', 'victory_day']

for event in events:
    for lang in ['ru', 'en']:
        path = os.path.join(BASE, 'app', 'src', 'main', 'assets', f'questions-{event}-{lang}.json')
        if not os.path.exists(path):
            continue
        size = os.path.getsize(path)
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = f.read()
            pack = json.loads(data)
            print(f'{event}-{lang}: OK ({size} bytes, {len(pack["questions"])} questions)')
        except json.JSONDecodeError as e:
            print(f'{event}-{lang}: CORRUPT! {e}')
            print(f'  File size: {size}')
            # Show first 200 bytes
            with open(path, 'r', encoding='utf-8', errors='replace') as f:
                first = f.read(200)
            print(f'  First 200: {repr(first[:100])}')