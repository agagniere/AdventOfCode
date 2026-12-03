from sys import stdin
from bisect import bisect_right
import time

t0 = time.time()

rows = [[x for x, c in enumerate(line) if c == '#']
        for y, line in enumerate(stdin)]

t1 = time.time()

total = 0
for y_top_left, row_top_left in enumerate(rows[:-1]):
    for x_top_left in row_top_left:
        for y_top_right, row_top_right in enumerate(rows[y_top_left:-1], y_top_left):
            for x_top_right in row_top_right[bisect_right(row_top_right, x_top_left):]:
                #print((x_top_left, y_top_left), (x_top_right, y_top_right))
                dx = x_top_right - x_top_left
                dy = y_top_right - y_top_left
                if y_top_right + dx >= len(rows):
                    break
                if (x_top_left - dy) in rows[y_top_left + dx] and (x_top_right - dy) in rows[y_top_right + dx]:
                    total += 1

t2 = time.time()

print(total)
print('parse: ', t1 - t0)
print('solve: ', t2 - t1)
