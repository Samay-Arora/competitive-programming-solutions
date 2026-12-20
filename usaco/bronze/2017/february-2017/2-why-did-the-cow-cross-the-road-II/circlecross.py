with open("circlecross.in", "r") as file:
    seq = file.readline().strip()

curr = []
counts = 0

for i in range(len(seq)):
    if seq[i] in curr:
        on = False
        for j in range(len(curr)):
            if curr[j] == seq[i]:
                on = True
            elif on == True:
                counts += 1
        curr.remove(seq[i])
    else:
        curr.append(seq[i])

with open("circlecross.out", "w") as file:
    file.write(f"{counts}")