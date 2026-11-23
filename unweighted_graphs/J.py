n, m = map(int, input().split())

edges = []
for _ in range(m):
    u, v = map(int, input().split())
    edges.append((u, v))

perm = list(map(int, input().split()))

pos = [0] * (n + 1)
for i in range(n):
    v = perm[i]
    pos[v] = i

topological = True
for u, v in edges:
    if pos[u] > pos[v]:
        topological = False
        break

if topological:
    print('YES')
else:
    print('NO')
