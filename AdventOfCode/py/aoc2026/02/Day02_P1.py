pattern = "roygbv"

prog = ""

distance = 0
cur_pos = 0

for c in prog:
    if c == pattern[cur_pos]:
        distance += len(pattern)
    else:
        new_pos = pattern.find(c)
        if new_pos < cur_pos:
            distance += len(pattern) + new_pos - cur_pos
        else:
            distance += new_pos - cur_pos
        cur_pos = new_pos

print(distance)