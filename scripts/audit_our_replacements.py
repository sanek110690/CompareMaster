import json
import os
import re

# Find all fix_*.py scripts and extract the batch data
script_dir = 'scripts'
fix_scripts = sorted([f for f in os.listdir(script_dir) if f.startswith('fix_') and f.endswith('.py')])

# Read the current RU file to see what questions we have
d = json.load(open('app/src/music/assets/questions-ru.json', encoding='utf-8'))
qs = {q['id']: q for q in d['questions']}

# Collect all IDs we replaced from the batch definitions in scripts
replaced_ids = set()
for script in fix_scripts:
    content = open(os.path.join(script_dir, script), encoding='utf-8').read()
    # extract "id": "qXXXX" patterns
    ids = re.findall(r'"id":\s*"(q\d+)"', content)
    replaced_ids.update(ids)

print(f'Найдено {len(replaced_ids)} заменённых ID\n')

# Check their current difficulty
from collections import Counter
diff_counts = Counter()
for qid in sorted(replaced_ids, key=lambda x: int(x[1:])):
    q = qs.get(qid)
    if q:
        diff_counts[q.get('difficulty', 0)] += 1

print('Распределение difficulty среди наших замен:')
for d in sorted(diff_counts):
    print(f'  difficulty {d}: {diff_counts[d]}')
print()

# List by group - match each script to its topic
print('По группам:')
script_topics = {
    'fix_stangetz_11': 'The Girl from Ipanema (Stan Getz)',
    'fix_eagles_9': 'Hotel California (Eagles)',
    'fix_carlos_9': 'Switched-On Bach (Wendy Carlos)',
    'fix_jarrett_8': 'The Köln Concert (Keith Jarrett)',
    'fix_smith_8': 'Either/Or (Elliott Smith)',
    'fix_system_8': 'Toxicity (System of a Down)',
    'fix_sunra_8': 'Space Is the Place (Sun Ra)',
    'fix_drake_8': 'Pink Moon (Nick Drake)',
    'fix_llcoolj_8': 'Mama Said Knock You Out (LL Cool J)',
    'fix_queensryche_8': 'Operation: Mindcrime (Queensrÿche)',
    'fix_elliott_7': 'Born to Run → Elliott Smith',
    'fix_jethrotull_7': 'Aqualung (Jethro Tull)',
    'fix_byrds_8': 'Mr. Tambourine Man (The Byrds)',
    'fix_accept_8': 'Balls to the Wall (Accept)',
    'fix_korn_7': 'Follow the Leader (Korn)',
    'fix_sabaton_7': 'The Art of War (Sabaton)',
    'fix_artieshaw_7': 'Begin the Beguine (Artie Shaw)',
    'fix_getzgilberto_7': 'Getz/Gilberto',
    'fix_sabbath_6': 'Paranoid (Black Sabbath)',
    'fix_petshopboys_6': 'West End Girls (Pet Shop Boys)',
    'fix_eurythmics_6': 'Sweet Dreams (Eurythmics)',
    'fix_oxygene_6': 'Oxygène (Jean-Michel Jarre)',
    'fix_prodigy_7': 'The Fat of the Land (The Prodigy)',
    'fix_seeyou_7': 'See You Again (Wiz Khalifa)',
    'fix_cher_6': 'Believe (Cher)',
    'fix_mcferrin_6': "Don't Worry, Be Happy (Bobby McFerrin)",
    'fix_reich_6': 'Music for 18 Musicians (Steve Reich)',
    'fix_richie_6': "Can't Slow Down (Lionel Richie)",
    'fix_ensiferum_6': 'Ensiferum',
    'fix_savage_7': 'Savage (Megan Thee Stallion)',
    'fix_paradiselost_6': 'Gothic (Paradise Lost)',
    'fix_leftfield_6': 'Leftism (Leftfield)',
    'fix_pearljam_6': 'Ten (Pearl Jam)',
    'fix_zorn_6': 'The Big Gundown (John Zorn)',
    'fix_bigpun_6': 'Capital Punishment (Big Pun)',
    'fix_rickymartin_6': 'Ricky Martin',
    'fix_vibraphone_6': 'Vibraphone',
    'fix_detroit_6': 'Detroit techno',
}

for script in fix_scripts:
    name = script.replace('.py', '')
    topic = script_topics.get(name, name)
    ids_in_script = re.findall(r'"id":\s*"(q\d+)"', open(os.path.join(script_dir, script), encoding='utf-8').read())
    print(f'\n{topic}:')
    for qid in sorted(ids_in_script, key=lambda x: int(x[1:])):
        q = qs.get(qid)
        if q:
            print(f'  {qid}: diff={q["difficulty"]} — {q["text"][:80]}')