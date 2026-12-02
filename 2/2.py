from collections import Counter
import os

dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(dir, 'input.txt')

with open(file_path, 'r') as f:
    instructions = [line.rstrip('\n') for line in f][0]

waypoints = "roygbv"

curr = 0 

for i in instructions:
    dist = (waypoints.index(i) - curr) % 6
    if dist == 0:
        dist = 6
        
    curr += dist 

print(curr)

# part 2

instruction_count = Counter(instructions)

curr = 0
while any(val > 0 for val in instruction_count.values()):
     for next_waypoint in range(6):
         next_waypoint_idx = (curr - next_waypoint) % 6
         if instruction_count[waypoints[next_waypoint_idx]] > 0:
            dist = (next_waypoint_idx - curr) % 6
            if dist == 0:
                dist = 6
            curr += dist
            instruction_count[waypoints[next_waypoint_idx]] -= 1  
            break


print(curr)