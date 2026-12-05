def buttonLabelToEdge(label: str):
    if label == 'bksp':
        return lambda n: n//10
    if label == 'oct':
        return lambda n: int(oct(n)[2:])
    if label[0] == '*':
        return lambda n: n * int(label[1:])
    if label[0] == '/':
        return lambda n: n // int(label[1:])
    if '->' in label:
        return lambda n: int(str(n).replace(label[0], label[3]))
    return lambda n: n * 10 + int(label)

buttons = input().strip('[]').split('] [')
edges = list(map(buttonLabelToEdge, buttons))

fringe = {0}
visited = set()

# Part 1: 3 steps
for _ in range(3):
    for n in fringe - visited:
        fringe |= set(f(n) for f in edges)
        visited.add(n)
print(sum(fringe))

# Part 2: keep going while we find new nodes
while fringe - visited:
    for n in fringe - visited:
        for f in edges:
            if (neighbor := f(n)) < 10_000:
                fringe.add(neighbor)
        visited.add(n)
print(sum(fringe))
