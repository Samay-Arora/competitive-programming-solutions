import math

x = int(input())

for _ in range(x):
    prime = True
    y = int(input())
    for i in range(2, math.ceil(math.sqrt(y))+1):
        if (y+1)%i == 0:
            prime = False
    print('Yes' if prime else 'No')