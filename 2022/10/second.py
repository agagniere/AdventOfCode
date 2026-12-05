from sys import stdin

from utils import *

for cycle, X in solve(stdin):
    cursor = cycle % 40
    print(' #'[abs(X - cursor) <= 1],
          end = ['', '\n'][cursor == 39])
