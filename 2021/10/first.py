import sys

score_per_char = {
    ')': 3,
    ']': 57,
    '}': 1197,
    '>': 25137
}

brackets = {
    '(': ')',
    '[': ']',
    '{': '}',
    '<': '>'
}

total = 0
for line in sys.stdin:
    queue = []
    for c in line.strip('\n'):
        if c in brackets:
            queue.append(brackets[c])
        elif queue and c != queue.pop():
            total += score_per_char[c]
print(total)
