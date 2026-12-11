class Point:
    __match_args__ = ['x', 'y']

    def __init__(self, x, y): self.x, self.y = x, y
    def neighbors(self):
        for d in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            yield self + d
    def distance(self, other): return abs(self.x - other[0]) + abs(self.y - other[1])
    def __add__(self, other): return Point(self.x + other[0], self.y + other[1])
    def __mul__(self, sca): return Point(self.x * sca, self.y * sca)
    def __sub__(self, other): return Point(self.x - other[0], self.y - other[1])
    def __neg__(self): return Point(-self.x, -self.y)
    def __eq__(self, other): return self.x == other[0] and self.y == other[1]
    def __getitem__(self, i): return self.x if i == 0 else self.y
    def __str__(self): return "({}, {})".format(self.x, self.y)
    def __repr__(self): return "({} {})".format(self.x, self.y)
    def __hash__(self): return (self.x, self.y).__hash__()
    def __lt__(self, other): return self.y < other[1]

def line_groups(reader) -> list[str]:
    result = []
    for line in map(str.rstrip, reader):
        if not line:
            yield result
            result = []
            continue
        result.append(line)
    if result:
        yield result
