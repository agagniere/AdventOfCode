from collections import deque

def lines():
    while True:
        try:
            yield input()
        except:
            break

def day10():
    total = 0
    for line in lines():
        words = line.split(' ')
        target = tuple(c == '#' for c in words[0][1:-1])
        buttons = [set(map(int, word[1:-1].split(','))) for word in words[1:-1]]
        total += fewest_actions(target, buttons)
    return total

def fewest_actions(target: tuple[bool], buttons: list[set[int]]) -> int:
    start = tuple(False for _ in target)
    fringe = deque([(start, 0)])
    seen = {start}
    while fringe:
        cur, cost = fringe.popleft()
        for button in buttons:
            neigh = tuple(not light if i in button else light for i, light in enumerate(cur))
            if neigh not in seen:
                if neigh == target:
                    return cost + 1
                fringe.append((neigh, cost + 1))
                seen.add(neigh)
    return None

print(day10())
