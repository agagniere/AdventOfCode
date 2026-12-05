from sys import stdin

from utils import *

print(sum([d.size for d in tree(stdin).values() if d.size <= 100000]))
