import math

n = int(input())

for i in range(n):
    inp = int(input())
    j = 1
    summ = 0
    lower = ["4", "4"]
    upper = ["4", "9"]
    while 10**j <= inp:
        j += 1
        summ += max(min(int("".join(upper)), inp) - int("".join(lower)), 0)
        lower.append("4")
        upper.append("9")
    print(summ)