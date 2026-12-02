import os, re, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def rename_content(filepath, old, new):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    if old in content:
        content = content.replace(old, new)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

# 1. build.gradle.kts
print('=== 1. build.gradle.kts ===')
gradle = os.path.join(root, 'app', 'build.gradle.kts')
with open(gradle, 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('namespace = "com.abvsoft.quiz"', 'namespace = "com.abvsoft.compare"')
c = c.replace('applicationId = "com.abvsoft.quiz"', 'applicationId = "com.abvsoft.compare"')
# Replace only the flavor applicationIds (quiz. -> compare.)
import re
c = re.sub(r'applicationId = "com\.abvsoft\.quiz\.', 'applicationId = "com.abvsoft.compare.', c)
c = c.replace('quiz_master', 'compare_master')
with open(gradle, 'w', encoding='utf-8') as f:
    f.write(c)
print('  OK')

# 2. strings.xml
print('=== 2. strings.xml ===')
sxml = os.path.join(root, 'app', 'src', 'main', 'res', 'values', 'strings.xml')
with open(sxml, 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('Quiz Master', 'Compare Master')
c = c.replace('Квиз Мастер', 'Compare Master')
with open(sxml, 'w', encoding='utf-8') as f:
    f.write(c)
print('  OK')

# 3. AGENTS.md
print('=== 3. AGENTS.md ===')
agents = os.path.join(root, 'AGENTS.md')
rename_content(agents, 'Quiz', 'CompareMaster')
rename_content(agents, 'quiz', 'compare')
print('  OK')

# 4. settings.gradle.kts
print('=== 4. settings.gradle.kts ===')
settings = os.path.join(root, 'settings.gradle.kts')
with open(settings, 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('name = "Quiz"', 'name = "CompareMaster"')
c = c.replace('"Quiz"', '"CompareMaster"')
with open(settings, 'w', encoding='utf-8') as f:
    f.write(c)
print('  OK')

# 5. AndroidManifest.xml
print('=== 5. AndroidManifest.xml ===')
manifest = os.path.join(root, 'app', 'src', 'main', 'AndroidManifest.xml')
rename_content(manifest, 'com.abvsoft.quiz', 'com.abvsoft.compare')
print('  OK')

# 6. Kotlin files: replace package + imports
print('=== 6. Kotlin files ===')
count = 0
for dirpath, dirnames, filenames in os.walk(os.path.join(root, 'app', 'src')):
    for fn in filenames:
        if fn.endswith('.kt'):
            fp = os.path.join(dirpath, fn)
            with open(fp, 'r', encoding='utf-8') as f:
                c = f.read()
            if 'com.abvsoft.quiz' in c:
                c = c.replace('com.abvsoft.quiz', 'com.abvsoft.compare')
                with open(fp, 'w', encoding='utf-8') as f:
                    f.write(c)
                count += 1
                if count <= 5:
                    print(f'  {fn}')
print(f'  Total files changed: {count}')

# 7. Move directories: com/abvsoft/quiz -> com/abvsoft/compare
print('=== 7. Move directories ===')
for dirpath, dirnames, filenames in os.walk(os.path.join(root, 'app', 'src')):
    if 'com' in dirnames:
        com_dir = os.path.join(dirpath, 'com')
        for d in os.listdir(com_dir):
            if d == 'abvsoft':
                abv_dir = os.path.join(com_dir, d)
                for sub in os.listdir(abv_dir):
                    if sub == 'quiz':
                        old_pkg = os.path.join(abv_dir, 'quiz')
                        new_pkg = os.path.join(abv_dir, 'compare')
                        os.rename(old_pkg, new_pkg)
                        print(f'  {old_pkg} -> {new_pkg}')
                        break

print()
print('=== DONE ===')