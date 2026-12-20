x = int(input())
for _ in range(x):
    y = int(input())
    z = list(map(int, input().split()))
    z = sum(z)
    if z%4 == 0: print('YES')
    else: print('NO')