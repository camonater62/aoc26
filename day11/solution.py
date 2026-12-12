import sys

lines = sys.stdin.read().splitlines()

acc = 2026

for line in lines:
    if "if" in line:
        exec(line + " else acc")
    else:
        exec(line)

print("Part 1", acc)
