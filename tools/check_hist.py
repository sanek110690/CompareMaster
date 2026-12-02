import sys, collections
sys.path.insert(0, 'tools/quiz_pack')
sys.path.insert(0, 'tools')
from quiz_data import his_4, his_5, his_6

for name, data in [('his_4', his_4), ('his_5', his_5), ('his_6', his_6)]:
    qs = data.QUESTIONS
    print(f'{name}: total={len(qs)}, dist={dict(collections.Counter(q["d"] for q in qs))}')
    for i, q in enumerate(qs):
        print(f'  #{i}: d={q["d"]} ru={q["ru"][0][:60]}')
