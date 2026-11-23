from collections import deque

n, m = map(int, input().split())

graph = {i: [] for i in range(1, n + 1)}
for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

table = {}
possible = True

for guest in range(1, n + 1):
    if guest not in table:
        table[guest] = 1
        queue = deque([guest])
        
        while queue and possible:
            curr = queue.popleft()
            for neighbor in graph[curr]:
                if neighbor not in table:
                    # cажаем врага за противоположный стол
                    table[neighbor] = 3 - table[curr]
                    queue.append(neighbor)
                elif table[neighbor] == table[curr]:
                    possible = False
                    break

if not possible:
    print('NO')
else:
    print('YES')
    first_table = [guest for guest in range(1, n + 1) if table[guest] == 1]
    print(*first_table)
