from sys import stdin
from heapq import heappush, heappop

from utils import Point, line_groups
from common import parse

def heuristic(robots, shelters):
    return max(r.distance(s) for r,s in zip(robots, shelters))

def shortest_path(start: tuple, tiles: set, shelters: tuple):
    h = heuristic(start, shelters)
    fringe = [(h, 0, h, start)]
    seen = {start}
    while fringe:
        t, c, h, pos = heappop(fringe)
        if pos == shelters:
            return c

        for d in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            n = tuple(p+d if p+d in tiles else p for p in pos)
            if n == pos:
                continue
            if n in seen:
                continue
            if n == shelters:
                return c + 1
            seen.add(n)
            nh = heuristic(n, shelters)
            heappush(fringe, (nh + c + 1, c + 1, nh, n))
    return None

result = 1
for group in line_groups(stdin):
    robots, walkable, shelters = parse(group)
    cost = shortest_path(tuple(robots), walkable, tuple(shelters))
    result *= cost
    print(cost)

print(result)
