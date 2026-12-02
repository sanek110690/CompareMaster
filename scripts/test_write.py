import json, os, shutil, tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(BASE, 'app', 'src', 'music', 'assets', 'questions-ru.json')

# Just try to write directly
with open(path, 'r', encoding='utf-8') as f:
    pack = json.load(f)
print(f"Loaded {len(pack['questions'])} questions OK")

# Write to temp file first
tmpdir = os.path.join(BASE, 'scripts', 'tmp')
os.makedirs(tmpdir, exist_ok=True)
tf = tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', delete=False, suffix='.json', dir=tmpdir)
json.dump(pack, tf, ensure_ascii=False, indent=1)
tf.write('\n')
tmp_path = tf.name
tf.close()
print(f"Temp file written: {tmp_path}")

# Try copy
try:
    shutil.copy(tmp_path, path)
    print("Copy succeeded!")
except Exception as e:
    print(f"Copy failed: {e}")

os.unlink(tmp_path)
print("Cleanup done")