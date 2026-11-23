# from collections import defaultdict


# d = defaultdict(set)
# d[0].add(0)

# n, s = list(map(int, input().split()))

# for i in range(1, n+1):
#     row = list(map(int, input().split()))
#     for j in range(n):
#         if row[j] == 1:
#             d[i].add(j+1)

# visited_set = set()

n, s = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]
start = s - 1

visited = {start}
stack = [start]

while stack:
    v = stack.pop()
    for neighbor in range(n):
        if matrix[v][neighbor] == 1 and neighbor not in visited:
            visited.add(neighbor)
            stack.append(neighbor)

print(len(visited))