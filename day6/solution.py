import sys
from collections import defaultdict
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Vec2:
    x: int = 0
    y: int = 0

    def __add__(self, other: "Vec2") -> "Vec2":
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vec2") -> "Vec2":
        return Vec2(self.x - other.x, self.y - other.y)


lines = [line for line in sys.stdin.readlines()]

adj = defaultdict(set)

for line in lines:
    a, connections = line.split("-")
    a = int(a)
    if "," in connections:
        connections = map(int, connections.split(","))
    else:
        connections = [
            int(connections),
        ]

    for c in connections:
        adj[a].add(c)
        adj[c].add(a)

counts = defaultdict(list)
for k, v in adj.items():
    counts[len(v)].append(k)

N = len(counts[3]) // 4 + 2

grid = [[0 for _ in range(N)] for _ in range(N)]

used = set()
for y in range(len(grid)):
    for x in range(len(grid[y])):
        needed = []

        for ox, oy in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            if (0 <= (x + ox) < N) and (0 <= (y + oy) < N):
                if grid[y + oy][x + ox] != 0:
                    needed.append(grid[y + oy][x + ox])

        if x != 0 and y != 0 and len(needed) == 0:
            continue

        next_id = 0
        for id in counts[2]:
            if id not in used and all(n in adj[id] for n in needed):
                next_id = id
                break
        if next_id == 0:
            for id in counts[3]:
                if id not in used and all(n in adj[id] for n in needed):
                    next_id = id
                    break
        if next_id == 0:
            for id in counts[4]:
                if id not in used and all(n in adj[id] for n in needed):
                    next_id = id
                    break
        assert id != 0
        used.add(id)
        grid[y][x] = next_id


print("Part 1:", grid[N // 2][N // 2])


desired_id_coords = {
    1: Vec2(47, 30),
    2: Vec2(29, 59),
    3: Vec2(56, 35),
}

accessors = [
    lambda x, y: grid[y][x],  # identity
    lambda x, y: grid[y][N - x - 1],  # horizontal reflection
    lambda x, y: grid[N - y - 1][x],  # vertical reflection
    lambda x, y: grid[N - y - 1][N - x - 1],  # 180 rotation
    # transposed versions:
    lambda x, y: grid[x][y],  # identity
    lambda x, y: grid[N - x - 1][y],  # horizontal reflection
    lambda x, y: grid[x][N - y - 1],  # vertical reflection
    lambda x, y: grid[N - x - 1][N - y - 1],  # 180 rotation
]


def find_important_points(access):
    actual_id_coords = dict()
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            id = access(y, x)
            if id in desired_id_coords or id == 2026:
                actual_id_coords[id] = Vec2(x, y)
    return actual_id_coords


for accessor in accessors:
    points = find_important_points(accessor)
    if (
        points[2] - points[1] == desired_id_coords[2] - desired_id_coords[1]
        and points[3] - points[1] == desired_id_coords[3] - desired_id_coords[1]
    ):
        offset = desired_id_coords[1] - points[1]
        pos_2026 = points[2026] + offset
        print(f"Part 2: {pos_2026.x},{pos_2026.y}")
