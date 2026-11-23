import sys

n, m = list(map(int, input().split()))
d = set()

for line in sys.stdin:
    l, r = line.split()
    d.add((l, r))

if n * (n - 1) // 2 == len(d):
    print('YES')
else:
    print('NO')