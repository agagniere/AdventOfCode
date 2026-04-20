import sys
from collections import defaultdict

from utils import Point


def tokenize(line: str):
    acc = None
    for c in line:
        if c in 'sn':
            acc = c
        else:
            yield acc + c if acc else c
            acc = None

def flip(tiles: dict, instructions: str):
    pos = Point(0,0)
    for token in tokenize(instructions.strip('\n')):
        pos = pos.next(token)
    tiles[pos] = not tiles[pos]

def count(tiles: dict):
    return sum(1 for t in tiles.values() if t)

if __name__ == '__main__':
    tiles = defaultdict(bool)
    for line in sys.stdin:
        flip(tiles, line)
    print(count(tiles))
