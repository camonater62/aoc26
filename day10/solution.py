import sys
import heapq
from collections import deque

DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def solve_region(rows):
    H, W = len(rows), len(rows[0])
    idx = {}
    for y in range(H):
        for x in range(W):
            if rows[y][x] != "#":
                idx[(x, y)] = len(idx)

    n = len(idx)
    nxt = [[-1] * 4 for _ in range(n)]
    for (x, y), c in idx.items():
        for d, (dx, dy) in enumerate(DIRS):
            t = idx.get((x + dx, y + dy))
            if t is not None:
                nxt[c][d] = t

    comp = [-1] * n
    groups = []
    for c in range(n):
        if comp[c] != -1:
            continue
        cid = len(groups)
        stack = [c]
        comp[c] = cid
        cells = []
        while stack:
            u = stack.pop()
            cells.append(u)
            for v in nxt[u]:
                if v != -1 and comp[v] == -1:
                    comp[v] = cid
                    stack.append(v)
        groups.append(cells)

    robots = [idx[(x, y)] for y in range(H) for x in range(W) if rows[y][x] == "@"]
    shelters = set(idx[(x, y)] for y in range(H) for x in range(W) if rows[y][x] == "S")

    dist = [-1] * n
    q = deque()
    for s in shelters:
        dist[s] = 0
        q.append(s)
    rev = [[] for _ in range(n)]
    for c in range(n):
        for d in range(4):
            t = nxt[c][d]
            if t != -1:
                rev[t].append(c)
    while q:
        p = q.popleft()
        for c in rev[p]:
            if dist[c] == -1:
                dist[c] = dist[p] + 1
                q.append(c)

    robots.sort(key=lambda c: (comp[c], c))

    def canon(state):
        if len(robots) == len(set(comp[c] for c in robots)):
            return state
        out = list(state)
        i = 0
        while i < len(out):
            j = i
            while j < len(out) and comp[out[j]] == comp[out[i]]:
                j += 1
            out[i:j] = sorted(out[i:j])
            i = j
        return tuple(out)

    start = canon(tuple(robots))
    goal_mask = [c in shelters for c in range(n)]
    if all(goal_mask[c] for c in start):
        return 0
    for c, r in zip(start, robots):
        assert dist[c] != -1, "shelter unreachable"

    h0 = max(dist[c] for c in start)

    def step(state, d):
        target = [nxt[c][d] for c in state]
        at = {c: i for i, c in enumerate(state)}
        can = [t != -1 for t in target]
        changed = True
        while changed:
            changed = False
            for i in range(len(state)):
                if can[i]:
                    j = at.get(target[i])
                    if j is not None and not can[j]:
                        can[i] = False
                        changed = True
        return canon(
            tuple(target[i] if can[i] else state[i] for i in range(len(state)))
        )

    seen = {start: 0}
    heap = [(h0, 0, start)]
    while heap:
        f, g, state = heapq.heappop(heap)
        if seen.get(state, -1) != g:
            continue
        if all(goal_mask[c] for c in state):
            return g
        for d in range(4):
            ns = step(state, d)
            ng = g + 1
            if seen.get(ns, 1 << 30) > ng:
                seen[ns] = ng
                heapq.heappush(heap, (ng + max(dist[c] for c in ns), ng, ns))
    return -1


def main():
    regions = sys.stdin.read().split("\n\n")
    product = 1
    for region in regions:
        rows = region.splitlines()
        if not rows:
            continue
        product *= solve_region(rows)
    print(product)


if __name__ == "__main__":
    main()
