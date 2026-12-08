import sys
import math

lines = sys.stdin.readlines()

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])
offset = 100000000000000


def char_at(i):
    if i < len(seed):
        return seed[i]
    dist_from_seed = i - len(seed)
    # D >= n * (n+1) // 2
    #   -> 0 = n^2 + n - 2*D
    #   -> n = (-1+sqrt(1+8*D))/2
    block = (math.isqrt(8 * dist_from_seed + 1) - 1) // 2
    block_pos = dist_from_seed - block * (block + 1) // 2
    return char_at(2 * block - block_pos)


def string_at(n, length):
    return "".join(char_at(i) for i in range(n - 1, n - 1 + length))


print("Part 1:", string_at(start, length))
print("Part 2:", string_at(start + offset, length))
