from heapq import *

inf = 10**6
n = int(input())
d, v = map(int, input().split())
d -= 1
v -= 1
r = int(input())

graph = [[] for _ in range(n)]
for _ in range(r):
    u, t_start, to, t_end = map(int, input().split())
    graph[u - 1].append((to - 1, t_start, t_end))

heap = []
times = [inf] * n
times[d] = 0
heappush(heap, (0, d))

while heap:
    cur_time, cur_vert = heappop(heap)
    if cur_vert == v:
        break
    if cur_time > times[cur_vert]:
        continue

    for neighbour, t_start, t_end in graph[cur_vert]:
        if cur_time <= t_start and t_end < times[neighbour]:
            times[neighbour] = t_end
            heappush(heap, (t_end, neighbour))

if times[v] == inf:
    print(-1)
else:
    print(times[v])
