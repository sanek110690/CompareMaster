import json

PATH = 'app/src/music/assets/questions-en.json'
raw = open(PATH, encoding='utf-8').read()
lines = raw.split('\n')

# Find the malformed key line: starts with '"id {' and contains '": "q0002",'
bad_idx = None
for i, line in enumerate(lines):
    s = line.strip()
    if s.startswith('"id {') and s.endswith('": "q0002",'):
        bad_idx = i
        bad_line = line
        break

assert bad_idx is not None, 'Malformed id line not found!'
print(f'Found malformed key at line {bad_idx+1}')

# Parse the fake one-entry object: {"<giant key>": "q0002"}
s = bad_line.strip().rstrip(',')          # '"id {...}": "q0002"'
frag = json.loads('{' + s + '}')
key = list(frag.keys())[0]                  # decoded giant key
assert frag[key] == 'q0002'

# Recover q0001 from the key: 'id ' + '{...},'
inner = key[3:].strip()
assert inner.startswith('{') and inner.endswith('},')
inner = inner[:-1]                          # drop trailing comma
q1 = json.loads(inner)
assert q1['id'] == 'q0001' and q1['text'].startswith('Which fact about Brian Eno')
print('Recovered q0001:', q1['text'])

# Rebuild q0002 from the current (broken) object: everything except the bad key, id first
# Locate the enclosing object braces for the bad line.
start = bad_idx
while lines[start].strip() != '{':
    start -= 1
end = bad_idx
while lines[end].strip() != '},':
    end += 1

# Load the broken object as JSON to grab its real fields
obj_text = '\n'.join(lines[start:end+1]).rstrip()
if obj_text.endswith(','):
    obj_text = obj_text[:-1]
broken = json.loads(obj_text)
q2 = {'id': 'q0002'}
for k, v in broken.items():
    if k == key:
        continue
    q2[k] = v

assert q2['text'].startswith('What are Jethro Tull')
print('Rebuilt q0002:', q2['text'])

# Serialize both with 2-space indent, then shift to 4-space base to match file
def block(obj):
    txt = json.dumps(obj, ensure_ascii=False, indent=2)
    return '\n'.join('    ' + ln for ln in txt.split('\n'))

replacement = [block(q1) + ',', block(q2) + ',']

new_lines = lines[:start] + replacement + lines[end+1:]
new_raw = '\n'.join(new_lines)

# Validate
data = json.loads(new_raw)
ids = [q.get('id') for q in data['questions']]
assert 'q0001' in ids and 'q0002' in ids
assert ids[0] == 'q0001' and ids[1] == 'q0002'
print(f'\nOK. Total EN questions: {len(ids)}')
print(f'First ids: {ids[:5]}')

open(PATH, 'w', encoding='utf-8').write(new_raw)
print('Written.')