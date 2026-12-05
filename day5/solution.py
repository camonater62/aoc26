import sys
from collections import deque


def Operation(raw_text: str):
    def literal(val, A):
        next_val = val * 10 + A
        if next_val <= 9999:
            val = next_val
        return val

    def multiply(val, A):
        next_val = val * A
        if next_val <= 9999:
            val = next_val
        return val

    def divide(val, A):
        return val // A

    def replace(val, A, B):
        next_val = int(str(val).replace(A, B))
        if next_val <= 9999:
            val = next_val
        return val

    def octal(val):
        next_val = int(f"{val:o}")
        if next_val <= 9999:
            val = next_val
        return val

    def backspace(val):
        return val // 10

    unwrapped = raw_text[1:-1]
    match unwrapped[0]:
        case "*":
            A = int(unwrapped[1:])
            return lambda v: multiply(v, A)
        case "/":
            A = int(unwrapped[1:])
            return lambda v: divide(v, A)
        case "o":
            return lambda v: octal(v)
        case "b":
            return lambda v: backspace(v)
        case _:
            if "->" in unwrapped:
                A, B = [x for x in unwrapped.split("->")]
                return lambda v: replace(v, A, B)
            else:
                A = int(unwrapped)
                return lambda v: literal(v, A)


all_codes = sys.stdin.read().split()
all_operations = [Operation(x) for x in all_codes]


Q = deque([0])
visited = {0: 0}  # val: depth


while len(Q) > 0:
    val = Q.popleft()
    for op in all_operations:
        next_val = op(val)
        if next_val not in visited:
            visited[next_val] = visited[val] + 1
            Q.append(next_val)

print(f"Part 1: {sum(k for k, v in visited.items() if v <= 3)}")
print(f"Part 2: {sum(visited.keys())}")
