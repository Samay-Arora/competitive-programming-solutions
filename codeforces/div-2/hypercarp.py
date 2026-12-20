x = int(input())

for _ in range(x):
    n = int(input())
    y = list(map(int, input().split()))
    new = []

    for i in range(len(y)-2):
        if y[i] != y[i+2]:
            new.append(y[i])

    dubs = 0
    optimal = False

    if n >= 4:
        if y[-1] == y[-2]:
            dubs += 1
        for i in range(n-3):
            if y[i] == y[i+1]:
                dubs += 1
            if y[i] == y[i+1] and y[i+2] == y[i+3]:
                optimal = True
    else:
        for i in range(n-1):
            if y[i] == y[i+1]:
                dubs += 1
    if dubs == 0:
        print(len(new))
    if dubs == 1:
        print(len())