import sys
from collections import Counter
import math

lines = sys.stdin.readlines()
nums = [int(line) for line in lines]

counts = Counter(nums)
by_frequency = sorted(set(nums), key=lambda x: counts[x])

print(f"Part 1: {math.prod(by_frequency[-3:])}")
print(f"Part 2: {math.prod(by_frequency[:3])}")
