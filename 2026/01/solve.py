import sys
from collections import Counter
from math import prod

histo = Counter(int(line) for line in sys.stdin)
ids = sorted(histo.keys(), key=histo.__getitem__)

print('Most frequent: ', prod(ids[-3:]))
print('Least frequent:', prod(ids[:3]))
