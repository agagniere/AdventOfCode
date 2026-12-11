from sys import stdin
from collections import deque

from utils import Point, line_groups
from common import parse

def distance_to_shelter(start: Point, tiles: set, end: Point):
    fringe = deque([(start, 0)])
    seen = {start}
    while fringe:
        pos, cost = fringe.popleft()
        for n in pos.neighbors():
            if n not in tiles:
                continue
            if n == end:
                return cost + 1
            if n in seen:
                continue
            seen.add(n)
            fringe.append((n, cost + 1))
    return None

result = 1
for group in line_groups(stdin):
    robots, walkable, shelters = parse(group)
    cost = sum(distance_to_shelter(r, walkable, s) for r,s in zip(robots, shelters))
    result *= cost
    print(cost)

print(result)
