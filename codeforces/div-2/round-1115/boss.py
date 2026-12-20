from collections import Counter

x = int(input())

for _ in range(x):
    n = int(input())
    y = list(map(int, input().split()))
    cnt = Counter(y)
    total = 0
    last = None
    shield = False

    for i in range(n):
        if shield:
            break
        best = None
        best_count = -1
        for v, c in cnt.items():
            if c > 0 and v != last and c > best_count:
                best = v
                best_count = c
        if best == None:
            total += last
            cnt[last] -= 1
            shield = True
            continue
        total += best
        cnt[best] -= 1
        last = best
    print(total)