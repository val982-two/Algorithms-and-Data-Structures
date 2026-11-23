n = int(input())

matrix = [[int(el) for el in input().split()] for _ in range(n)]

rows = matrix
columns = [[matrix[j][i] for j in range(n)] for i in range(n)]

istoki = []
for i in range(n):
    if sum(columns[i]) == 0:
        istoki.append(i+1)

stoki = []
for i in range(n):
    if sum(rows[i]) == 0:
        stoki.append(i+1)

print(len(istoki))
for el in istoki:
    print(el)

print(len(stoki))
for el in stoki:
    print(el)