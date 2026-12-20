x = int(input())

for _ in range(x):
    best = None
    y = list(map(int, list(input())))
    a = y.copy()
    for i in range(len(y)):
        a = y.copy()
        worst = None
        if y[i] == 0:
            a.pop(i)
            for j in range(len(a)):
                b = a.copy()
                if a[j] == 1:
                    b.pop(j)
                    if worst == None:
                        worst = b
                    elif b < worst:
                        worst = b
            if best == None:
                best = worst
            elif worst > best:
                best = worst
    print("".join(map(str, best)))