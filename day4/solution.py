import sys

barcodes = [line.strip() for line in sys.stdin.readlines()]


def has_period(barcode: str, w: int) -> bool:
    for i in range(w):
        if len({c for c in barcode[i::w] if c != "?"}) > 1:
            return False
    return True


def min_code_length(barcode: str) -> int:
    for w in range(1, len(barcode) + 1):
        if has_period(barcode, w):
            return w
    raise AssertionError("unreachable")


print(f"Part 1: {sum(min_code_length(b) for b in barcodes)}")
print(f"Part 2: {min_code_length("".join(barcodes))}")
