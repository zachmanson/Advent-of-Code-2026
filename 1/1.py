from collections import Counter
import os

dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(dir, 'input.txt')

with open(file_path, 'r') as f:
    lines = [line.rstrip('\n') for line in f]

freq = Counter(lines)
ans = 1 
for key, val in freq.most_common(3):
    ans *= int(key)

print(ans) #part 1

ans_p2 = 1
for key, val in freq.most_common()[-3:]:
    ans_p2 *= int(key)

print(ans_p2)

# second idea: heap

import heapq
import math

most_common = []
least_common = []
for key, val in freq.items():
    heapq.heappush(most_common, (val, key))
    heapq.heappush(least_common, (-val, key))
    if len(most_common) > 3:
        heapq.heappop(most_common)
    if len(least_common) > 3:
        heapq.heappop(least_common)

print(math.prod(int(key) for val, key in most_common))
print(math.prod(int(key) for val, key in least_common))
