with open("diamond.in", "r") as file:
    lines = file.readlines()
    n, k = map(int, lines[0].split())
    sizes = list(map(int, lines[1:]))

freq_lst = [0] * 10000

for i in range(len(sizes)):
    freq_lst[sizes[i]-1]+=1

maxx = 0
left = 0
window = 0

for right in range(len(freq_lst)):
    window += freq_lst[right]

    if right - left > k:
        window -= freq_lst[left]
        left += 1

    maxx = max(window, maxx)



with open("diamond.out", 'w') as file:
    file.write(f"{maxx}")