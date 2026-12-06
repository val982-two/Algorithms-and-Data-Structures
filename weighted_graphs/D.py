from heapq import *

inf = 10**6

n = int(input()) - 1
price = list(map(int, input().split()))
m = int(input())

graph = [[] for _ in range(n + 1)]
for i in range(m):
    u, v = map(int, input().split())
    graph[u - 1].append((v - 1, price[u - 1]))
    graph[v - 1].append((u - 1, price[v - 1]))

heap = []
dist = [inf for _ in range(n + 1)]
dist[0] = 0
heappush(heap, (0, 0))

while heap:
    cur_dist, cur_vert = heappop(heap)
    if cur_vert == n:
        break
    if cur_dist > dist[cur_vert]:
        continue

    for neighbour, weight in graph[cur_vert]:
        d = cur_dist + weight
        if d < dist[neighbour]:
            dist[neighbour] = d
            heappush(heap, (d, neighbour))

if dist[n] == inf:
    print(-1)
else:
    print(dist[n])
