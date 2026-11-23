from collections import deque

def neighbors(cords, grid):
    x, y = cords
    res = []
    rows, cols = len(grid), len(grid[0])
    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for dx, dy in moves:
        cx, cy = dx + x, dy + y
        if 0 <= cx < rows and 0 <= cy < cols and grid[cx][cy] == '#':
            res.append((cx, cy))
    return res

m, n = map(int, input().split())
grid = [list(input()) for _ in range(m)]

visited_set = set()
pieces = 0

for r in range(m):
    for c in range(n):
        if grid[r][c] == '#' and (r, c) not in visited_set:
            pieces += 1
            start = (r, c)
            visited_set.add(start)
            queue = deque([start])
            
            while queue:
                curr = queue.popleft()
                for neighbor in neighbors(curr, grid):
                    if neighbor not in visited_set:
                        visited_set.add(neighbor)
                        queue.append(neighbor)

print(pieces)