import re
data = open('scripts/build_6000_final.py','r',encoding='utf-8').read()
tuples = re.findall(r'\(\"[^\"]+\",\"[^\"]+\",\"(pop|rock|hiphop|metal|electronic|jazz)\"', data)
from collections import Counter
c = Counter(tuples)
print('Artists per genre:', dict(c))
print('Total:', len(tuples))