import sys
from collections import deque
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

# --------------------------------------------------------------------------
# Part 1: deduce every cell whose shape is forced by "two walls" or
# "two connections".
# --------------------------------------------------------------------------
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

print_cost = 0

for y in range(len(grid)):
    for x in range(len(grid[y])):
        position_factor = 1 + 1 * y + 1000 * x

        print_cost += position_factor * BASE_COSTS[grid[y][x]]

print("Part 1:", print_cost)


H = len(grid)
W = len(grid[0])


def neighbours_of(y, x):
    out = []
    for d in Direction:
        ny, nx = y + STEP[d][0], x + STEP[d][1]
        if 0 <= ny < H and 0 <= nx < W:
            out.append((d, ny, nx))
    return out


def candidates(g, y, x):
    A = []
    R = []
    for d, ny, nx in neighbours_of(y, x):
        ch = g[ny][nx]
        if ch == ".":
            A.append(d)
        elif ch == "#":
            continue
        elif OPPOSITE[d] in OPENS[ch]:
            A.append(d)
            R.append(d)
    return A, R


def candidate_pieces(g, y, x):
    A, R = candidates(g, y, x)
    if len(A) < 2 or len(R) > 2:
        return []
    rest = [d for d in A if d not in R]
    if len(R) == 2:
        return [PIECE[frozenset(R)]]
    if len(R) == 1:
        return [PIECE[frozenset((R[0], d))] for d in rest]
    return [
        PIECE[frozenset((rest[i], rest[j]))]
        for i in range(len(rest))
        for j in range(i + 1, len(rest))
    ]


def deduce_connections(g, y, x, d_req, free_dirs):
    ny, nx = y + STEP[d_req][0], x + STEP[d_req][1]
    d_other = next(d for d in OPENS[g[ny][nx]] if d != OPPOSITE[d_req])
    seen = set()
    cy, cx = ny, nx
    while True:
        if (cy, cx) in seen:
            return False  # the trace closes a loop among placed cells
        seen.add((cy, cx))
        my, mx = cy + STEP[d_other][0], cx + STEP[d_other][1]
        if not (0 <= my < H and 0 <= mx < W) or g[my][mx] == "#":
            return False  # trace runs into a wall: inconsistent board
        m = g[my][mx]
        if m == ".":
            for fd in free_dirs:
                if (my, mx) == (y + STEP[fd][0], x + STEP[fd][1]):
                    other = next(d for d in free_dirs if d != fd)
                    return PIECE[frozenset((d_req, other))]
            return None
        if OPPOSITE[d_other] not in OPENS[m]:
            return False  # trace does not lead back: inconsistent board
        d_other = next(d for d in OPENS[m] if d != OPPOSITE[d_other])
        cy, cx = my, mx


def propagate(g, queue):
    while queue:
        y, x = queue.popleft()
        if g[y][x] != ".":
            continue
        A, R = candidates(g, y, x)
        if len(A) < 2 or len(R) > 2:
            return False
        piece = None
        if len(R) == 2 or len(A) == 2:
            piece = PIECE[frozenset(R if len(R) == 2 else A)]
        elif len(R) == 1 and len(A) == 3:
            piece = deduce_connections(g, y, x, R[0], [d for d in A if d not in R])
            if piece is False:
                return False
            if piece is None:
                continue
        if piece:
            g[y][x] = piece
            for d, ny, nx in neighbours_of(y, x):
                if g[ny][nx] == ".":
                    queue.append((ny, nx))
    return True


def premature_loop(g):
    parent = {}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    seen_edges = set()
    for y in range(H):
        for x in range(W):
            ch = g[y][x]
            if ch in ".#":
                continue
            parent.setdefault((y, x), (y, x))
            for d in OPENS[ch]:
                ny, nx = y + STEP[d][0], x + STEP[d][1]
                nch = g[ny][nx] if 0 <= ny < H and 0 <= nx < W else "#"
                if nch in ".#" or OPPOSITE[d] not in OPENS[nch]:
                    continue  # pending edge towards an empty tile
                edge = ((y, x), (ny, nx)) if (y, x) < (ny, nx) else ((ny, nx), (y, x))
                if edge in seen_edges:
                    continue
                seen_edges.add(edge)
                parent.setdefault((ny, nx), (ny, nx))
                ra, rb = find((y, x)), find((ny, nx))
                if ra == rb:
                    return True
                parent[ra] = rb
    return False


def single_loop(g):
    seen = set()
    components = 0
    for y in range(H):
        for x in range(W):
            ch = g[y][x]
            if ch in ".#":
                continue
            for d in OPENS[ch]:
                ny, nx = y + STEP[d][0], x + STEP[d][1]
                if not (0 <= ny < H and 0 <= nx < W):
                    return False
                if g[ny][nx] == "#" or OPPOSITE[d] not in OPENS[g[ny][nx]]:
                    return False
            if (y, x) in seen:
                continue
            components += 1
            if components > 1:
                return False
            stack = [(y, x)]
            seen.add((y, x))
            while stack:
                cy, cx = stack.pop()
                for d in OPENS[g[cy][cx]]:
                    ny, nx = cy + STEP[d][0], cx + STEP[d][1]
                    if (ny, nx) not in seen:
                        seen.add((ny, nx))
                        stack.append((ny, nx))
    return components == 1


def total_cost(g):
    return sum(
        (1 + y + 1000 * x) * BASE_COSTS[g[y][x]] for y in range(H) for x in range(W)
    )


def solve(g):
    if not propagate(
        g, deque((y, x) for y in range(H) for x in range(W) if g[y][x] == ".")
    ):
        raise SystemExit("Part 2: no solution exists")

    stack = [g]
    while stack:
        g = stack.pop()
        empties = [(y, x) for y in range(H) for x in range(W) if g[y][x] == "."]
        if not empties:
            if single_loop(g):
                return g
            continue
        if premature_loop(g):
            continue
        best, best_pieces = None, None
        for y, x in empties:
            pieces = candidate_pieces(g, y, x)
            if best_pieces is None or len(pieces) < len(best_pieces):
                best, best_pieces = (y, x), pieces
        for piece in best_pieces:
            new_grid = [row[:] for row in g]
            new_grid[best[0]][best[1]] = piece
            queue = deque(
                (ny, nx)
                for d, ny, nx in neighbours_of(*best)
                if new_grid[ny][nx] == "."
            )
            if propagate(new_grid, queue):
                stack.append(new_grid)
    raise SystemExit("Part 2: no solution exists")


solved = solve(deepcopy(grid))

print("Part 2:", total_cost(solved))
