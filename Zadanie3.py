with open("plik3.txt","r") as file:
    path = file.read().strip().splitlines()

rows = len(path)
cols = len(path[0]) if rows > 0 else 0

number_of_squares = 0

for row in range(rows):
    for col in range(cols):
        if path[row][col] != "#":
            continue
        for col2 in range(cols):
            if path[row][col2] != "#":
                continue
            length_of_one = col2 - col
            r2 = row + length_of_one 
            if r2<rows and length_of_one>0:
                if path[r2][col] == "#" and path[r2][col2] == "#":
                    number_of_squares += 1
                else:
                    continue

print(number_of_squares)

def rotating_squares(path, rows, cols):
        
    trees= []

    for row in range(rows):
        for col in range(cols):
            if path[row][col] == "#":
                trees.append((row,col))

    unique_trees = set(trees)

    size = len(trees)
    number_of_squares = 0

    for i in range(size):
        row1, col1 = trees[i]
        for j in range(i+1, size):
            row2, col2 = trees[j]

            middlerow = row1 + row2
            middlecol = col1 + col2
            dr = row1 - row2
            dc = col1 - col2

            brow = middlerow - dc
            bcol = middlecol + dr
            drow = middlerow + dc
            dcol = middlecol - dr

            if brow % 2 != 0 or bcol % 2 != 0 or drow % 2 != 0 or dcol % 2 != 0:
                continue

            b = (brow //2, bcol//2)
            d = (drow//2, dcol//2)

            if b in trees and d in unique_trees:
                number_of_squares += 1

    return number_of_squares // 2

print(rotating_squares(path, rows, cols))



                
                



