from collections import defaultdict
from math import prod
from sys import stdin


def power(line):
    game, draws = line.strip().split(': ')
    maximum = defaultdict(int)
    for draw in draws.split('; '):
        for group in draw.split(', '):
            count, color = group.split(' ')
            count = int(count)
            maximum[color] = max(maximum[color], count)
    return prod(maximum.values())

if __name__ == '__main__':
    print(sum(map(power, stdin)))
