n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

start = (x1, y1)
finish = (x2, y2)

# Все 8 возможных ходов коня
moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]

queue = [start]
visited_set = set()
visited_set.add(start)
parent = dict()
parent[start] = None

while queue:
    curr = queue.pop(0)
    if curr != finish:
        x, y = curr
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            neighbor = (nx, ny)
            if 1 <= nx <= n and 1 <= ny <= n and neighbor not in visited_set:
                queue.append(neighbor)
                visited_set.add(neighbor)
                parent[neighbor] = curr
    else:
        break

path = []
while curr is not None:
    path.append(curr)
    curr = parent[curr]

path.reverse()
print(len(path) - 1)
for x, y in path:
    print(x, y)
