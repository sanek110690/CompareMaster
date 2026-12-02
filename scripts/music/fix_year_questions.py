import json, os, sys, re

EN_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-en.json")
RU_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "app", "src", "music", "assets", "questions-ru.json")

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix_year_report.txt')
sys.stdout = open(OUT, 'w', encoding='utf-8')

# Load both files
with open(EN_PATH, 'r', encoding='utf-8') as f:
    en_pack = json.load(f)
with open(RU_PATH, 'r', encoding='utf-8') as f:
    ru_pack = json.load(f)

en_qs = en_pack['questions']
ru_qs = ru_pack['questions']

# Build ru lookup by id
ru_lookup = {q['id']: q for q in ru_qs}
en_lookup = {q['id']: q for q in en_qs}

# Find year-type questions: those where RU correctIndex points to a year (4-digit number)
year_pattern = re.compile(r'^\d{4}$')

broken = []
fixed_en = 0

for q in en_qs:
    qid = q['id']
    ru_q = ru_lookup.get(qid)
    if not ru_q:
        continue
    
    # Check if the question is about a year
    text = q.get('text', '')
    is_year_question = any(word in text.lower() for word in 
                           ['when was', 'when did', 'in what year', 'released in', 'what year was'])
    
    if not is_year_question:
        continue
    
    # Find the correct answer from the RU version (which is correct)
    # The RU correct answer is at ru_q['correctIndex']
    ru_ci = ru_q.get('correctIndex', -1)
    ru_opts = ru_q.get('options', [])
    if not (0 <= ru_ci < len(ru_opts)):
        continue
    
    ru_correct = ru_opts[ru_ci]
    
    # If ru_correct is a year (4 digits)
    if not year_pattern.match(str(ru_correct)):
        continue  # Not a year question
    
    # Now check the EN version
    en_ci = q.get('correctIndex', -1)
    en_opts = q.get('options', [])
    if not (0 <= en_ci < len(en_opts)):
        continue
    
    en_correct = en_opts[en_ci]
    
    # If EN correct is not a year but should be, it's broken
    if not year_pattern.match(str(en_correct)):
        broken.append((qid, text[:80], ru_correct, en_correct, en_opts))
    
    # Also check: is the correct year even in the options?
    if ru_correct not in en_opts:
        broken.append((qid, "YEAR MISSING: " + text[:60], ru_correct, en_correct, en_opts))

print(f"Found {len(broken)} broken year questions")
for qid, text, ru_correct, en_correct, opts in broken[:30]:
    print(f"\n{qid}:")
    print(f"  text: {text}")
    print(f"  RU correct (year): {ru_correct}")
    print(f"  EN correct (idx={en_lookup[qid]['correctIndex']}): {en_correct}")
    print(f"  EN opts: {opts}")

# Now fix: for each broken question, find the year in the EN options and update correctIndex
# If year is not there, add it
print(f"\n\n=== FIXING ===")
for q in en_qs:
    qid = q['id']
    ru_q = ru_lookup.get(qid)
    if not ru_q:
        continue
    
    text = q.get('text', '')
    is_year_question = any(word in text.lower() for word in 
                           ['when was', 'when did', 'in what year', 'released in', 'what year was'])
    if not is_year_question:
        continue
    
    ru_ci = ru_q.get('correctIndex', -1)
    ru_opts = ru_q.get('options', [])
    if not (0 <= ru_ci < len(ru_opts)):
        continue
    
    correct_year = str(ru_opts[ru_ci])
    if not year_pattern.match(correct_year):
        continue
    
    en_opts = q.get('options', [])
    en_ci = q.get('correctIndex', -1)
    
    # Check if year is already the correct answer
    if en_ci >= 0 and en_ci < len(en_opts) and en_opts[en_ci] == correct_year:
        continue  # Already correct
    
    # Find the year in options
    if correct_year in en_opts:
        # Year is in options but at wrong index - fix correctIndex
        new_ci = en_opts.index(correct_year)
        q['correctIndex'] = new_ci
        fixed_en += 1
        print(f"  {qid}: fixed ci {en_ci} -> {new_ci} (year={correct_year})")
    else:
        # Year NOT in options! Need to add it
        # Find the wrong album name that was there instead
        # The correct answer is the one that used to be at en_ci before fixing
        old_correct = en_opts[en_ci] if 0 <= en_ci < len(en_opts) else '?'
        
        # Replace the current correct answer with the actual year
        # This preserves the balancing
        if 0 <= en_ci < len(en_opts):
            old_val = en_opts[en_ci]
            en_opts[en_ci] = correct_year
            fixed_en += 1
            print(f"  {qid}: replaced '{old_val}' with '{correct_year}' at idx={en_ci}")
            
            # Also update ru_q options? No, RU is correct already.

# Check if we need to also fix RU (probably not, RU uses correct_ru = art.get("year") which works)
print(f"\nFixed {fixed_en} EN questions")

# Save
with open(EN_PATH, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(en_pack, f, ensure_ascii=False, indent=1)
    f.write('\n')
print(f"Saved to {EN_PATH}")

# Final verification
print("\n=== FINAL VERIFICATION ===")
remaining = 0
for q in en_qs:
    text = q.get('text', '')
    is_year = any(word in text.lower() for word in 
                  ['when was', 'when did', 'in what year', 'released in', 'what year was'])
    if not is_year:
        continue
    ci = q.get('correctIndex', -1)
    opts = q.get('options', [])
    if ci >= 0 and ci < len(opts):
        val = opts[ci]
        if not year_pattern.match(str(val)):
            remaining += 1
            if remaining <= 5:
                print(f"  STILL BROKEN: {q['id']}: ci={ci} val={val} opts={opts}")

print(f"Remaining broken year questions: {remaining}")

# Verify correctIndex distribution after fix
from collections import Counter
ci_dist = Counter(q['correctIndex'] for q in en_qs)
print(f"correctIndex distribution: {dict(sorted(ci_dist.items()))}")