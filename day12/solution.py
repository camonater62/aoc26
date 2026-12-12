import heapq
import sys
from collections import deque

INF = float("inf")

DIRS = ("N", "S", "W", "E")
STEP = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}
OPPOSITE = {"N": "S", "S": "N", "W": "E", "E": "W"}

START_ROOM = "T"
EXPANSIONS = 8


def parse(raw):
    rooms = {}
    for block in raw.strip().split("\n\n\n"):
        head, rec, mun = block.strip().split("\n\n")
        rooms[head[-3:-2]] = (rec.splitlines(), mun.splitlines())
    return rooms


def door_cells(mun) -> dict[str, tuple[int, int]]:
    n = len(mun)

    doors = dict()

    for j, ch in enumerate(mun[0]):
        if ch == ".":
            doors["N"] = (0, j)
            break

    for j, ch in enumerate(mun[-1]):
        if ch == ".":
            doors["S"] = (n - 1, j)
            break

    for i, r in enumerate(mun):
        if r[0] == ".":
            doors["W"] = (i, 0)
            break

    for i, r in enumerate(mun):
        if r[-1] == ".":
            doors["E"] = (i, n - 1)

    return doors


def intra_matrix(mun):
    n = len(mun)
    doors = door_cells(mun)
    mat = {}
    for a in DIRS:
        start = doors[a]
        dist = {start: 0}
        q = deque([start])
        while q:
            i, j = q.popleft()
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                u, v = i + di, j + dj
                if (
                    0 <= u < n
                    and 0 <= v < n
                    and mun[u][v] == "."
                    and (u, v) not in dist
                ):
                    dist[(u, v)] = dist[(i, j)] + 1
                    q.append((u, v))
        for b in DIRS:
            mat[(a, b)] = dist.get(doors[b], INF)
    return mat


def compose(rooms, depth):
    cur = {name: intra_matrix(mun) for name, (_, mun) in rooms.items()}
    series = []
    for _ in range(depth):
        nxt = {}
        for name, (rec, _) in rooms.items():
            n = len(rec)
            mid = (n - 1) // 2
            entry = {
                "N": (0, mid),
                "S": (n - 1, mid),
                "W": (mid, 0),
                "E": (mid, n - 1),
            }
            mat = {}
            for a in DIRS:
                src = entry[a] + (a,)
                dist = {src: 0}
                pq = [(0, *src)]
                while pq:
                    d, i, j, t = heapq.heappop(pq)
                    if dist[(i, j, t)] >= d:
                        kid = rec[i][j]
                        kidmat = cur[kid]
                        for b in DIRS:
                            w = kidmat[(t, b)]
                            if w < INF and d + w < dist.get((i, j, b), INF):
                                dist[(i, j, b)] = d + w
                                heapq.heappush(pq, (d + w, i, j, b))
                        di, dj = STEP[t]
                        u, v = i + di, j + dj
                        if 0 <= u < n and 0 <= v < n:
                            key = (u, v, OPPOSITE[t])
                            if d + 1 < dist.get(key, INF):
                                dist[key] = d + 1
                                heapq.heappush(pq, (d + 1, *key))
                for b in DIRS:
                    mat[(a, b)] = dist.get(entry[b] + (b,), INF)
            nxt[name] = mat
        cur = nxt
        series.append(cur)
    return series


rooms = parse(sys.stdin.read())
series = compose(rooms, EXPANSIONS + 1)
answer = series[-1][START_ROOM][("W", "E")]

print(answer)
