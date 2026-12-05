from sys import stdin

lines = map(str.strip, stdin)

def convert(letter):
    return 'ABCXYZ'.index(letter) % 3

def score(opponent, me):
    return me + 1 + 3 * ((me + 4 - opponent) % 3)
