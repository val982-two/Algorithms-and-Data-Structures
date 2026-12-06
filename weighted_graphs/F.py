inf = float('inf')

n, s, t = map(int, input().split())
s -= 1
t -= 1

dist = []
for i in range(n):
    row = list(map(int, input().split()))
    for j in range(n):
        if row[j] == -1:
            row[j] = inf
    dist.append(row)

for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

if dist[s][t] == inf:
    print(-1)
else:
    print(dist[s][t])
