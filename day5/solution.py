import sys
from enum import Enum


class OperationKind(Enum):
    LITERAL = 0
    MULTIPLY = 1
    DIVIDE = 2
    REPLACE = 3
    OCTAL = 4
    BACKSPACE = 5


class Operation:
    def __init__(self, raw_text: str):
        self.A = 0
        self.B = 0
        unwrapped = raw_text[1:-1]
        if "*" in unwrapped:
            self.kind = OperationKind.MULTIPLY
            self.A = int(unwrapped[1:])
        elif "/" in unwrapped:
            self.kind = OperationKind.DIVIDE
            self.A = int(unwrapped[1:])
        elif "->" in unwrapped:
            self.kind = OperationKind.REPLACE
            self.A, self.B = [int(x) for x in unwrapped.split("->")]
        elif "oct" in unwrapped:
            self.kind = OperationKind.OCTAL
        elif "bksp" in unwrapped:
            self.kind = OperationKind.BACKSPACE
        else:
            self.kind = OperationKind.LITERAL
            self.A = int(unwrapped)

    def __repr__(self):
        return f"{self.kind}: {self.A}, {self.B}"


def calculate(ops: list[Operation], val=0) -> int:
    for op in ops:
        match op.kind:
            case OperationKind.LITERAL:
                str_rep = f"{val}{op.A}"
                if len(str_rep) <= 4:
                    val = int(str_rep)
            case OperationKind.MULTIPLY:
                next_val = val * op.A
                if len(str(next_val)) <= 4:
                    val = next_val
            case OperationKind.DIVIDE:
                val //= op.A
            case OperationKind.REPLACE:
                str_rep = str(val).replace(str(op.A), str(op.B))
                if len(str_rep) <= 4:
                    val = int(str_rep)
            case OperationKind.OCTAL:
                octal_rep = f"{val:o}"
                if len(octal_rep) <= 4:
                    val = int(octal_rep)
            case OperationKind.BACKSPACE:
                val = int(str(val)[:-1]) if val > 9 else 0
    return val


all_codes = sys.stdin.readline().split()
all_operations = [Operation(x) for x in all_codes]

Q = [
    [
        op,
    ]
    for op in all_operations
    if op.kind in (OperationKind.LITERAL, OperationKind.REPLACE)
]


visited_nums = set()
in_three = set()


while len(Q) > 0:
    operations = Q.pop(0)
    val = calculate(operations)

    if val not in visited_nums:
        if len(operations) <= 3:
            in_three.add(val)

        visited_nums.add(val)

        for op in all_operations:
            Q.append(
                operations
                + [
                    op,
                ]
            )


p2total = 0
for i in range(10000):
    if i in visited_nums:
        p2total += i

print(f"Part 1: {sum(in_three)}")
print(f"Part 2: {p2total}")
