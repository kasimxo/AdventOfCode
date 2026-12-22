import re
from functools import reduce

file = open("../../input.txt")

input = file.read()

m = re.findall(r'(\[([a-z0-9*/\->]+)\])', input)
nodes = [n[1] for n in m]
print(nodes)

possible_values = {}
calculating = [0] # (value, turns remaining)

def apply_node(_node, _value): # (value, turns remaining)
    
    if _node[0] == "*":
        return _value * int(_node[1::])
    elif _node[0] == "/":
        return _value // int(_node[1::])
    elif _node == "oct":
        _new_val = int(oct(_value)[2::])
        return _new_val
    elif _node == "bksp":
        return _value // 10
    elif re.match(r"[0-9]+\->[0-9]+", _node)  is not None:
        _new_val = ""

        for c in f"{_value}":
            if c == _node[0]:
                _new_val += _node[3]
            else:
                _new_val += c

        return int(_new_val)
    elif re.match("[0-9]+", _node) is not None:
        _value = int(f"{_value}" + _node)
        return _value

    return 
    

while len(calculating) > 0:
    new_calculating = []
    for pair_value in calculating:
        for node in nodes:
            new_value = apply_node(node, pair_value)
            if new_value is not None and new_value < 10000 and possible_values.get(new_value) is None:
                possible_values[new_value] = True
                new_calculating.append(new_value)

    calculating = new_calculating

print(possible_values.keys())

possible = possible_values.keys()
total = reduce(lambda x, y: x+y, possible)
print(total)

# 398531 ? 