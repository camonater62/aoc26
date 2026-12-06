import sys
from collections import defaultdict
from dataclasses import dataclass
import math

adj = defaultdict(set)


for line in sys.stdin.read().splitlines():
    a, rest = line.split("-")
    a = int(a)
    connections = map(int, rest.split(","))

    for c in connections:
        adj[a].add(c)
        adj[c].add(a)

by_degree = sorted(adj.keys(), key=lambda x: len(adj[x]))

N = math.isqrt(len(adj))

grid = [[0 for _ in range(N)] for _ in range(N)]

used = set()
for y in range(N):
    for x in range(N):
        known_neighbors = []

        if y > 0:
            known_neighbors.append(grid[y - 1][x])
        if x > 0:
            known_neighbors.append(grid[y][x - 1])

        next_id = 0

        if len(known_neighbors) == 2:
            candidate = adj[grid[y][x - 1]] & adj[grid[y - 1][x]] - {grid[y - 1][x - 1]}
            next_id = candidate.pop()
        else:
            for id in by_degree:
                if id not in used and all(n in adj[id] for n in known_neighbors):
                    next_id = id
                    break

        used.add(next_id)
        grid[y][x] = next_id


print("Part 1:", grid[N // 2][N // 2])


@dataclass(frozen=True)
class Vec2:
    x: int = 0
    y: int = 0

    def __add__(self, other: "Vec2") -> "Vec2":
        return Vec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vec2") -> "Vec2":
        return Vec2(self.x - other.x, self.y - other.y)


desired_id_coords = {
    1: Vec2(47, 30),
    2: Vec2(29, 59),
    3: Vec2(56, 35),
}

accessors = [
    lambda x, y: grid[y][x],  # identity
    lambda x, y: grid[y][N - x - 1],  # horizontal reflection
    lambda x, y: grid[N - y - 1][x],  # vertical reflection
    lambda x, y: grid[N - y - 1][N - x - 1],  # 180 deg rotation
    lambda x, y: grid[x][y],  # transpose
    lambda x, y: grid[N - x - 1][y],  # 90 deg rotation
    lambda x, y: grid[x][N - y - 1],  # 90 deg rotation
    lambda x, y: grid[N - x - 1][N - y - 1],  # diagonal mirror
]


def find_important_points(access):
    actual_id_coords = dict()
    for y in range(N):
        for x in range(N):
            id = access(x, y)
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
