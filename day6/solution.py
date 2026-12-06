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

edge_len = len(counts[3]) // 4 + 2

grid = [[0 for _ in range(edge_len)] for _ in range(edge_len)]

grid[0][0] = counts[2][0]
used = {grid[0][0]}

for y in range(len(grid)):
    for x in range(len(grid[y])):
        needed = []

        for ox, oy in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            if (0 <= (x + ox) < edge_len) and (0 <= (y + oy) < edge_len):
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


print("Part 1:", grid[edge_len // 2][edge_len // 2])


desired_id_coords = {
    1: Vec2(47, 30),
    2: Vec2(29, 59),
    3: Vec2(56, 35),
}

actual_id_coords = dict()

# Found needed operations by plotting

# horizontal flip
for y in range(len(grid)):
    for x in range(len(grid[y]) // 2):
        t = grid[y][x]
        grid[y][x] = grid[y][len(grid) - x - 1]
        grid[y][len(grid) - x - 1] = t

for y in range(len(grid) // 2):
    grid[y], grid[len(grid) - y - 1] = grid[len(grid) - y - 1], grid[y]

for y in range(len(grid)):
    for x in range(len(grid[y])):
        id = grid[y][x]
        if id in desired_id_coords or id == 2026:
            actual_id_coords[id] = Vec2(x, y)


offset = desired_id_coords[1] - actual_id_coords[1]
pos_2026 = actual_id_coords[2026] + offset

print(f"Part 2: {pos_2026.x},{pos_2026.y}")
