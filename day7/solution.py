import sys
import z3

lines = sys.stdin.readlines()

solver = z3.Solver()
point = {}


def at(name):
    if name not in point:
        point[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
    return point[name]


for line in lines:
    parts = line.split()
    x, y = at(parts[0])
    if "between" in parts:
        a, b = at(parts[-3]), at(parts[-1])
        solver.add(2 * x == a[0] + b[0], 2 * y == a[1] + b[1])
    elif "at" in parts:
        px, py = (int(v) for v in parts[-1].split(","))
        solver.add(x == px, y == py)
    else:
        dx, dy = (int(v) for v in parts[2].split(","))
        a, b = at(parts[-1])
        solver.add(x - a == dx, y - b == dy)

assert solver.check() == z3.sat
model = solver.model()


def get_pos(name):
    if name not in point:
        return "N/A"
    x, y = point[name]
    x = model.evaluate(x, model_completion=True)
    y = model.evaluate(y, model_completion=True)
    return f"{x},{y}"


print("Part 1:", get_pos("SHOVEL"))
print("Part 2:", get_pos("X"))
