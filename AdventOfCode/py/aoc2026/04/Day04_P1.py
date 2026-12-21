tests = {
    "a?b": 3
}

cache = {}

def calculate_cost(line):
    if cache.get(line) is not None:
            return cache.get(line)
    
    characters = {} # (character, positions?)
    max_val = 1
    i = 0
    min = 0
    for c in line:
        if c != "?" and characters.get(c) is None:
            characters[c] = [i]
            max_val = i
            min += 1
        elif c != "?":
            characters[c].append(i)
            max_val = i+1
        i += 1
        
    if min > max_val: 
        return max(min, 1)

    calculated = False

    for j in range(min, len(line)+1):
        program = ["" for z in range(j)]
        is_valid = True
        for (k, v) in characters.items():
            for pos in v:
                cal_position = pos % j
                if program[cal_position] == "" or program[cal_position] == k:
                    program[cal_position] = k
                else:
                    print("Broken:", program)
                    is_valid = False
                    break
        if is_valid == True:
            inc = max(j, 1)
            
            cache[line] = inc
            return inc
    if calculated == False:
        raise Exception("Bonkers:", line)
    pass


file = open("../../input.txt")

lines = file.readlines()

total = 0

for line in lines:
    line = line.replace("\n", "")
    total += calculate_cost(line)

print("Total:", total)

print("Unique:", len(cache))

"""
a?b <- falla
a?b = 3
"""