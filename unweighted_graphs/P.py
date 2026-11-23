def neighbors(cords, maze):
    x, y = cords
    res = []
    rows, cols = len(maze), len(maze[0])
    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for dx, dy in moves:
        cx, cy = dx + x, dy + y
        if 0 <= cx < rows and 0 <= cy < cols and maze[cx][cy] != -1:
            res.append((cx, cy))
    return res


n, m = list(map(int, input().split()))
maze = [[int(col) for col in input().split()] for _ in range(n)]

start = (0, 0)
end = (n-1, m-1)
parent = {start: None}

queue = [start]
count = 0

while queue:
    curr = queue.pop(0)
    count += 1
    if curr != end:
        for neighbor in neighbors(curr, maze):
            if neighbor not in parent:
                parent[neighbor] = curr
                queue.append(neighbor)
    else:
        break

if end not in parent:
    print(-1)
else:
    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    
    path.reverse()
    
    print(len(path) - 1)
    