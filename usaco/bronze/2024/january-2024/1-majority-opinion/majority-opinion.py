n = int(input())
for _ in range(n):
    lent = int(input())
    types = set()
    inps = list(map(int, input().strip().split()))
    for i in range(lent-1):
        if inps[i] not in types:
            if inps[i] == inps[i+1] or (i < lent-2 and inps[i] == inps[i+2]):
                types.add(inps[i])
    if len(types) > 0:
        print(*sorted(types))
    else: print(-1)