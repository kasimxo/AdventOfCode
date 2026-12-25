
file = open("../../input.txt")

lines = file.readlines()

# Example:
# ['E', 'is', 'at', '10379,13888']
# ['G', 'is', '+0,-0', 'from', 'H']
# ['SHOVEL', 'is', 'between', 'F', 'and', 'C']

nodes = {
    "at": {}, # 'E': (x, y)
    "from": {}, # 'G': ('H', (x', y'))
    "between": {} # 'SHOVEL': ('F', 'C')
}

for _line in lines:
    line = _line.replace("\n", "")

    parts = line.split(" ")
    # Podemos clasificar las líneas por su longitud en los tres casos distintos: 'is at', 'is ... from ...', 'is betweeen'

    _len = len(parts)

    if _len == 4:
        # 'is at'
        coords = parts[3]
        (x, y) = coords.split(",")
        node = parts[0]
        nodes["at"][node] = (int(x), int(y))
    elif _len == 5:
        # 'is from'
        coords = parts[2]
        (x, y) = coords.split(",")
        node = parts[0]
        ref = parts[4]
        nodes["from"][node] = (ref, (int(x), int(y)))
    elif _len == 6:
        # 'is between'
        node = parts[0]
        ref_1 = parts[3]
        ref_2 = parts[5]
        nodes["between"][node]= (ref_1, ref_2)
    else:
        raise Exception("Ops")

calculating = True

while calculating:
    # Iteration:
    # Try to move "from" nodes to "at"
    _from = nodes["from"]
    not_known_from = {}
    for (node, value) in _from.items():
        (ref_node, coords) = value
        coords_ref_node = nodes["at"].get(ref_node)
        if coords_ref_node is None:
            not_known_from[node] = (ref_node, coords)
        else:
            (x_ref_node, y_ref_node) = coords_ref_node
            (x_node, y_node) = coords
            nodes["at"][node] = (x_ref_node + x_node, y_ref_node + y_node)
    nodes["from"] = not_known_from # Remove 'known' node from 'from' list

    # Try to move "between" nodes to "at"
    _between = nodes["between"]
    not_known_between = {}
    for (node, value) in _between.items():
        (ref_1, ref_2) = value
        coords_ref_1 = nodes["at"].get(ref_1)
        coords_ref_2 = nodes["at"].get(ref_2)
        if coords_ref_1 is not None and coords_ref_2 is not None:
            # Workout position
            delta_x = coords_ref_1[0] - coords_ref_2[0]
            delta_y = coords_ref_1[1] - coords_ref_2[1]
            final_coords = (coords_ref_1[0] + (delta_x * -1 // 2), coords_ref_1[1] + (delta_y * -1 // 2))
            nodes["at"][node] = final_coords
            pass
        else:
            # Can't calculate position yet
            not_known_between[node] = (ref_1, ref_2)
    nodes["between"] = not_known_between

    _shovel_coords = nodes["at"].get("SHOVEL")
    if _shovel_coords is not None:
        calculating = False

print("SHOVEL", nodes["at"]["SHOVEL"])