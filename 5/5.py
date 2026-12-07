import os
from collections import deque
import re

dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(dir, 'input.txt')

with open(file_path, 'r') as f:
    text = [line.rstrip('\n') for line in f][0]
    buttons = re.findall(r'\[([^\]]+)\]', text)


def get_neighbors(screen: int, buttons: list[str]):
    digits = str(screen)
    neighbors = set()

    for button in buttons:
        if button.startswith('*'):
            neighbors.add(screen * int(button[1:]))
        elif button.startswith('/'):
            neighbors.add(screen // int(button[1:]))
        elif '->' in button:
            before, after = button.split('->')
            neighbors.add(int(digits.replace(before, after)))
        elif button == 'oct':
            neighbors.add(int(oct(screen)[2:]))
        elif button == 'bksp':
            if len(digits) > 1:
                neighbors.add(int(digits[:-1]))
            else:
                neighbors.add(0)
        else:
            neighbors.add(int(button) if screen == 0 else int(digits + button))

    return {n for n in neighbors if len(str(n)) <= 4}


#part 1
q = deque([(0, 0)])
visited = {0}

while q:
    screen, buttons_pressed = q.popleft()

    if buttons_pressed == 3:
        continue
    for n in get_neighbors(screen, buttons):
        if n not in visited:
            visited.add(n)
            q.append((n, buttons_pressed + 1))


print(sum(visited))

#part 2
q = deque([(0, 0)])
visited = {0}

while q:
    screen, buttons_pressed = q.popleft()

    for n in get_neighbors(screen, buttons):
        if n not in visited:
            visited.add(n)
            q.append((n, buttons_pressed + 1))


print(sum(visited))