from sys import stdin
from bisect import bisect_left
import time

t0 = time.time()

rows = [[x for x, c in enumerate(line) if c == '#']
        for y, line in enumerate(stdin)]

t1 = time.time()

total = 0
for y, row in enumerate(rows[:-1]):
    for i, left in enumerate(row[:-1]):
        for right in row[i + 1:]:
            side = right - left
            if y + side >= len(rows):
                break
            bottom = rows[y + side]
            j = bisect_left(bottom, left, 0, len(bottom) - 1)
            if bottom[j] != left:
                continue
            k = bisect_left(bottom, right, j)
            if k == len(bottom) or bottom[k] != right:
                continue
            total += 1

t2 = time.time()

print(total)
print('parse: ', t1 - t0)
print('solve: ', t2 - t1)
