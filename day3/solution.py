import sys

lines = [line.strip() for line in sys.stdin.readlines()]
grid = [[c for c in line] for line in lines]

H = len(grid)
W = len(grid[0])


def find_squares_at(x: int, y: int) -> int:
    global grid, H, W

    ox = x + 1
    oy = y + 1

    count = 0

    while ox < W and oy < H:
        if grid[oy][ox] == grid[y][ox] == grid[oy][x] == "#":
            count += 1
        ox += 1
        oy += 1

    return count


def find_rotated_squares_at(x: int, y: int) -> int:
    global grid, H, W

    count = 0

    ox = x + 1
    oy = y + 1

    count = 0

    while ox < W and oy < H:
        offset = 0
        while x - offset >= 0 and offset < ox and ox - offset >= 0 and oy + offset < H:
            if (
                grid[y + offset][ox]
                == grid[oy][x - offset]
                == grid[oy + offset][ox - offset]
                == "#"
            ):
                count += 1
            offset += 1
        ox += 1
        oy += 1

    return count


part_1 = 0
part_2 = 0

for y in range(H):
    for x in range(W):
        if grid[y][x] == "#":
            part_1 += find_squares_at(x, y)
            part_2 += find_rotated_squares_at(x, y)

print(f"Part 1: {part_1}")
print(f"Part 2: {part_2}")
