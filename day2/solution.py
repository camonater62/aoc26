import sys
from collections import Counter

program = sys.stdin.read().strip()

waypoints = "roygbv"

pos = 0
for i, c in enumerate(program):
    pos += 1
    while waypoints[pos % len(waypoints)] != program[i]:
        pos += 1

print(f"Part 1: {pos}")

options = Counter(program)

pos = 0
while True:
    current_idx = pos % len(waypoints)

    waypoints_by_cost = (
        waypoints[current_idx + 1 :] + waypoints[:current_idx] + waypoints[current_idx]
    )
    available = [x for x in waypoints_by_cost if options[x] > 0]
    if len(available) == 0:
        break

    max_cost = available[-1]
    options[max_cost] -= 1

    pos += waypoints_by_cost.find(max_cost) + 1

print(f"Part 2: {pos}")
