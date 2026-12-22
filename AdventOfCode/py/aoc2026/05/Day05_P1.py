import re
from functools import reduce

file = open("../../input.txt")

input = file.read()

m = re.findall(r'(\[([a-z0-9*/\->]+)\])', input)
nodes = [n[1] for n in m]
print(nodes)

possible_values = {}
calculating = [(0, 3)] # (value, turns remaining)

def apply_node(_node, _pair_value): # (value, turns remaining)
    (_value, _turns_remaining) = _pair_value

    if _turns_remaining == 0: return

    if _node[0] == "*":
        return (_value * int(_node[1::]), _turns_remaining - 1)
    elif _node[0] == "/":
        return (_value // int(_node[1::]), _turns_remaining - 1)
    elif _node == "oct":
        _new_val = int(oct(_value)[2::])
        return (_new_val, _turns_remaining - 1)
    elif _node == "bksp":
        return (_value // 10, _turns_remaining - 1)
    elif re.match(r"[0-9]+\->[0-9]+", _node)  is not None:
        _new_val = ""

        for c in f"{_value}":
            if c == _node[0]:
                _new_val += _node[3]
            else:
                _new_val += c

        return (int(_new_val), _turns_remaining - 1)
    elif re.match("[0-9]+", _node) is not None:
        _value = int(f"{_value}" + _node)
        return (_value, _turns_remaining - 1)

    return 
    

while len(calculating) > 0:
    new_calculating = []
    for pair_value in calculating:
        for node in nodes:
            new_pair_value = apply_node(node, pair_value)
            if new_pair_value is not None and possible_values.get(new_pair_value[0]) is None:
                possible_values[new_pair_value[0]] = True
                new_calculating.append(new_pair_value)

    calculating = new_calculating

print(possible_values.keys())

possible = possible_values.keys()
total = reduce(lambda x, y: x+y, possible)
print(total)