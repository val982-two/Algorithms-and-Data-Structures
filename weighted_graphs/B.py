import sys
from heapq import *

input = sys.stdin.readline

inf = 2009000999
num = int(input())

for _ in range(num):
    n, m = map(int, input().split())

    graph = [[] for _ in range(n)]
    for _ in range(m):
        u, v, val = map(int, input().split())
        graph[u].append((v, val))
        graph[v].append((u, val))

    s = int(input())

    heap = []
    dist = [inf] * n
    dist[s] = 0
    heappush(heap, (0, s))

    while heap:
        cur_dist, cur_vert = heappop(heap)
        if cur_dist > dist[cur_vert]:
            continue

        for neighbour, weight in graph[cur_vert]:
            d = cur_dist + weight
            if d < dist[neighbour]:
                dist[neighbour] = d
                heappush(heap, (d, neighbour))

    print(*dist)