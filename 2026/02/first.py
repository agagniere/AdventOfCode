pattern = 'roygbv'

i = 0
for c in input():
    while True:
        i += 1
        if c == pattern[i % len(pattern)]:
            break

print(i)
