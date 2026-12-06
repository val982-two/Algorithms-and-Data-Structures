from heapq import *

inf = float('inf') 
n, e = map(int, input().split())
e -= 1
m = int(input())

graph = [[] for _ in range(n)]
for _ in range(m):
    data = list(map(int, input().split()))
    k = data[0]
    for i in range(1, 2 * k - 1, 2):
        u, t_start = data[i] - 1, data[i + 1]
        to, t_end = data[i + 2] - 1, data[i + 3]
        graph[u].append((to, t_start, t_end))

heap = []
times = [inf] * n
times[0] = 0
heappush(heap, (0, 0))

while heap:
    cur_time, cur_vert = heappop(heap)
    if cur_vert == e:
        break
    if cur_time > times[cur_vert]:
        continue

    for neighbour, t_start, t_end in graph[cur_vert]:
        if cur_time <= t_start and t_end < times[neighbour]:
            times[neighbour] = t_end
            heappush(heap, (t_end, neighbour))

if times[e] == inf:
    print(-1)
else:
    print(times[e])
