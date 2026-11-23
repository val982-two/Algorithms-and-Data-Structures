n, m = list(map(int, input().split()))



if m != n - 1:
    print('NO')
else:
    adj = [[] for _ in range(n+1)]
    for _ in range(m):
        u, v = list(map(int, input().split()))
        adj[u].append(v)
        adj[v].append(u)

    stack = [1]
    visited_set = set()
    visited_set.add(1)
    count = 0

    while stack:
        curr = stack.pop()
        count += 1
        for neighbor in adj[curr]:
            if neighbor not in visited_set:
                stack.append(neighbor)
                visited_set.add(neighbor)

    if count == n:
        print('YES')
    else:
        print('NO')

