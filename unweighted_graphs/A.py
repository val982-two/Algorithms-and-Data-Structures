n = int(input())

matrix = [[int(el) for el in input().split()] for _ in range(n)]

flag = True
for i in range(n):
    if matrix[i][i] == 1:
        flag = False
        break
    for j in range(i, n):
        if matrix[i][j] != matrix[j][i]:
            flag = False
            break
            
if flag:
    print('YES')
else:
    print('NO')