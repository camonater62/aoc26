import sys


def parse(lines):
    prog = []
    for ln in lines:
        ln = ln.strip()
        if not ln:
            continue
        body, _, guard = ln.partition(" if ")
        cond = None
        if guard:
            _, op, y = guard.split()
            cond = (op, int(y))
        rhs = body.split("=", 1)[1].strip()
        if rhs.startswith("acc"):
            prog.append(("add", int(rhs.split("+", 1)[1]), cond))
        else:
            prog.append(("sub", int(rhs.rsplit("-", 1)[0]), cond))
    return prog


def run(prog, acc):
    for kind, X, cond in prog:
        if cond and not (acc < cond[1] if cond[0] == "<" else acc > cond[1]):
            continue
        acc = acc + X if kind == "add" else X - acc
    return acc


def split(iv, cond, keep):
    lo, hi = iv
    op, y = cond
    if op == "<":
        parts = [(lo, min(hi, y - 1)), (max(lo, y), hi)]
    else:
        parts = [(max(lo, y + 1), hi), (lo, min(hi, y))]
    lo, hi = parts[0] if keep else parts[1]
    return [(lo, hi)] if lo <= hi else []


def preimages(prog, target):
    ivs = [(target, target)]
    for kind, X, cond in reversed(prog):
        out = []
        for lo, hi in ivs:
            inv = (lo - X, hi - X) if kind == "add" else (X - hi, X - lo)
            out += split(inv, cond, True) if cond else [inv]
            if cond:
                out += split((lo, hi), cond, False)
        ivs = []
        for lo, hi in sorted(out):
            if ivs and lo <= ivs[-1][1] + 1:
                ivs[-1] = (ivs[-1][0], max(hi, ivs[-1][1]))
            else:
                ivs.append((lo, hi))
    return ivs


prog = parse(sys.stdin.read().splitlines())
print("Part 1", run(prog, 2026))
sols = preimages(prog, 2026)
print("Part 2", sum(hi - lo + 1 for lo, hi in sols))
