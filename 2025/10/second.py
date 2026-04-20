import heapq

def lines():
    while True:
        try:
            yield input()
        except:
            break

def day10():
    total = 0
    machines = list(lines())
    machines.sort(key=len)
    for i, line in enumerate(machines):
        words = line.split(' ')
        buttons = [set(map(int, word[1:-1].split(','))) for word in words[1:-1]]
        target = tuple(map(int, words[-1][1:-1].split(',')))
        #print(target, buttons)
        cost = fewest_actions(target, buttons)
        print(f'[{i:3}/{len(machines):3}] {cost}')
        total += cost
    return total

def fewest_actions(target: tuple[int], buttons: list[set[int]]) -> int:
    start = tuple(0 for _ in target)
    fringe = [(max(target), max(target), 0, target, set())]
    seen = set()
    visited = 0
    dedup = 0
    avoided = 0
    #print(f'{"current":30} {"cst":3} {"fringe":9} {"seen":20} {"deduped":9} {"avoided"}')
    while fringe:
        _, _, cost, cur, used = heapq.heappop(fringe)
        visited += 1
        if visited % 100000 == 0:
            print(f'{cur.__repr__():30} {cost:3} {len(fringe):9} {len(seen):20} {dedup:9} {avoided}')
        for i, button in enumerate(buttons):
            if i in used:
                continue
            maxpress = min(c for j,c in enumerate(cur) if j in button)
            for times in range(maxpress, 0, -1):
                neigh = tuple(jolt - times if j in button else jolt for j, jolt in enumerate(cur))
                if neigh in seen:
                    dedup += 1
                    continue
                ncost = cost + times
                if neigh == start:
                    print(f'visited: {visited}, remaining considered: {len(fringe)}, seen: {len(seen)}')
                    return ncost
                possible = True
                for j, jolt in enumerate(neigh):
                    if jolt == 0:
                        continue
                    possible = False
                    for k, b in enumerate(buttons):
                        if k in used or k == i:
                            continue
                        if j in b:
                            possible = True
                            break
                    if not possible:
                        break
                if not possible:
                    avoided += times
                    break
                heapq.heappush(fringe, (ncost + max(neigh), max(neigh), ncost, neigh, used | {i}))
                if len(fringe) > 1000000:
                    fringe.pop()
                seen.add(neigh)
    return None

print(day10())
