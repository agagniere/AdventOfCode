from itertools import zip_longest
from sys import stdin

lines = map(str.strip, stdin)

def create_range(text):
    start, end = map(int, text.split('-'))
    return range(start, end + 1)
