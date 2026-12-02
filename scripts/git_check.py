import json, os, subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Get git diff for holiday files
for fname in ['questions-holiday-en.json', 'questions-holiday-ru.json']:
    path = os.path.join('app', 'src', 'main', 'assets', fname)
    
    # Show what changed
    result = subprocess.run(
        ['git', 'diff', 'HEAD', '--', path],
        capture_output=True, text=True, cwd=BASE
    )
    
    # Filter to show only h064-related changes
    lines = result.stdout.split('\n')
    relevant = [l for l in lines if any(x in l for x in ['h064', 'h063', 'h160', 'h248', 'h288', 'h040', 'h174', 'h247', 'h251'])]
    
    if relevant:
        print(f'\n=== {fname} relevant changes ===')
        for l in relevant:
            print(l)
    
    # Count total CI changes
    ci_changes = [l for l in lines if '"correctIndex"' in l]
    print(f'{fname}: {len(ci_changes)} correctIndex changes in git diff')