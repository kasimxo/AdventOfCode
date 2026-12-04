file = open("../../input.txt")

lines = file.readlines()

vertices = []

squares = 0

for y in range(len(lines)):
    for x in range(len(lines[y])):
        # if lines[y][x] == "." or lines[y][x] == "#":
        if lines[y][x] == "#":
            for z in range(x+1, len(lines[y])):
                delta = z - x
                if y + delta < len(lines) and \
                    lines[y][x] == "#" and \
                    lines[y][z] == "#" and \
                    lines[y + delta][x] == "#" and \
                    lines[y + delta][z] == "#":
                    squares += 1

print(squares)