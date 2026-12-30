file = open("../../input.txt")

lines = file.readlines()

acc = 2026

for _line in lines:
    line = _line.replace("\n", "")
    line = line.split("= ")[1]
    if "if" in line:
        line += " else acc"
    acc = eval(line)

print(acc)
