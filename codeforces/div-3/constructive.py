x = int(input())

for _ in range(x):
    n, k , m = map(int, input().split())
    l = []
    if k > m:
        print('NO')
        continue
    else:
        l =[1] * n
        l[k-1] = m-k+1
        print('YES')
        print(' '.join(map(str, l)))