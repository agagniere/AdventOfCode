from utils import Point

def parse(line_group: list[str]) -> (list[Point], set, list):
    robots = []
    walkable = set()
    shelters = []
    for y, row in enumerate(line_group):
        for x, c in enumerate(row):
            if c != '#':
                walkable.add((x,y))
            if c == '@':
                robots.append(Point(x,y))
            elif c == 'S':
                shelters.append((x,y))
    return robots, walkable, shelters
