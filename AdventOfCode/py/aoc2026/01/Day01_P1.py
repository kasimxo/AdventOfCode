file = open("../../input.txt")

values = {}

for _n in file.readlines():
    n = int(_n)
    if values.get(n) is not None:
        values[n] += 1

    else:
        values[n] = 1

print(values)

test = list(values.items())
test.sort(key=lambda x: x[1], reverse=True)
test = test[:3]
solution = 1
for n in test:
    solution *= n[0]
print(solution)