import sys
from enum import Enum
from functools import cache

lines = sys.stdin.readlines()


class LocationKind(Enum):
    ABSOLUTE = 1
    OFFSET = 2
    MIDPOINT = 3


class Location:
    def __init__(self, raw: str):
        self.id, *rest = raw.split()

        self.x = 0
        self.y = 0

        self.offset_x = 0
        self.offset_y = 0
        self.offset_from = "A"

        self.point_a = ""
        self.point_b = ""

        if "between" in rest:
            self.point_a = rest[-3]
            self.point_b = rest[-1]
            self.kind = LocationKind.MIDPOINT
        elif "at" in rest:
            self.x, self.y = map(int, rest[-1].split(","))
            self.kind = LocationKind.ABSOLUTE
        else:
            self.offset_x, self.offset_y = map(int, rest[-3].split(","))
            self.offset_from = rest[-1]
            self.kind = LocationKind.OFFSET

    def __repr__(self):
        return f"{{{self.id}({self.kind}): {self.x},{self.y} | {self.offset_x},{self.offset_y} | {self.point_a}-{self.point_b}}}"


locs = [Location(line) for line in lines]

# for l in locs:
#     print(l)


@cache
def where_is(id, trace=False) -> tuple[int, int]:
    for l in locs:
        if l.id == id:
            if trace:
                print(l)
            match l.kind:
                case LocationKind.ABSOLUTE:
                    return (l.x, l.y)
                case LocationKind.OFFSET:
                    base = where_is(l.offset_from)
                    return (base[0] + l.offset_x, base[1] + l.offset_y)
                case LocationKind.MIDPOINT:
                    point_a = where_is(l.point_a)
                    point_b = where_is(l.point_b)

                    return (
                        (point_a[0] + point_b[0]) // 2,
                        (point_a[1] + point_b[1]) // 2,
                    )
    assert False, f"Could not find {id}"


print("Part 1:", where_is("SHOVEL"))
# print("Part 2:", where_is("X", True))
