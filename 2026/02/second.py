from collections import Counter

pattern = 'roygbv'
rem = Counter(input())

i = 0
while sum(rem.values()):
    i += len(pattern)
    while rem[pattern[i % len(pattern)]] == 0:
        i -= 1
    rem[pattern[i % len(pattern)]] -= 1

print(i)
