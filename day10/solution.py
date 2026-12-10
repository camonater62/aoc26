import sys
from collections import deque

regions = sys.stdin.read().split("\n\n")

sums = []
for region in regions:
    grid = [list(row) for row in region.split("\n")]
    # multi-source BFS from every safety point 'S'
    q = deque()
    dist = {}
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == "S":
                dist[(x, y)] = 0
                q.append((x, y))
    while q:
        x, y = q.popleft()
        d = dist[(x, y)]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid) and (nx, ny) not in dist:
                if grid[ny][nx] == "#":
                    continue
                dist[(nx, ny)] = d + 1
                q.append((nx, ny))
    total = 0
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == "@":
                total += dist.get((x, y), -1)
    sums.append(total)

product = 1
for s in sums:
    product *= s
print(product)