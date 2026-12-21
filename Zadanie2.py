with open("plik2.txt", "r") as file:
    path = file.read().strip().splitlines()

path = str(path)

ideal_path = "roygbv"
def counting(path, ideal_path, wage=0):
    j = 0
    for cel in path:
        while True:
            j = (j + 1) % len(ideal_path)
            wage += 1
            if ideal_path[j] == cel:
                break
    return wage


def second_part(path, ideal_path="roygbv"):
    dicto = {ch: 0 for ch in ideal_path}
    for ch in path.strip():
        if ch in dicto:
            dicto[ch] += 1

    j = 0  
    wage = 0
    total_letters = sum(dicto.values())

    for _ in range(total_letters):
        for step in range(6, 0, -1): 
            next_idx = (j + step) % len(ideal_path)
            candidate = ideal_path[next_idx]
            if dicto[candidate] > 0:
                dicto[candidate] -= 1
                wage += step
                j = next_idx
                break

    return wage

print(second_part(path))

