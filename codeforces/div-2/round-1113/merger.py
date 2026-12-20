x = int(input())

for _ in range(x):
    n, m = map(int, input().split())
    y = list(map(int, input().split()))
    z = list(map(int, input().split()))
    y.sort()
    z.sort()
    if 2*m > n:
        print('NO')
    else:
        ok = True
        for i in range(m):
            if y[i] >= z[i]:
                ok = False
                break
        if ok:
            q = m
            for i in range(m):
                while q < n and y[q] <= z[i]:
                    q += 1
                if q >= n:
                    ok = False
                    break
                q += 1
        print("YES" if ok else "NO")