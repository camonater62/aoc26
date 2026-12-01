import sys
from collections import Counter
from functools import reduce

lines = sys.stdin.readlines()
nums = [int(line) for line in lines]

counts = Counter(nums)
by_frequency = sorted(set(nums), key=lambda x: counts[x])

print(f"Part 1: {reduce(lambda acc, x: acc*x, by_frequency[-3:], 1)}")
print(f"Part 2: {reduce(lambda acc, x: acc*x, by_frequency[:3], 1)}")
