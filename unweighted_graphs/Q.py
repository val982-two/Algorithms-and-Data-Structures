from collections import deque

def neighbors(cords, maze):
    x, y = cords
    res = []
    rows, cols = len(maze), len(maze[0])
    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for dx, dy in moves:
        cx, cy = x, y
        while 0 <= cx + dx < rows and 0 <= cy + dy < cols and maze[cx + dx][cy + dy] != 1:
            cx += dx
            cy += dy
            if maze[cx][cy] == 2:
                break
        
        if (cx, cy) != (x, y):
            res.append((cx, cy))
            
    return res

n, m = map(int, input().split())
maze = [[int(x) for x in input().split()] for _ in range(n)]

start = (0, 0)
parent = {start: None}
queue = deque([start])
goal = None

while queue:
    curr = queue.popleft()
    x, y = curr
    
    if maze[x][y] == 2:
        goal = curr
        break
        
    for neighbor in neighbors(curr, maze):
        if neighbor not in parent:
            parent[neighbor] = curr
            queue.append(neighbor)

naklon = 0
curr = goal
while parent[curr] is not None:
    naklon += 1
    curr = parent[curr]

print(naklon)