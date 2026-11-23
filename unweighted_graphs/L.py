n, m = map(int, input().split())

graph = {i: [] for i in range(1, n + 1)}

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

start = 1
visited_set = {start}
queue = [start]
tree_edges = []

while queue:
    curr = queue.pop(0)
    
    for neighbor in graph[curr]:
        if neighbor not in visited_set:
            visited_set.add(neighbor)
            queue.append(neighbor)
            tree_edges.append((curr, neighbor))

for u, v in tree_edges:
    print(u, v)