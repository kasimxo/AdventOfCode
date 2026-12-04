from operator import itemgetter

file = open("../../input.txt")

lines = file.readlines()

vertices = []

square_count = 0
squares = []

for y in range(len(lines)):
    for x in range(len(lines[y])):
        if lines[y][x] == "#":
            vertices.append((x, y))

def in_bounds(vertex):
    _x = vertex[0]
    _y = vertex[1]

    if _x < 0 or _x >= len(lines[0]) or \
        _y < 0 or _y >= len(lines):
        return False

    return True

def valid_character(vertex):
    _x = vertex[0]
    _y = vertex[1]

    if lines[_y][_x] != "#": 
        return False

    return True

def check_vertex(vertex):
    return in_bounds(vertex) and valid_character(vertex)

def is_new_square(square):
    _corners = [*square]

    for s in squares:
        _s_corners = [*s]
        is_valid = False
        for _i in range(4):
            if _corners[_i][0] != _s_corners[_i][0] or \
            _corners[_i][1] != _s_corners[_i][1]:
                is_valid = True
        if is_valid == False:
            return False
    
    return True

for i in range(len(vertices) - 1):
    (cur_vertex_x, cur_vertex_y) = vertices[i]
    for j in range(i + 1, len(vertices)):
        (pairing_vertex_x, pairing_vertex_y) = vertices[j]
        delta_x = pairing_vertex_x - cur_vertex_x
        delta_y = pairing_vertex_y - cur_vertex_y
        corner_A = (cur_vertex_x, cur_vertex_y)
        corner_B = (cur_vertex_x + delta_x, cur_vertex_y + delta_y)
        corner_C = (cur_vertex_x - delta_y, cur_vertex_y + delta_x)
        corner_D = (cur_vertex_x + delta_x - delta_y, cur_vertex_y + delta_y + delta_x)
        if check_vertex(corner_A) and check_vertex(corner_B) and check_vertex(corner_C) and check_vertex(corner_D):
            cur_square = [corner_A, corner_B, corner_C, corner_D]
            cur_square.sort(key = itemgetter(0, 1))
            if len(squares) == 0 or is_new_square(cur_square):
                squares.append(cur_square)
                square_count += 1

print(square_count)