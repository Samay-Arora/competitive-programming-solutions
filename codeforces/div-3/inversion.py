x = int(input())

for _ in range(x):
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    diff = 0
    d = []
    summ = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            diff += 1
            d.append(i)
        if a[i] == '1':
            summ += 1
    