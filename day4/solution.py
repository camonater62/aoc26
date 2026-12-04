import sys
import math

lines = [line.strip() for line in sys.stdin.readlines()]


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


def len_of_repeated_window(barcode):
    window_size = 1
    while window_size <= len(barcode):
        if is_repeated(barcode, window_size):
            return window_size
        window_size += 1
    return 0


p1total = 0
for i, barcode in enumerate(lines):
    p1total += len_of_repeated_window(barcode)

print(f"Part 1: {p1total}")
print(f"Part 2: {len_of_repeated_window("".join(lines))}")
