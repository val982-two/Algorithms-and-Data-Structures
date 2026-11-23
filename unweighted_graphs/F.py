n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]

color = ['w'] * n
cycle = False

for start in range(n):
    if color[start] != 'w':
        continue

    stack = [(start, 0)]

    while stack:
        u, state = stack.pop()

        if state == 0:
            if color[u] != 'w':
                continue

            color[u] = 'g'
            stack.append((u, 1))

            for v in range(n):
                if matrix[u][v] == 1:
                    if color[v] == 'g':
                        cycle = True
                        break
                    elif color[v] == 'w':
                        stack.append((v, 0))    
        else:
            color[u] = 'b'

        if cycle:
            break

    if cycle:
        break

print(1 if cycle else 0)