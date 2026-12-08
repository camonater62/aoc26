import sys

lines = sys.stdin.readlines()

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1])
length = int(lines[2].split()[-1])

print(seed, start, length)

total_length = start + length

N = 0
state = seed
while len(state) < total_length:
    new_part = state[N : N + N + 1][::-1]
    state += new_part
    N += 1

print(state[start - 1 : start - 1 + length])
