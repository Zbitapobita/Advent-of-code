with open("plik4.txt","r") as file:
    codes = [line for line in file.read().splitlines() if line.strip()]

total_p = 0

for code in codes:
    n = len(code)

    for p in range(1, n+1):
        correct = True

        for pos in range(p):
            path = None

            for i in range(pos, n, p):
                sign = code[i]
                if sign == "?":
                    continue
                if path is None:
                    path = sign
                elif sign != path:
                    correct = False
                    break 
            if not correct:
                break

        if correct:
            total_p += p
            break

print(total_p)


# Part two

with open("plik4.txt", "r") as f:
    data_v2 = "".join(f.read().split())

total_p2 = 0
n = len(data_v2)
p2 = None

for p in range(1, n+1):
    correct = True

    for pos in range(p):
        path = None

        for i in range(pos, n, p):
            sign = data_v2[i]
            if sign == "?":
                continue
            if path is None:
                path = sign
            elif sign != path:
                correct = False
                break
        if not correct:
            break 
    if correct:
        p2 = p
        break

print(p2)
