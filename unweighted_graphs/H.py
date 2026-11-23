n = int(input())

adj =  [[0] * (n + 1)] + [[0] + list(map(int, input().split())) for _ in range(n)]
start, finish = list(map(int, input().split()))

queue = [start]
visited_set = set()
visited_set.add(start)
parent = dict()
parent[start] = None

while queue:
    curr = queue.pop(0)
    if curr != finish:
        for neighbor in range(1, n + 1):
            if adj[curr][neighbor] == 1 and neighbor not in visited_set:
                queue.append(neighbor)
                visited_set.add(neighbor)
                parent[neighbor] = curr
    else:
        break
if curr == finish:
    path = []
    while curr is not None:
        path.append(curr)
        curr = parent[curr]

    path.reverse()
    print(len(path) - 1)
    if len(path) > 1:
        print(*path)
else:
    print(-1)