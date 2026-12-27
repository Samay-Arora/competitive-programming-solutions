with open("cowqueue.in", "r") as fin:
    n = int(fin.readline().strip())
    arr = []

    for i in range(n):
        arr.append(list(map(int, fin.readline().strip().split())))

arr.sort()

timeslot = 1
for i in range(len(arr)):
    if timeslot < arr[i][0]:
        timeslot = arr[i][0] + arr[i][1]
    else:
        timeslot += arr[i][1]

with open("cowqueue.out", "w") as fout:
    fout.write(str(timeslot) + "\n")