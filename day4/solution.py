import sys
import math

lines = [line.strip() for line in sys.stdin.readlines()]

allowed_chars = "roygbv"


def code_solves_barcode(barcode: str, code: str):
    for i, c in enumerate(barcode):
        if c != "?" and code[i % len(code)] != c:
            return False
    return True


def min_code_for_barcode(barcode: str):
    Q = []

    for c in allowed_chars:
        if barcode[0] == "?" or barcode[0] == c:
            Q.append(
                [
                    c,
                ]
            )

    while len(Q) > 0:
        code = Q.pop(0)

        if code_solves_barcode(barcode, code):
            return len(code)

        for c in allowed_chars:
            if barcode[len(code)] == "?" or barcode[len(code)] == c:
                Q.append(
                    code
                    + [
                        c,
                    ]
                )

    return 0


def is_repeated(barcode, window_size):
    for i in range(window_size):
        chars = set()
        for j in range(math.ceil(len(barcode) / window_size)):
            index = window_size * j + i
            if index >= len(barcode):
                break
            if barcode[index] != "?":
                chars.add(barcode[index])
            if len(chars) > 1:
                return False
    return True


def min_code_for_barcode_smarter(barcode):
    window_size = 1
    while window_size < len(barcode):
        if is_repeated(barcode, window_size):
            return window_size
        window_size += 1
    return 0


p1total = 0
for i, barcode in enumerate(lines):
    p1total += min_code_for_barcode(barcode)

print(f"Part 1: {p1total}")
print(f"Part 2: {min_code_for_barcode_smarter("".join(lines))}")
