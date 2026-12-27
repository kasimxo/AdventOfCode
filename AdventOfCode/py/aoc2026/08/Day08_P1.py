file = open("../../input.txt")

lines = file.readlines()

seed = lines[0].replace("\n", "").split(" ")[1]
start = int(lines[1].replace("\n", "").split(" ")[2])
length = int(lines[2].replace("\n", "").split(" ")[2])

step = 0

calculating = True

while calculating:
    segment = seed[step-1:step+step-1]
    reverse_segment = ""
    for c in segment:
        reverse_segment = c + reverse_segment

    seed = seed + reverse_segment

    calculating = len(seed) < start + length
    step += 1

print("Solution:", seed[start - 1 :start + length - 1])
