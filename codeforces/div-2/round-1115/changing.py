x = int(input())
for _ in range(x):
    n = int(input())
    y = list(map(int, list(input())))
    forc1 = 0
    forc0 = 0
    unique = False
    for i in range(n-1):
        if y[i] == y[i+1]:
            if y[i] == 1:
                forc1 += 1
            else:
                forc0 += 1
        else: unique = True
    if forc1 - forc0 == 1 or forc1 - forc0 == 0 or forc1 - forc0 == -1:
        print(forc1 + forc0)
    else:
        if forc1 - forc0 > 0:
            char = 0
        else: char = 1
        needed = abs(forc1-forc0) - 1
        access = 0
        if y[0] == char:
            access += 1
        if y[-1] == char and unique:
            access += 1
        if access >= needed:
            print(forc1 + forc0 + needed)
        else:
            print(-1)