import sys
from functools import cache
from copy import deepcopy
from collections import defaultdict

lines = sys.stdin.readlines()


class LocationConstraints:
    pos: None | tuple[int, int]
    offsets: dict[str, tuple[int, int]]
    betweens: list[tuple[str, str]]

    def __init__(self):
        self.pos = None
        self.offsets = dict()
        self.betweens = []

    def __repr__(self):
        return f"{self.pos} | {self.offsets} | {self.betweens}"


constraints = {}

for line in lines:
    id, *rest = line.split()

    if id not in constraints:
        constraints[id] = LocationConstraints()

    if "between" in rest:
        point_a = rest[-3]
        point_b = rest[-1]
        constraints[id].betweens.append((point_a, point_b))
        if point_a not in constraints:
            constraints[point_a] = LocationConstraints()
        if point_b not in constraints:
            constraints[point_b] = LocationConstraints()
    elif "at" in rest:
        assert constraints[id].pos == None
        x, y = map(int, rest[-1].split(","))
        if id not in constraints:
            constraints[id] = LocationConstraints()
        constraints[id].pos = (x, y)
    else:
        offset_x, offset_y = map(int, rest[-3].split(","))
        offset_from = rest[-1]
        if offset_from not in constraints:
            constraints[offset_from] = LocationConstraints()
        constraints[id].offsets[offset_from] = (offset_x, offset_y)
        constraints[offset_from].offsets[id] = (-offset_x, -offset_y)


while any(c.pos == None for c in constraints.values()):
    if "X" in constraints:
        if constraints["X"].pos != None:
            break
    else:
        if constraints["SHOVEL"].pos != None:
            break

    next_constraints = deepcopy(constraints)
    for k, v in constraints.items():
        print(k, v)
        if v.pos != None:
            for o_id, offset in v.offsets.items():
                if constraints[o_id].pos == None:
                    next_constraints[o_id].pos = (
                        v.pos[0] - offset[0],
                        v.pos[1] - offset[1],
                    )
            for b_a, b_b in v.betweens:
                if constraints[b_a].pos == None and constraints[b_b].pos != None:
                    diff = (
                        constraints[b_b].pos[0] - v.pos[0],
                        constraints[b_b].pos[1] - v.pos[1],
                    )
                    next_constraints[b_a].pos = (
                        v.pos[0] - diff[0],
                        v.pos[1] - diff[1],
                    )
                elif constraints[b_a].pos != None and constraints[b_b].pos == None:
                    diff = (
                        v.pos[0] - constraints[b_a].pos[0],
                        v.pos[1] - constraints[b_a].pos[1],
                    )
                    next_constraints[b_b].pos = (
                        v.pos[0] + diff[0],
                        v.pos[1] + diff[1],
                    )
        else:
            for o_id, offset in v.offsets.items():
                if constraints[o_id].pos != None:
                    next_constraints[k].pos = (
                        constraints[o_id].pos[0] + offset[0],
                        constraints[o_id].pos[1] + offset[1],
                    )
            for p_a, p_b in v.betweens:
                if constraints[p_a].pos != None and constraints[p_b].pos != None:
                    next_constraints[k].pos = (
                        (constraints[p_a].pos[0] + constraints[p_b].pos[0]) // 2,
                        (constraints[p_a].pos[1] + constraints[p_b].pos[1]) // 2,
                    )
    constraints = next_constraints


print("Part 1:", constraints["SHOVEL"].pos)
# print("Part 2:", constraints["X"].pos)
