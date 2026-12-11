# /// script
# dependencies = [
#   'numpy'
# ]
# ///


import sys
from collections import defaultdict
import numpy

equations = []
values = []

for line in map(str.rstrip, sys.stdin):
    name, ins = line.split(' is ')
    if ins[:2] == 'at':
        x, y = map(int, ins[3:].split(','))
        values.append((x, y))
        equations.append({name:1})
    elif ins[:3] == 'bet':
        A, B = ins[len('between '):].split(' and ')
        values.append((0, 0))
        equations.append({name:2, A: -1, B: -1})
    else:
        offset, O = ins.split(' from ')
        x, y = map(int, offset.split(','))
        values.append((x, y))
        equations.append({name:1, O: -1})

N = len(equations)
variables = list(sorted(set(k for e in equations for k in e.keys())))
index_of = {v:i for i,v in enumerate(variables)}
M = len(variables)

Q = numpy.zeros((N, M), dtype=int)
Vx = numpy.zeros(N, dtype=int)
Vy = numpy.zeros(N, dtype=int)

for i, e in enumerate(equations):
    Vx[i] = values[i][0]
    Vy[i] = values[i][1]
    for k,v in e.items():
        Q[i, index_of[k]] = v

print(variables)
print(M, N)
print('\n'.join(map(str, Q)))

x, _, _, _ = numpy.linalg.lstsq(Q, Vx)
y, _, _, _ = numpy.linalg.lstsq(Q, Vy)
print(x[index_of['SHOVEL']], y[index_of['SHOVEL']])
print(x[index_of['X']], y[index_of['X']])
