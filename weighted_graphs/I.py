inf = float('inf')

n, m = map(int, input().split())
dist = [[inf] * n for _ in range(n)]

for i in range(n):
    dist[i][i] = 0

for _ in range(m):
    u, v, w = map(int, input().split())
    u -= 1
    v -= 1
    dist[u][v] = min(dist[u][v], w)
    dist[v][u] = min(dist[v][u], w)

for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

best_max = inf
best_building = 0

for i in range(n):
    cur_max = max(dist[i])
    if cur_max < best_max:
        best_max = cur_max
        best_building = i

print(best_building + 1)

