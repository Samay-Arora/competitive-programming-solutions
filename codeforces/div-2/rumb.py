t = int(input())

for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))
    bad = [i + 1 for i in range(n) if p[i] != i + 1]
    indx = [p[i-1] for i in bad]
    if indx[::-1] == bad:
        print("yes")
    else: print("no")