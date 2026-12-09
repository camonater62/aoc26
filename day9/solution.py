import sys
from copy import deepcopy
from enum import Enum


class Direction(Enum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3


OPENS = {
    "|": {Direction.NORTH, Direction.SOUTH},
    "-": {Direction.EAST, Direction.WEST},
    "L": {Direction.NORTH, Direction.EAST},
    "J": {Direction.NORTH, Direction.WEST},
    "7": {Direction.SOUTH, Direction.WEST},
    "F": {Direction.SOUTH, Direction.EAST},
}

PIECE = {frozenset(dirs): ch for ch, dirs in OPENS.items()}

OPPOSITE = {
    Direction.NORTH: Direction.SOUTH,
    Direction.SOUTH: Direction.NORTH,
    Direction.EAST: Direction.WEST,
    Direction.WEST: Direction.EAST,
}

STEP = {
    Direction.NORTH: (-1, 0),
    Direction.EAST: (0, 1),
    Direction.SOUTH: (1, 0),
    Direction.WEST: (0, -1),
}

BASE_COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    ".": 0,
    "#": 0,
}

grid = [[c for c in line.strip()] for line in sys.stdin.readlines()]

made_changes = True
while made_changes:
    new_grid = deepcopy(grid)
    made_changes = False
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != ".":
                continue

            walls = set()
            connections = set()
            for d in Direction:
                ny, nx = y + STEP[d][0], x + STEP[d][1]
                if not (0 <= ny < len(grid) and 0 <= nx < len(grid[ny])):
                    walls.add(d)
                elif grid[ny][nx] == ".":
                    pass  # empty neighbor: neither wall nor connection
                elif OPPOSITE[d] in OPENS.get(grid[ny][nx], frozenset()):
                    connections.add(d)
                else:
                    walls.add(d)

            if len(walls) == 2:
                new_grid[y][x] = PIECE[frozenset(set(Direction) - walls)]
                made_changes = True
            elif len(connections) == 2:
                new_grid[y][x] = PIECE[frozenset(connections)]
                made_changes = True
    grid = new_grid

# for row in grid:
#     print("".join(row))

print_cost = 0

for y in range(len(grid)):
    for x in range(len(grid[y])):
        position_factor = 1 + 1 * y + 1000 * x

        print_cost += position_factor * BASE_COSTS[grid[y][x]]

print("Part 1:", print_cost)
