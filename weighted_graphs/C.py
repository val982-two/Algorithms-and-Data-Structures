from heapq import *

inf = 10**6

n, s, f = map(int, input().split())

s -= 1
f -= 1

graph = {i: {} for i in range(n)}
for i in range(n):
    weights = list(map(int, input().split()))
    for ind, val in enumerate(weights):
        if val != -1:
            graph[i][ind] = val

heap = []
parent = {s: None}
dist = {node: inf for node in graph}
dist[s] = 0
heappush(heap, (0, s))

while heap:
    cur_dist, cur_vert = heappop(heap)
    if cur_vert == f:
        break
    if cur_dist > dist[cur_vert]:
        continue
    
    for neighbour, weight in graph[cur_vert].items():
        d = cur_dist + weight
        if d < dist[neighbour]:
            dist[neighbour] = d
            heappush(heap, (d, neighbour))
            parent[neighbour] = cur_vert

if dist[f] == inf:
    print(-1)
else:
    path = []
    while f is not None:
        path.append(f+1)
        f = parent[f]
    print(*path[::-1])