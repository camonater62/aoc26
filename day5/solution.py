import sys
from collections import deque


def make_operator(raw_text: str):
    unwrapped = raw_text[1:-1]

    if "->" in unwrapped:
        A, B = unwrapped.split("->")
        op = lambda v: int(str(v).replace(A, B))
    else:
        match unwrapped[0]:
            case "*":
                A = int(unwrapped[1:])
                op = lambda v: v * A
            case "/":
                A = int(unwrapped[1:])
                op = lambda v: v // A
            case "o":
                op = lambda v: int(f"{v:o}")
            case "b":
                op = lambda v: v // 10
            case _:
                A = int(unwrapped)
                op = lambda v: v * 10 + A

    def clamped_op(v):
        next_val = op(v)
        return next_val if next_val <= 9999 else v

    return clamped_op


operators = [make_operator(op) for op in sys.stdin.read().split()]


Q = deque([0])
visited = {0: 0}


while len(Q) > 0:
    val = Q.popleft()
    for op in operators:
        next_val = op(val)
        if next_val not in visited:
            visited[next_val] = visited[val] + 1
            Q.append(next_val)

print(f"Part 1: {sum(k for k, v in visited.items() if v <= 3)}")
print(f"Part 2: {sum(visited.keys())}")
