import os

dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(dir, 'input.txt')

with open(file_path, 'r') as f:
    grid = [line.rstrip('\n') for line in f]


num_rows = len(grid)
num_cols = len(grid[0])

def is_in_bounds(r: int, c: int) -> bool:
    return 0 <= r < num_rows and 0 <= c < num_cols

squares = 0
for r in range(num_rows):
    for c in range(num_cols):
        if grid[r][c] == '#': #candidate top left of a square
            opp_r = r + 1 
            opp_c = c + 1
            offset = 1 
            while is_in_bounds(opp_r, opp_c):
                if grid[opp_r][opp_c] == '#':
                    if grid[opp_r][opp_c - offset] == '#' and grid[opp_r - offset][opp_c] == '#':
                        squares += 1 

                opp_r += 1 
                opp_c += 1 
                offset += 1 


print(squares)

#part 2

squares = 0
for r in range(num_rows):
    for c in range(num_cols):
        if grid[r][c] == '#': 
            for dr in range(0, num_rows):
                for dc in range(1, num_cols):
                    r2 = r + dr
                    c2 = c + dc

                    if not is_in_bounds(r2, c2):
                        break
                    if grid[r2][c2] != '#':
                        continue

                    r3 = r2 + dc
                    c3 = c2 - dr

                    r4 = r + dc
                    c4 = c - dr

                    if is_in_bounds(r3, c3) and is_in_bounds(r4, c4) and grid[r3][c3] == '#' and grid[r4][c4] == '#':
                        squares += 1 

print(squares)